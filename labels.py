"""labels.py fit IN.png LABELS.json FITTED.json      match font, size and position of each label to the original pixels
labels.py clean IN.png FITTED.json CLEAN.png        erase the labels and smooth the palette dithering
labels.py draw UPSCALED.png FITTED.json OUT.png IN.png PLAIN.png   draw the labels at full size; icons come from
                                                    PLAIN.png, the upscale of the untouched IN.png
LABELS.json: [style, text, x0, y0, x1, y1] per label, in pixels of the original (box around the ink); optionally the color as a seventh item, for damaged maps."""
import os,sys,json,glob,subprocess
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as N, optimize as O
def fonts(style):
    if style in('sans','bold'): return ['/usr/share/wine/fonts/tahoma.ttf']      # XIVision's own labels: Tahoma, 10 pixels
    if style in ARIAL: return fc('Liberation Sans:style='+ARIAL[style][1])       # Arial's metrics; Remnants maps and Windurst Waters [S]
    return fc('P052:style=Italic') if style=='italic' else fc('P052:style=Regular')
SANS=10
ARIAL=dict(arial5b=(5.35,'Bold'),arial7=(6.75,'Regular'),arial7b=(6.75,'Bold'),arial8=(8,'Regular'),arial8i=(8,'Italic'))      # style: size in pixels, variant
PX=dict(sans=SANS,bold=SANS,**{k:v[0] for k,v in ARIAL.items()})       # styles of a fixed size
FRAME=16      # width of the border with the grid letters, also taken from the plain upscale
EDGE=float(os.environ.get('EDGE',32))
def fc(*p): return list(dict.fromkeys(subprocess.check_output(['fc-match','-f','%{file}|%{index}',x],text=True) for x in p))
WEIGHT=dict(sans=3,bold=5,serif=2,italic=2,**{k:4 for k in ARIAL})     # stroke added around the letters, at 160 pixels: the original's are heavier
def ink(font,text,track,stroke=0,size=160):
    """Glyph coverage cropped to the ink, `track` is extra letter spacing in units of the font size."""
    p,_,i=font.partition('|'); f=ImageFont.truetype(p,size,index=int(i or 0)&0xffff)
    if i and int(i)>>16: 
        try: f.set_variation_by_axes([400])
        except Exception: pass
    im=Image.new('L',(int(f.getlength(text)+len(text)*max(track,0)*size)+2*size,3*size)); d=ImageDraw.Draw(im); x=size
    for k,c in enumerate(text):
        d.text((x,size/2),c,255,font=f,stroke_width=stroke); x+=f.getlength(text[k:k+2])-(f.getlength(text[k+1]) if k+1<len(text) else 0)+track*size
    return im.crop(im.getbbox())
def place(g,box,shape,s=1):
    """Coverage of glyph image g stretched into `box`, on a canvas of `shape` times s."""
    x0,y0,x1,y1=(v*s for v in box); ss=8 if s==1 else 4; h,w=shape[0]*s,shape[1]*s
    X0,Y0=max(int(x0)-3,0),max(int(y0)-3,0); W,H=min(int(x1)+4,w)-X0,min(int(y1)+4,h)-Y0
    a=g.width/((x1-x0)*ss); b=g.height/((y1-y0)*ss)
    k=max(a,b); g2=g.reduce(max(1,int(k))) if k>=2 else g; a*=g2.width/g.width; b*=g2.height/g.height
    t=g2.transform((W*ss,H*ss),Image.AFFINE,(a,0,-(x0-X0)*ss*a,0,b,-(y0-Y0)*ss*b),Image.BILINEAR)
    out=np.zeros((h,w),np.float32); out[Y0:Y0+H,X0:X0+W]=np.asarray(t.reduce(ss),np.float32)/255
    return out
def natural(g,x,y,px=SANS): return (x,y,x+g.width*px/160,y+g.height*px/160)
def fit1(job):
    a,(style,text,*box)=job; x0,y0,x1,y1=box
    sl=np.s_[max(int(y0)-4,0):int(y1)+5,max(int(x0)-4,0):int(x1)+5]; ox,oy=sl[1].start,sl[0].start; c=a[sl]
    bg=np.stack([N.gaussian_filter(N.percentile_filter(c[...,i],70,9),2) for i in range(3)],-1); d=bg-c; tgt=d.sum(-1); best=None
    if style in PX and np.median(c[tgt>np.percentile(tgt,90)],0)[0]>200: tgt=d[...,1]+d[...,2]      # red label
    tt=tgt-tgt.mean(); sans=style in PX; fine=1000 if style in ARIAL else 100      # long lines need finer spacing
    for f in fonts(style):
        cache={}
        def glyph(tr):
            tr=round(tr*fine)/fine
            if tr not in cache: cache[tr]=ink(f,text,tr,WEIGHT[style])
            return cache[tr]
        def cost(p):
            if abs(p[-1])>.3: return 1
            g=glyph(p[-1]); b=natural(g,*p[:2],PX[style]) if sans else p[:4]
            if b[2]-b[0]<5 or b[3]-b[1]<3: return 1
            m=N.gaussian_filter(place(g,(b[0]-ox,b[1]-oy,b[2]-ox,b[3]-oy),tgt.shape),.35); mm=m-m.mean()
            return 1-(mm*tt).sum()/np.sqrt((mm**2).sum()*(tt**2).sum()+1e-9)
        for tr in((.0,) if style in ARIAL else (.0,.05,.1) if sans else (-.02,.04)):
            p0=np.array([x0,y0,tr] if sans else [*box,tr]); step=[1.2]*(len(p0)-1)+[.005 if style in ARIAL else .04]
            r=O.minimize(cost,p0,method='Nelder-Mead',options=dict(initial_simplex=np.vstack([p0,p0+np.diag(step)]),maxiter=200,xatol=.02,fatol=1e-4))
            if best is None or r.fun<best[0]: best=(r.fun,f,r.x)
    e,f,p=best; tr=round(p[-1]*fine)/fine; g=ink(f,text,tr,WEIGHT[style]); b=natural(g,*p[:2],PX[style]) if sans else p[:4]
    m=place(g,(b[0]-ox,b[1]-oy,b[2]-ox,b[3]-oy),tgt.shape); core=m>.3
    dark=core&(tgt>=np.percentile(tgt[core],94 if sans else 80)); col=np.median(c[dark],0)      # the letters' most solid pixels
    return dict(style=style,text=text,font=f,track=tr,box=[round(float(v),2) for v in b],color=[round(v) for v in col],match=round(1-e,3))
def fit(img,labels):
    a=np.asarray(img.convert('RGB'),np.float32)
    with ProcessPoolExecutor(6) as ex: res=list(ex.map(fit1,[(a,l[:6]) for l in labels]))
    for r,l in zip(res,labels):
        if len(l)>6: r['color']=l[6]
    for l in res: print(l['match'],l['text'],l['font'].split('/')[-1],l['track'],l['box'],l['color'])
    return res
def leftovers(a,labels):
    """Pixels of the original text just outside the fitted letters, by their color; without this they stay as smudges."""
    h,w=a.shape[:2]; out=np.zeros((h,w),bool)
    for l in labels:
        if l['style'] in('serif','italic') and not l['text'].isupper(): continue      # their color is close to the grid's and the coast's; banner titles are safe
        x0,y0,x1,y1=l['box']; wide,grow=(1,3) if l['style'] in('serif','italic') else (3,4)      # a title can be followed closely by an untyped "[S]"
        sl=np.s_[max(int(y0)-1,0):int(y1)+2,max(int(x0)-wide,0):int(x1)+wide+1]
        bg=np.median(a[max(int(y0)-6,0):int(y1)+7,max(int(x0)-6,0):int(x1)+7].reshape(-1,3),0); v=np.array(l['color'],np.float32)-bg; n=float(v@v)
        if n<60**2: continue
        g=N.binary_dilation(place(ink(l['font'],l['text'],l['track'],WEIGHT[l['style']]),l['box'],(h,w))>.04,np.ones((3,3)),grow)
        d=a[sl]-bg; t=d@v/n; off=np.linalg.norm(d-t[...,None]*v,axis=-1)
        out[sl]|=(t>.3)&(t<1.4)&(off<.35*np.sqrt(n)*t+14)&g[sl]
    return N.binary_dilation(out,np.ones((3,3)))
def clean(img,labels):
    a=np.asarray(img.convert('RGB'),np.float32).copy(); h,w=a.shape[:2]; mask=np.zeros((h,w),bool)
    for l in labels: mask|=place(ink(l['font'],l['text'],l['track'],WEIGHT[l['style']]),l['box'],(h,w))>.04
    mask=N.binary_dilation(mask,np.ones((3,3)))|leftovers(a,labels)
    src=a.copy()
    near=N.distance_transform_edt(mask,return_distances=False,return_indices=True); a[mask]=a[near[0],near[1]][mask]
    for _ in range(400):                                   # smooth fill from the edges inward
        b=(np.roll(a,1,0)+np.roll(a,-1,0)+np.roll(a,1,1)+np.roll(a,-1,1))/4; a[mask]=b[mask]
    known=np.where(mask[...,None],np.nan,src)              # put the grid lines back where a label crossed them
    for axis in(0,1):
        k=known if axis==0 else known.transpose(1,0,2); A=a if axis==0 else a.transpose(1,0,2); M=mask if axis==0 else mask.T
        g=np.where(np.isnan(k),0,k).sum(-1); 
        R=src if axis==0 else src.transpose(1,0,2); S=R.sum(-1)
        grid=[c for c in range(20,w-20) if (S[:,c]<(S[:,c-3]+S[:,c-2]+S[:,c+2]+S[:,c+3])/4-6).mean()>.6]
        for c in sorted({c+e for c in grid for e in(-1,0,1)}):
            seg=M[:,c]
            if not seg.any() or M[:,c-3:c+4].all(): continue
            line=np.median((S[:,c]-(S[:,c-3]+S[:,c-2]+S[:,c+2]+S[:,c+3])/4)[~seg])
            lab,n=N.label(seg)
            for i in range(1,n+1):
                r=np.flatnonzero(lab==i); lo,hi=max(r[0]-14,0),r[-1]+15; rows=[q for q in range(lo,min(hi,len(M))) if not M[q,c-3:c+4].any()]
                if len(rows)<8: continue
                side=(R[rows,c-3]+R[rows,c-2]+R[rows,c+2]+R[rows,c+3])/4; dd=R[rows,c]-side
                ok=dd.sum(-1)>line*2.5-40; dd=dd[ok]          # much darker than the grid line: an arrow or label line on top of it
                if len(dd)<4: continue
                if np.median(dd.sum(-1))<-6 and (dd.sum(-1)<0).mean()>.7: A[r,c]=A[r,c]+np.median(dd,0)
    # Dithering alternates per pixel; a small blur removes it, except at strong marks such as icons and arrows.
    # Half-treated coastlines get whiskers from SeedVR2, so EDGE must stay above their contrast.
    k=np.array([1,2,1])/4; bl=N.convolve1d(N.convolve1d(a,k,axis=0,mode='nearest'),k,axis=1,mode='nearest'); g=bl.sum(-1)/3
    edge=N.maximum_filter(N.gaussian_gradient_magnitude(g,.7),3); wgt=np.clip((edge-EDGE)/10,0,1)[...,None]
    return Image.fromarray(np.uint8(np.clip(a*wgt+bl*(1-wgt),0,255)+.5))
def icons(up,plain,img,labels,s=4):
    """Take the small, strongly colored marks (icons, arrows) from `plain`, the upscale of the untouched original."""
    a=np.asarray(img.convert('RGB'),np.float32); h,w=a.shape[:2]; t=np.zeros((h,w),bool)
    for l in labels: t|=place(ink(l['font'],l['text'],l['track'],WEIGHT[l['style']]),l['box'],(h,w))>.04
    paper=np.stack([N.median_filter(a[...,i],15) for i in range(3)],-1); d=np.abs(a-paper).max(-1)
    m=N.binary_dilation(d>75,iterations=1)&~N.binary_dilation(t,np.ones((5,5))); m&=~stubs(m,leftovers(a,[l for l in labels if l['style'] not in ARIAL])); m[:FRAME]=m[-FRAME:]=True; m[:,:FRAME]=m[:,-FRAME:]=True
    m=N.gaussian_filter(np.kron(m,np.ones((s,s))).astype(np.float32),1.2)[...,None]
    return Image.fromarray(np.uint8(np.asarray(plain.convert('RGB'))*m+np.asarray(up.convert('RGB'))*(1-m)+.5))
def stubs(marks,left):
    """Marks that are only a narrow upright piece of an erased letter: these must not come back from the plain upscale."""
    lab,n=N.label(marks,np.ones((3,3))); out=np.zeros(marks.shape,bool)
    for i,sl in enumerate(N.find_objects(lab),1):
        c=lab[sl]==i
        if c.shape[1]<=4 and c.shape[0]>=6 and left[sl][c].mean()>.6: out[sl]|=c
    return out
def draw(img,labels,s=4):
    a=np.asarray(img.convert('RGB'),np.float32); h,w=a.shape[:2]
    for l in labels:
        m=place(ink(l['font'],l['text'],l['track'],WEIGHT[l['style']]),l['box'],(h//s,w//s),s)[...,None]; a=a*(1-m)+np.array(l['color'],np.float32)*m
    return Image.fromarray(np.uint8(a+.5))
if __name__=='__main__':
    cmd,i,j,o=sys.argv[1:5]; im=Image.open(i); L=json.load(open(j))
    if cmd=='draw': im=icons(im,Image.open(sys.argv[6]),Image.open(sys.argv[5]),L)
    if cmd=='fit': json.dump(fit(im,L),open(o,'w'),indent=1,ensure_ascii=False)
    else: {'clean':clean,'draw':draw}[cmd](im,L).save(o)
