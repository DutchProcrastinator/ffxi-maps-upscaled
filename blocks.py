"""blocks.py TEXTS.txt [map...]   add blocks of small running text to labels/<map>.json (Arrapago and Silver Sea Remnants, Windurst Waters [S]).
TEXTS.txt: `# map` starts a map; `@ x y style [pitch]` starts a block: left edge and middle of its first line in pixels of the original,
arial7, arial8 or arial5b (tags on the rooms), and the distance between lines; then its lines. `<k>` black, `<g>` gray, `<n>` green, `<r>` red, `<u>` blue and `<i>` italic
start a piece; `<k>` is the default. Black arial7 is bold where that matches better. An empty line `~` skips a line.
Earlier arial labels of the map are replaced, others stay. Prints pieces that match below .6. Needs no ComfyUI."""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import sys,json,re,numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageFont
from scipy import ndimage as N
from labels import ink,place,fonts,WEIGHT,PX
from locate import targets
# measured by regression on all pieces; the thin letters are too light for labels.py to measure a color per piece
COLOR=dict(arial5b=dict(k=[20,14,10]),arial7=dict(k=[20,14,10],g=[92,92,92],n=[30,125,20],r=[238,30,22],u=[35,45,160]),arial8=dict(k=[4,1,1],i=[4,1,1],n=[45,158,10]))
def width(style,text): p,_,i=fonts(style)[0].partition('|'); return ImageFont.truetype(p,160).getlength(text)*PX[style]/160
def left(style,text): p,_,i=fonts(style)[0].partition('|'); return ImageFont.truetype(p,160).getbbox(text)[0]*PX[style]/160
def top(style,text):      # the ink's top, from the middle of the capitals
    f=ImageFont.truetype(fonts(style)[0].partition('|')[0],160); h=f.getbbox('H'); return (f.getbbox(text)[1]-(h[1]+h[3])/2)*PX[style]/160
def find(t,style,text,x,y,rx,ry):
    g=ink(fonts(style)[0],text,0,WEIGHT[style]); w,h=g.width*PX[style]/160,g.height*PX[style]/160; x+=left(style,text); y+=top(style,text); best=(-1,)
    for dy in np.arange(-ry,ry+.01,.33):
        for dx in np.arange(-rx,rx+.01,.33):
            X,Y=x+dx,y+dy; x0,y0=int(X)-2,int(Y)-1; H,W=int(h)+4,int(w)+5; q=t[max(y0,0):y0+H,max(x0,0):x0+W]
            if q.shape!=(H,W): continue
            m=N.gaussian_filter(place(g,(X-x0,Y-y0,X-x0+w,Y-y0+h),(H,W)),.35); m-=m.mean(); q=q-q.mean(); s=float((m*q).sum()/np.sqrt((m**2).sum()*max((q**2).sum(),H*W*40.)))
            if s>best[0]: best=(s,dx,dy,[X,Y,X+w,Y+h])
    return best
def one(job):
    m,B=job; a=np.asarray(Image.open(f'src/{m}.png').convert('RGB'),np.float32); ts=targets(a); out=[]; msg=[]
    for x,y,style,pitch,lines in B:
        first=True; Y=y
        for l in lines:
            if l=='~': Y+=pitch; continue
            X=x; q=re.split(r'<([kgnrui])>',l); q=q[1:] if not q[0] else ['k']+q; ry=3 if first else 1; rx=4 if first else 1.3; line=[]
            for tag,text in zip(q[::2],q[1::2]):
                pad=len(text)-len(text.lstrip()); word=text.strip(); t=ts[1] if tag=='r' else ts[0]
                st=[style+'i'] if tag=='i' else [style,style+'b'] if tag=='k' and style=='arial7' else [style]
                r=[(find(t,s,word,X+width(s,' ')*pad,Y,rx,ry),s) for s in st]; (s,dx,dy,b),S=max(r,key=lambda v:v[0][0]-(.02 if v[1].endswith('b') else 0))
                if s<.6: msg.append(f'  {s:.2f} {S} {word} at {X:.0f},{Y:.0f}')
                out.append([S,word,*(round(v,1) for v in b),COLOR[style][tag]]); line.append(dy)
                X+=dx+width(S,text) if s>.5 else width(S,text); rx,ry=1.3,1
                if first and s>.5: x+=dx
                if s>.5: Y+=dy; first=False
            Y+=pitch
    f=f'labels/{m}.json'; old=[l for l in json.load(open(f)) if not l[0].startswith('arial')]
    open(f,'w').write('[\n'+',\n'.join(json.dumps(v,ensure_ascii=False) for v in old+out)+'\n]\n'); return m,len(out),msg
if __name__=='__main__':
    J=[]
    for l in open(sys.argv[1],encoding='utf8'):
        l=l.rstrip('\n')
        if not l: continue
        if l[0]=='#': J.append((l[1:].strip(),[]))
        elif l[0]=='@': p=l.split(); J[-1][1].append((float(p[1]),float(p[2]),p[3],float(p[4]) if len(p)>4 else 8.,[]))
        else: J[-1][1][-1][4].append(l)
    J=[j for j in J if not sys.argv[2:] or j[0] in sys.argv[2:]]
    with ProcessPoolExecutor(10) as ex:
        for m,n,msg in ex.map(one,J): print('\n'.join([f'{m} {n} pieces']+msg))
