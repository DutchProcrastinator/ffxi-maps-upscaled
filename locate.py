"""locate.py TEXTS.txt [map...]   write labels/<map>.json and placed/<map>.json from texts alone: each text is searched on the map.
TEXTS.txt: `# map` starts a map; then a line per label: style, space, text, and ` *N` if it is there N times.
A text can end in ` @x,y`: the top left corner, for a text too damaged to be found; it is then only searched around there.
Styles: T title in the banner, S old-style name (serif), L the same but larger, I italic, s sans, b bold; `- name` leaves out an icon of that name.
Icons come from review/<map>.json (detect.py), minus the ones that paste badly. Prints matches below MIN (these are left out)
and detected texts that no label covers. Needs no ComfyUI."""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import sys,json,re,numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
from scipy import ndimage as N
from scipy.signal import fftconvolve
from labels import ink,place,fonts,WEIGHT,SANS
STYLE=dict(T='serif',S='serif',L='serif',I='italic',s='sans',b='bold'); MIN=float(os.environ.get('MIN',.5))
TRACK=dict(T=(.02,.04,.06,.09,.12),S=(-.01,.02,.05,.08),L=(-.01,.02,.05,.08),I=(.0,.03),s=(.0,.04,.08),b=(.0,.04,.08,.12))
SIZE=dict(T=(13.6,12),S=(12.7,12.2),L=(14.3,13.7),I=(12.4,10.1),s=(SANS,SANS),b=(SANS,SANS))      # width and height, in pixels per font size
SKIP=('dot-black-small','tiny-','white-empty','ladder-5','emblem')
def targets(a):
    bg=np.stack([N.gaussian_filter(N.percentile_filter(a[...,i],70,15),2) for i in range(3)],-1); d=bg-a
    return d.sum(-1),d[...,1]+d[...,2]
def hits(ts,kind,text):
    """Score map of a text and the box size for its best spacing, for each top left corner."""
    best=np.full(ts[0].shape,-1.); arg=np.zeros(ts[0].shape,int); opts=[]; f=fonts(STYLE[kind])[0]
    for tr in TRACK[kind]:
        g=ink(f,text,tr,WEIGHT[STYLE[kind]]); w,h=g.width*SIZE[kind][0]/160,g.height*SIZE[kind][1]/160
        for dx in(0,.5):
            for dy in(0,.5):
                H,W=int(h+dy)+3,int(w+dx)+3
                if W>=500: continue
                m=N.gaussian_filter(place(g,(1+dx,1+dy,1+dx+w,1+dy+h),(H,W)),.35); m=m-m.mean(); n=H*W; one=np.ones((H,W))
                for t in ts:
                    s1,s2=fftconvolve(t,one,'valid'),fftconvolve(t*t,one,'valid')
                    c=fftconvolve(t,m[::-1,::-1],'valid')/np.sqrt((m**2).sum()*np.maximum(s2-s1*s1/n,n*40.)); q=np.s_[:c.shape[0],:c.shape[1]]
                    k=c>best[q]; best[q][k]=c[k]; arg[q][k]=len(opts)
                opts.append((1+dx,1+dy,w,h))
    return best,arg,opts
def over(a,b): return max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
def area(b): return (b[2]-b[0])*(b[3]-b[1])
def one(job):
    m,L,drop=job; a=np.asarray(Image.open(f'src/{m}.png').convert('RGB'),np.float32); ts=targets(a); out=[]; msg=[]; full=[]; r=json.load(open(f'review/{m}.json'))
    for kind,text,cnt,at in sorted(L,key=lambda l:('sbTSLI'.index(l[0])>1,-len(l[1]))):
        best,arg,opts=hits(ts,kind,text); best[474:]=-1; full.append((kind,text,best.copy(),arg,opts))      # not in the credits
        if at: k=np.full(best.shape,-1.); q=np.s_[max(at[1]-5,0):at[1]+4,max(at[0]-6,0):at[0]+5]; k[q]=best[q]; best=k
        got=0
        while got<cnt:
            y,x=np.unravel_index(best.argmax(),best.shape); s=best[y,x]; dx,dy,w,h=opts[arg[y,x]]; b=[x+dx,y+dy,x+dx+w,y+dy+h]
            if s<(-.9 if at else MIN): msg.append(f'  {s:.2f} not found: {kind} {text} near {x},{y}'); break
            best[max(0,y-4):y+5,max(0,x-6):x+7]=-1
            if any(over(b,o[2:6])>.25*min(area(b),area(o[2:6])) for o in out): continue
            out.append([STYLE[kind],text,*(round(float(v)) for v in b),float(s)]); got+=1
            if s<.62: msg.append(f'  {s:.2f} weak: {kind} {text} at {x},{y}')
    # near-identical texts (Gate #1, Gate #2) can take each other's place: swap two if that scores better
    def near(f,b):
        y,x=max(round(b[1])-6,0),max(round(b[0])-7,0); q=f[2][y:y+12,x:x+14]
        if not q.size: return -1,None
        j,i=np.unravel_index(q.argmax(),q.shape); dx,dy,w,h=f[4][f[3][y+j,x+i]]; X,Y=x+i+dx,y+j+dy
        return float(q[j,i]),[STYLE[f[0]],f[1],*(round(float(v)) for v in(X,Y,X+w,Y+h)),float(q[j,i])]
    by={(STYLE[f[0]],f[1]):f for f in full}; again=True; turns=0; fixed={(STYLE[k],t) for k,t,_,at in L if at}      # a given position stays
    while again and turns<9:
        again=False; turns+=1
        for i in range(len(out)):
            for j in range(i):
                a_,b_=out[i],out[j]
                if a_[0]!=b_[0] or a_[1]==b_[1] or {(a_[0],a_[1]),(b_[0],b_[1])}&fixed or abs(len(a_[1])-len(b_[1]))>2 or a_[0]=='serif' and 'T' in(k for k,t,*_ in full if t in(a_[1],b_[1])): continue
                (p,A),(q,B)=near(by[a_[0],a_[1]],b_[2:6]),near(by[b_[0],b_[1]],a_[2:6])
                if min(p,q)>.4 and p+q>a_[6]+b_[6]+.01: out[i],out[j]=A,B; again=True; msg.append(f'  swapped: {a_[1]} and {b_[1]}')
    T=sorted({t for k,t,*_ in L})
    msg+=[f'  check by eye, nearly equal: {t} / {u}' for i,t in enumerate(T) for u in T[:i] if len(t)==len(u) and sum(p!=q for p,q in zip(t,u))<=2 and len(t)>4]
    for i,b in enumerate(r['labels']):
        if b[3]<470 and sum(over(b[2:],o[2:6]) for o in out)<.3*area(b[2:]): msg.append(f'  uncovered text box {i} {b[2:]}')
    ic=[]
    for n,cx,cy,box,e in r['icons']:
        if n.startswith(SKIP) or n in drop or e>24 or any(over(box,o[2:6])>.4*area(box) for o in out): continue
        if re.match(r'(white|black)-\d',n): box=[round(cx-7),round(cy-7),round(cx+7),round(cy+7)]
        ic.append([n,cx,cy,box])
    out.sort(key=lambda o:(o[3],o[2])); f=lambda q:'[\n'+',\n'.join(json.dumps(v,ensure_ascii=False) for v in q)+'\n]\n'
    open(f'labels/{m}.json','w').write(f([o[:6] for o in out]))
    if ic: open(f'placed/{m}.json','w').write(f(ic))
    elif os.path.exists(f'placed/{m}.json'): os.remove(f'placed/{m}.json')
    return m,len(out),len(ic),msg
if __name__=='__main__':
    J=[]
    for l in open(sys.argv[1],encoding='utf8'):
        l=l.strip()
        if not l: continue
        if l[0]=='#': J.append((l[1:].strip(),[],[])); continue
        k,t=l.split(' ',1)
        if k=='-': J[-1][2].append(t); continue
        q=re.match(r'(.*?)(?: \*(\d+))?(?: @(\d+),(\d+))?$',t); J[-1][1].append((k,q[1],int(q[2] or 1),(int(q[3]),int(q[4])) if q[3] else None))
    J=[j for j in J if not sys.argv[2:] or j[0] in sys.argv[2:]]
    with ProcessPoolExecutor(10) as ex:
        for m,n,i,msg in ex.map(one,J): print('\n'.join([f'{m} {n} labels {i} icons']+msg))
