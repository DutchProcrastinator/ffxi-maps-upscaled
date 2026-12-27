"""pairs.py DRIVE_C: for each [S] map, the present-day map with the same drawing. Compares the game's own versions of both.
Writes pairs.json, present/<map>.png (the game's present-day map) and remap/<map>.png (Remapster's; <map>-alpha.png its transparency)."""
import sys,os,json
sys.path.insert(0,os.getcwd())
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image
from scipy import ndimage as N
import ffximap as F
from maplist import files,GAME,DATS
B='review/remapster-base/'
load=lambda p:F.decode(open(p,'rb').read())[0].convert('RGB')
def feat(im):
    g=np.asarray(im.convert('L').resize((512,512),Image.BOX),np.float32); d=N.gaussian_filter(g,6)-g; d=N.gaussian_filter(np.clip(d,0,40),.8)[24:488,24:488]
    return (d-d.mean())/d.std()
def one(p):
    try: return feat(load(p))
    except Exception: return None
if __name__=='__main__':
    D=sys.argv[1]; R=files(D+DATS+'Remapster'); G=files(D+GAME); ks=[k for k in sorted(R) if k in G and k.startswith('rom/')]
    with ProcessPoolExecutor(8) as ex: Q=dict(zip(ks,ex.map(one,[G[k] for k in ks],chunksize=8)))
    out={}
    for d in('present','remap'): os.makedirs(B+d,exist_ok=True)
    for e in json.load(open('maps.json')):
        if '[S]' not in e['name']: continue
        f=feat(Image.open(f"game/{e['map']}.png")); s,k=max((float((v*f).mean()),k) for k,v in Q.items() if v is not None)
        if s<.9: print('no pair',e['map'],e['name'],k,round(s,2)); continue
        out[e['map']]=k; load(G[k]).save(B+f"present/{e['map']}.png"); load(R[k]).save(B+f"remap/{e['map']}.png"); F.decode(open(R[k],'rb').read())[0].getchannel('A').save(B+f"remap/{e['map']}-alpha.png")
    json.dump(out,open(B+'pairs.json','w'),indent=1); print(len(out),'pairs')
