"""maps.py extract DRIVE_C COMBINED [map...]        sources of the maps in maps.json -> src/*.png, the game's own version -> game/*.png
maps.py build DRIVE_C UPSCALED OVERLAY [map...]     upscaled PNGs -> DATs in the folder OVERLAY
maps.py ready COMBINED OVERLAY                      copy the maps that are already sharp"""
import sys,os,json
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageChops,ImageStat
import ffximap as F
from maplist import files,GAME,DATS
path=lambda m:m.replace('_','/')+'.dat'
load=lambda p:F.decode(open(p,'rb').read())[0].convert('RGB')
def extract(a):
    e,V,G,Z=a; k=path(e['map']); g=load(G[path(e.get('base',e['map']))]); s=e['source']
    im=g if s=='game' else load(Z[k]) if s=='combined-512' else load(V[k])
    im.save(f"src/{e['map']}.png"); g.save(f"game/{e['map']}.png")
def build(a):
    org,big,m,dst=a; b=open(org,'rb').read(); im=Image.open(big).convert('RGB'); s=Image.open(f'src/{m}.png').convert('RGB')
    diff=sum(ImageStat.Stat(ImageChops.difference(im.resize(s.size,Image.BOX),s)).mean)/3
    al=F.decode(b)[0].getchannel('A').point(lambda v:255 if v else 0).resize(im.size,Image.NEAREST)
    im=im.convert('RGBA'); im.putalpha(al); d=F.encode(b,im)
    back,k=F.decode(d); assert k=='dxt3' and back.size==im.size and back.getchannel('A').tobytes()==al.tobytes()
    e=sum(ImageStat.Stat(ImageChops.difference(back.convert('RGB'),im.convert('RGB'))).mean)/3
    p=os.path.join(dst,path(m).upper()); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(d)
    return f'{m} {len(d)} bytes, change after upscaling {diff:.1f}/255, after compression {e:.1f}/255'
if __name__=='__main__':
    cmd=sys.argv[1]; L=json.load(open('maps.json')); up=[e for e in L if e['source']!='combined-2048']
    if cmd=='ready':
        Z=files(sys.argv[2])
        for e in L:
            if e['source']!='combined-2048': continue
            k=path(e['map']); b=open(Z[k],'rb').read(); assert F.decode(b)[0].size==(2048,2048)
            p=os.path.join(sys.argv[3],k.upper()); os.makedirs(os.path.dirname(p),exist_ok=True); open(p+'.part','wb').write(b); os.replace(p+'.part',p); print(e['map'],e['name'])
        sys.exit()
    D=sys.argv[2]; only=set(sys.argv[4 if cmd=='extract' else 5:]); up=[e for e in up if not only or e['map'] in only]; G=files(D+GAME)
    if cmd=='extract':
        V,Z=files(D+DATS+'XIVision'),files(sys.argv[3]); os.makedirs('src',exist_ok=True); os.makedirs('game',exist_ok=True)
        pick=lambda S,e:{k:S[k] for k in(path(e['map']),path(e.get('base',e['map']))) if k in S}
        with ProcessPoolExecutor(8) as ex: list(ex.map(extract,[(e,pick(V,e),pick(G,e),pick(Z,e)) for e in up]))
        print(len(up),'maps')
    else:
        u,dst=sys.argv[3:5]
        with ProcessPoolExecutor(8) as ex: print(*ex.map(build,[(G[path(e['map'])],f"{u}/{e['map']}.png",e['map'],dst) for e in up if os.path.exists(f"{u}/{e['map']}.png")]),sep='\n')
