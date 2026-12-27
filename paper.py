"""paper.py DRIVE_C: the empty paper of Remapster's maps, from the maps that are emptiest at each spot. Writes paper-land.png and paper-abyssea.png."""
import sys,os
sys.path.insert(0,os.getcwd())
from concurrent.futures import ProcessPoolExecutor,ThreadPoolExecutor
import numpy as np
from PIL import Image
import ffximap as F
from maplist import files,DATS
B='review/remapster-base/'; T=32
def load(p):
    b=open(p,'rb').read()
    try:
        if F.find(b)[1]!=2048: return None
        return np.asarray(F.decode(b)[0].convert('RGB'))
    except Exception: return None
def small(p):
    a=load(p); return None if a is None else np.asarray(Image.fromarray(a).resize((128,128),Image.BOX),np.float32)
if __name__=='__main__':
    R=files(sys.argv[1]+DATS+'Remapster'); ks=[k for k in sorted(R) if k.startswith('rom/')]
    with ProcessPoolExecutor(12) as ex:
        S={k:v for k,v in zip(ks,ex.map(small,[R[k] for k in ks],chunksize=4)) if v is not None}
        for name,ref,lim in(('land','rom/17/28.dat',90),('abyssea','rom/254/58.dat',9)):
            d=sorted((float(np.median(np.abs(v-S[ref]).max(-1))),k) for k,v in S.items()); near=[k for x,k in d if x<4]
            if name=='abyssea': near=near[:lim]
            A=np.stack(list(ex.map(load,[R[k] for k in near]))); print(name,len(near))
            out=np.zeros((2048,2048,3),np.uint8); n=9 if name=='land' else 3
            def tile(yx):
                y,x=yx; t=A[:,y:y+T,x:x+T].astype(np.float32); m=np.median(t,0)
                # distance to the other maps: maps that show the bare paper agree with each other exactly
                f=t[:,::3,::3].reshape(len(t),-1); s=np.minimum(np.abs(f-np.median(f,0)),25).mean(1)
                if name=='land' and (y<448 or y>=1408 or y<704 and x<700):      # banner, compass: the maps with the least ink
                    hi=np.percentile(f,85,0); s=np.clip(hi-f-6,0,40).mean(1)+np.clip(f-hi-6,0,40).mean(1)
                i=np.argsort(s)[:n]; out[y:y+T,x:x+T]=np.median(t[i],0)
                if name=='land' and 192<=y<320 and 896<=x<1184: h=np.percentile(t,72,0); o=np.median(t[i],0); out[y:y+T,x:x+T]=np.where((h-o).max(-1,keepdims=True)>14,h,o)      # nearly every map has its title here; ink is darker than paper
            with ThreadPoolExecutor(8) as tp: list(tp.map(tile,[(y,x) for y in range(0,2048,T) for x in range(0,2048,T)]))
            Image.fromarray(out).save(B+f'paper-{name}.png'); del A
