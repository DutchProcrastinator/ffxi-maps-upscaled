"""pasteicons.py erase IN.png PLACED.json OUT.png          remove the small icons from the original map, before upscaling
pasteicons.py paste UPSCALED.png PLACED.json OUT.png IN.png   paste the icons of icons/icons-upscaled.jpeg at full size
PLACED.json: [name, center x, center y, [x0, y0, x1, y1]] per icon, in pixels of the original. The box is the area to
erase, including the discolored pixels around the icon; without a box nothing is erased (for the faint emblems)."""
import sys,json,numpy as np
from PIL import Image
from scipy import ndimage as N
FLAT=np.array([222,196,136],np.float32); S=4; PAD=3
def erase(img,placed):
    """Fill each box from its four edges, so that grid lines and coastlines keep running through it."""
    a=np.asarray(img.convert('RGB'),np.float32).copy()
    for _,_,_,*b in placed:
        if not b: continue
        x0,y0,x1,y1=b[0]; h,w=y1-y0,x1-x0
        L,R=a[y0-1:y1+1,x0-2:x0].mean(1),a[y0-1:y1+1,x1:x1+2].mean(1); T,B=a[y0-2:y0,x0-1:x1+1].mean(0),a[y1:y1+2,x0-1:x1+1].mean(0)
        for e in(L,R,T,B): m=np.median(e,0); e[np.abs(e-m).max(-1)>75]=m      # a label line that ends here must not run on
        u=(np.arange(w)+1)[None,:,None]/(w+1); v=(np.arange(h)+1)[:,None,None]/(h+1)
        tl,tr,bl,br=(T[0]+L[0])/2,(T[-1]+R[0])/2,(B[0]+L[-1])/2,(B[-1]+R[-1])/2
        a[y0:y1,x0:x1]=L[1:-1,None]*(1-u)+R[1:-1,None]*u+T[None,1:-1]*(1-v)+B[None,1:-1]*v-((1-u)*(1-v)*tl+u*(1-v)*tr+(1-u)*v*bl+u*v*br)
    return Image.fromarray(np.uint8(np.clip(a,0,255)+.5))
def icon(sheet,j):
    """Color, opacity and center of one icon, in pixels of the finished map."""
    k=sheet.width/560; x0,y0,x1,y1=j['box']; r=[x0-PAD,y0-PAD,x1+PAD,y1+PAD]; w,h=(r[2]-r[0])*S,(r[3]-r[1])*S
    c=np.asarray(sheet.resize((w,h),Image.LANCZOS,box=[v*k for v in r]),np.float32)
    rim=np.concatenate([c[:3].reshape(-1,3),c[-3:].reshape(-1,3),c[:,:3].reshape(-1,3),c[:,-3:].reshape(-1,3)]); bg=np.median(rim,0)
    if j['name'].startswith('emblem'): return .75*N.gaussian_filter(c-bg,(2,2,0)),None,(w/2,h/2)      # softened, to blend in with the paper
    d=np.abs(c-bg).max(-1); lab,n=N.label(d>60); size=np.bincount(lab.ravel()); size[0]=0; core=lab==size.argmax()     # drops loose specks
    core=N.binary_fill_holes(core); near=N.binary_dilation(core,iterations=1); inside=N.binary_erosion(core,iterations=2)
    al=np.clip((d-25)/75,0,1)*near; al[inside]=1
    src=N.distance_transform_edt(~(core&(d>100)|inside),return_distances=False,return_indices=True)        # edge pixels take the color inside: no paper rim
    col=np.where((al<1)[...,None],c[src[0],src[1]],c); y,x=np.nonzero(core)
    return col,al,((x.min()+x.max()+1)/2,(y.min()+y.max()+1)/2)
def paste(img,placed,small):
    a=np.asarray(img.convert('RGB'),np.float32).copy(); sheet=Image.open('icons/icons-upscaled.jpeg').convert('RGB')
    J={j['name']:j for j in json.load(open('icons/icons.json'))}
    for name,cx,cy,*_ in placed:
        col,al,(ix,iy)=icon(sheet,J[name]); h,w=col.shape[:2]; tx,ty=cx*S-ix,cy*S-iy; X,Y=int(np.floor(tx)),int(np.floor(ty)); sh=(ty-Y,tx-X)
        mv=lambda p,m:N.shift(np.pad(p,((0,1),(0,1)),m),sh,order=1,mode='nearest')
        area=np.s_[Y:Y+h+1,X:X+w+1]
        if al is None:      # emblem: paper with a print on it, laid over the map's own paper color
            sx0,sy0,sx1,sy1=J[name]['source']; m=np.asarray(small.convert('RGB'),np.float32); q=np.concatenate([m[sy0-4:sy0-1,sx0:sx1].reshape(-1,3),m[sy1+1:sy1+4,sx0:sx1].reshape(-1,3)])
            e=N.gaussian_filter(np.pad(np.ones((h-2*PAD*S+4,w-2*PAD*S+4)),PAD*S-2),1.5); o=np.median(q,0)+np.stack([mv(col[...,i],'edge') for i in range(3)],-1); al=e
        else: o=np.stack([mv(col[...,i],'edge') for i in range(3)],-1)
        t=mv(al,'constant')[...,None]; a[area]=a[area]*(1-t)+o*t
    return Image.fromarray(np.uint8(np.clip(a,0,255)+.5))
if __name__=='__main__':
    cmd,i,j,o=sys.argv[1:5]; im=Image.open(i); P=json.load(open(j))
    (erase(im,P) if cmd=='erase' else paste(im,P,Image.open(sys.argv[5]))).save(o)
