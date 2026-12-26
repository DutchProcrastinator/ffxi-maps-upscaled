"""maps.py extract DRIVE_C IN [dat...]        XIVision maps that Remapster lacks -> PNG (all, or those named)
maps.py build DRIVE_C IN UPSCALED OVERLAY   upscaled PNGs -> DATs"""
import sys,os
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageChops,ImageStat
import ffximap as F
def files(r): return {os.path.relpath(os.path.join(p,f),r).lower():os.path.join(p,f) for p,_,fs in os.walk(r) for f in fs if f.lower().endswith('.dat')}
def build(a):
    src,rel,small,big,dst=a; b=open(src,'rb').read(); org,_=F.decode(b)
    im=Image.open(big).convert('RGB'); s=Image.open(small).convert('RGB')
    diff=sum(ImageStat.Stat(ImageChops.difference(im.resize(s.size,Image.BOX),s)).mean)/3
    al=org.getchannel('A').point(lambda v:255 if v else 0).resize(im.size,Image.NEAREST)
    im=im.convert('RGBA'); im.putalpha(al); d=F.encode(b,im)
    back,k=F.decode(d); assert k=='dxt3' and back.size==im.size and back.getchannel('A').tobytes()==al.tobytes()
    e=sum(ImageStat.Stat(ImageChops.difference(back.convert('RGB'),im.convert('RGB'))).mean)/3
    p=os.path.join(dst,rel); os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(d)
    return f'{rel} {len(d)} bytes, change after upscaling {diff:.1f}/255, after compression {e:.1f}/255'
if __name__=='__main__':
    cmd,D,inp=sys.argv[1:4]; X=D+"/Windower4/addons/XIPivot/data/DATs/"; G=D+"/Program Files (x86)/PlayOnline/SquareEnix/FINAL FANTASY XI"
    R,V,GF=files(X+'Remapster'),files(X+'XIVision'),files(G)
    name=lambda k:k[:-4].replace('/','_')+'.png'
    if cmd=='extract':
        for k in sorted(V):
            if k in R or k not in GF or (sys.argv[4:] and k not in sys.argv[4:]): continue
            F.decode(open(V[k],'rb').read())[0].convert('RGB').save(os.path.join(inp,name(k)))
    else:
        up,dst=sys.argv[4:6]; jobs=[(V[k],os.path.relpath(V[k],X+'XIVision'),f'{inp}/{name(k)}',f'{up}/{name(k)}',dst) for k in sorted(V) if os.path.exists(f'{up}/{name(k)}')]
        with ProcessPoolExecutor(8) as ex: print(*ex.map(build,jobs),sep='\n')
