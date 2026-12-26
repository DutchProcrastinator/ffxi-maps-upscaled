"""detect.py [map...]   find the labels and icons that XIVision added, by comparing src/ with game/.
Writes review/<map>.png (the map at 3x with numbered boxes) and review/<map>.json: `labels` with empty texts to fill in,
and `icons` recognized from icons/icons.png. After review, save them as labels/<map>.json and placed/<map>.json."""
import os; os.environ.setdefault('OPENBLAS_NUM_THREADS','1')
import sys,json,numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageDraw
from scipy import ndimage as N
PAPER=np.array([222,196,136],np.float32); MAXERR=34
def sheet():
    s=np.asarray(Image.open('icons/icons.png').convert('RGB'),np.float32); out=[]
    for j in json.load(open('icons/icons.json')):
        if j['name'].startswith('emblem'): continue
        x0,y0,x1,y1=j['box']; c=s[y0:y1,x0:x1]; out.append((j['name'],c,np.abs(c-PAPER).max(-1)>40))
    return out
def changed(x,g):
    d=x-g     # minus the local difference in paper color, measured on every 4th pixel
    return np.abs(d-np.stack([np.kron(N.median_filter(d[::4,::4,i],7),np.ones((4,4))) for i in range(3)],-1)).max(-1)
def match(x,box,icons):
    """Best icon for a box: lowest color difference over the icon's own pixels, trying shifts of 2 pixels."""
    x0,y0,x1,y1=box; best=(999,None)
    for n,c,m in icons:
        h,w=m.shape
        if abs(h-(y1-y0))>3 or abs(w-(x1-x0))>3 or m.sum()<9: continue
        cx,cy=(x0+x1-w)//2,(y0+y1-h)//2; p=x[max(cy,0):cy+h,max(cx,0):cx+w]
        if p.shape!=c.shape or np.abs(p[m].mean(0)-c[m].mean(0)).max()>60: continue      # quick check on the average color
        for dy in range(-2,3):
            for dx in range(-2,3):
                X,Y=cx+dx,cy+dy
                if X<0 or Y<0 or Y+h>512 or X+w>512: continue
                e=float(np.abs(x[Y:Y+h,X:X+w]-c).mean(-1)[m].mean())
                if e<best[0]: best=(e,(n,X,Y,w,h))
    return best
def one(m):
    im=Image.open(f'src/{m}.png').convert('RGB'); x=np.asarray(im,np.float32); g=np.asarray(Image.open(f'game/{m}.png').convert('RGB'),np.float32)
    d=changed(x,g); mk=d>45; mk[:14]=mk[-14:]=False; mk[:,:14]=mk[:,-14:]=False
    l,n=N.label(mk,np.ones((3,3))); icons=sheet(); found=[]; rest=mk.copy()
    run,k=N.label(N.binary_closing(np.pad(mk,8),np.ones((1,5)))[8:-8,8:-8]|mk,np.ones((3,3))); runs=N.find_objects(run)      # letters stand in rows
    parts=[len(np.unique(l[r][(run[r]==i+1)&mk[r]])) for i,r in enumerate(runs)]
    for i,s in enumerate(N.find_objects(l)):
        q=run[s][l[s]==i+1][0]-1; r=runs[q]
        if parts[q]>=3 and r[1].stop-r[1].start>=16 and r[0].stop-r[0].start<=16: continue
        b=(s[1].start,s[0].start,s[1].stop,s[0].stop); w,h=b[2]-b[0],b[3]-b[1]
        if not(3<=w<=26 and 3<=h<=26): continue
        e,r=match(x,b,icons)
        if r and e<MAXERR:
            nme,X,Y,W,H=r; found.append([nme,X+W/2,Y+H/2,[X-2,Y-2,X+W+2,Y+H+2],round(e)]); rest[l==i+1]=False
    # text: letters are small pieces side by side; lines and circles are large ones
    l,n=N.label(rest,np.ones((3,3))); txt=np.zeros_like(rest)
    for i,s in enumerate(N.find_objects(l)):
        if s[0].stop-s[0].start<=14 and s[1].stop-s[1].start<=60: txt[s]|=l[s]==i+1
    l,n=N.label(N.binary_closing(np.pad(txt,8),np.ones((1,9)))[8:-8,8:-8]|txt,np.ones((3,3))); labels=[]
    for i,s in enumerate(N.find_objects(l)):
        h,w=s[0].stop-s[0].start,s[1].stop-s[1].start
        if w>=9 and 5<=h<=40: labels.append(['sans','',s[1].start,s[0].start,s[1].stop,s[0].stop])
    labels.sort(key=lambda b:(b[3],b[2])); S=3; R=im.resize((512*S,512*S),Image.LANCZOS); dr=ImageDraw.Draw(R)
    for i,b in enumerate(labels): dr.rectangle([v*S+o for v,o in zip(b[2:],(-3,-3,2,2))],outline=(255,0,0)); dr.text((b[2]*S-3,b[3]*S-14),str(i),(200,0,0))
    for f in found: dr.rectangle([v*S for v in f[3]],outline=(0,120,0)); dr.text((f[3][0]*S,f[3][3]*S),f[0],(0,90,0))
    R.save(f'review/{m}.png'); f=lambda q:'[\n'+',\n'.join(json.dumps(v) for v in q)+'\n]'
    open(f'review/{m}.json','w').write('{"labels":'+f(labels)+',\n"icons":'+f(found)+'}\n'); return m,len(labels),len(found)
if __name__=='__main__':
    os.makedirs('review',exist_ok=True); ms=[e['map'] for e in json.load(open('maps.json')) if e['source'] not in('game','combined-2048')]
    ms=[m for m in ms if not sys.argv[1:] or m in sys.argv[1:]]
    with ProcessPoolExecutor(12) as ex:
        for r in ex.map(one,ms): print(*r)
