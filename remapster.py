"""remapster.py view [map...]     number what Remapster drew on its map -> review/remapster-base/view/, scale 0.625
remapster.py build [map...]    [S] maps on Remapster's drawing of the present-day area -> review/remapster-base/new/
Run pairs.py and paper.py first; also needs the plain upscales. Settings per map: remapster.json, coordinates in
pixels of the view (1280x1280):
drop   parts to replace with empty paper, by their box in the view (numbers shift when the paper changes); banner: the title's box
shape  {at: [x,y] of ground with the wanted color, fill: [polygons], ink: [lines]} ground and outline drawn by hand, corners rounded; col, width of the lines
nobrown true: leave out XIVision's own brown drawing; color: [box, [r,g,b]] color of XIVision's lines in a box; nomark boxes in pixels of the original where XIVision's lines are left out; move: [[box],[dx,dy]] parts to move
cut    boxes or polygons to replace with paper, for lines and tags attached to the land
fill   boxes on the land to fill with the ground color around them; line: [[x,y],...] thin lines to remove
patch  [box or ['o',x,y,rx,ry], line, line...] the same, with the lines that ran there; ink: lines to draw
stroke: width of those lines (in half pixels), inkcolor; straight: true for corners instead of curves; thin: label lines; icon: extra icons, as in placed/
s      true: add [S] to the title; title: other text; compass: 'left'/'right' to move it there
text   [style, text, x, y, height of a capital]; skip: texts of XIVision to leave out; also: brown texts to take over; marks: false for no lines and arrows"""
import sys,os,json
from concurrent.futures import ProcessPoolExecutor
import numpy as np
from PIL import Image,ImageDraw,ImageFont
from scipy import ndimage as N
import labels as LB,pasteicons
B='review/remapster-base/'; V=1.6; W=2048
SHIFT={f'rom_285_{n}' for n in(34,35,40,41,42,44,48,50,53,54,55,73,74,75,76,77)}      # XIVision is 1 pixel too high here
INK=np.array([118,76,38],np.float32)
rgb=lambda p:np.asarray(Image.open(p).convert('RGB'),np.float32)
def poly(ps,scale=V):
    m=Image.new('L',(W,W)); d=ImageDraw.Draw(m)
    for p in ps:
        if not isinstance(p[0],(list,tuple)): x0,y0,x1,y1=p; p=[(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
        d.polygon([(x*scale,y*scale) for x,y in p],fill=255)
    return np.asarray(m)>0
def curve(p,n=8):
    """Smooth line through the points (Catmull-Rom); [cx,cy,r,from,to] is an arc in degrees."""
    if not isinstance(p[0],(list,tuple)):
        c,d,r,f,t=p; q=np.radians(np.linspace(f,t,40)); return [(c+r*np.cos(v),d+r*np.sin(v)) for v in q]
    if len(p)<3: return p
    q=np.array([p[0],*p,p[-1]],float); out=[]
    if tuple(p[0])==tuple(p[-1]): q[0],q[-1]=p[-2],p[1]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for t in np.arange(n)/n: out.append(tuple(.5*(2*b+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(3*b-a-3*c+d)*t**3)))
    return out+[tuple(p[-1])]
def draw(a,lines,col=(92,52,14),width=9):
    big=Image.new('L',(W*2,W*2)); d=ImageDraw.Draw(big)
    for l in lines: d.line([(x*V*2,y*V*2) for x,y in l],fill=255,width=width,joint='curve')
    k=N.gaussian_filter(np.asarray(big.reduce(2),np.float32)/255,.6)[...,None]; a[:]=a*(1-k)+np.array(col,np.float32)*k
def parts(a,P):
    d=np.abs(a-P).max(-1); d[:72]=d[1976:]=0; d[:,:72]=d[:,1976:]=0
    k=N.binary_opening(d>22,np.ones((2,2))); lab,n=N.label(N.binary_dilation(k,iterations=9)); lab=lab*k; size=np.bincount(lab.ravel(),minlength=n+1); out=[]
    for i,s in enumerate(N.find_objects(lab)):
        if s is not None and size[i+1]>=40: out.append((i+1,s[1].start,s[0].start,s[1].stop,s[0].stop,int(size[i+1])))
    return lab,out
def find(L,b):
    r=min(L,key=lambda l:sum(abs(l[i+1]-b[i]*V) for i in range(4))); assert sum(abs(r[i+1]-b[i]*V) for i in range(4))<110,('no such part',b); return r
def land(m):
    """Remapster's map; the purple Abyssea map gets the color of the normal paper."""
    a=rgb(B+f'remap/{m}.png')
    if m!='rom_285_35': return a
    P,Q=rgb(B+'paper-land.png'),rgb(B+'paper-abyssea.png'); r=np.stack([N.gaussian_filter(N.median_filter(P[::4,::4,i]/np.maximum(Q[::4,::4,i],1),15),6) for i in range(3)],-1)
    r=np.stack([np.asarray(Image.fromarray(r[...,i].astype(np.float32)).resize((W,W),Image.BICUBIC)) for i in range(3)],-1); a=np.clip(a*r,0,255)
    e=np.zeros((W,W),np.float32); e[72:1976,72:1976]=1; e=N.gaussian_filter(e,3)[...,None]; d=np.abs(a-P).max(-1); e[...,0]*=np.clip(N.gaussian_filter(N.maximum_filter(np.where(N.binary_opening(d>34,np.ones((2,2))),1.,0),9),3)*2,0,1)*(np.arange(W)[:,None]<1760); return a*e+P*(1-e)
def view(m):
    P=rgb(B+'paper-land.png'); a=land(m); lab,L=parts(a,P); im=Image.fromarray(np.uint8(a)); d=ImageDraw.Draw(im); f=ImageFont.truetype('/usr/share/wine/fonts/tahoma.ttf',30)
    for n,(i,x0,y0,x1,y1,c) in enumerate(L): d.rectangle((x0-4,y0-4,x1+4,y1+4),outline=(0,0,255),width=2); d.text((x1+6,y0-6),str(n),(255,0,0),font=f)
    os.makedirs(B+'view',exist_ok=True); im.resize((1280,1280),3).save(B+f'view/{m}.png')
def across(a,ps,w=5):
    """Remove thin lines: fill from both sides across the line."""
    acc=np.zeros_like(a); cnt=np.zeros(a.shape[:2])
    for p in ps:
        for (x0,y0),(x1,y1) in zip(p,p[1:]):
            x0,y0,x1,y1=(v*V for v in(x0,y0,x1,y1)); n=np.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/n,(y1-y0)/n; t=np.arange(-3,n+3,.4)
            side=lambda k:np.stack([N.map_coordinates(a[...,c],[y0+uy*t+ux*k,x0+ux*t-uy*k],order=1) for c in range(3)],-1)
            lo,hi=side(-w-1),side(w+1)
            for o in np.arange(-w,w+.1,.4):
                yy=np.round(y0+uy*t+ux*o).astype(int); xx=np.round(x0+ux*t-uy*o).astype(int); f=(o+w)/(2*w); np.add.at(acc,(yy,xx),lo*(1-f)+hi*f); np.add.at(cnt,(yy,xx),1)
    z=cnt>0; a[z]=(acc[z]/cnt[z][:,None])
def snap(lines,ln,x0,y0,straight):
    """Connect the loose ends of the given lines to the lines that stop at the edge of the patch."""
    ends=[tuple(p) for l in lines if isinstance(l[0],(list,tuple)) for p in(l[0],l[-1])]; Y,X=np.nonzero(ln); out=[]
    for l in lines:
        if not isinstance(l[0],(list,tuple)) or not len(X): out.append(l); continue
        l=[tuple(p) for p in l]
        for e in(0,-1):
            px,py=l[e][0]*V-x0,l[e][1]*V-y0; d=np.hypot(X-px,Y-py); i=d.argmin()
            if ends.count(l[e])>1 or d[i]>7: continue
            c=np.hypot(X-X[i],Y-Y[i])<4; cx,cy=(X[c].mean()+x0)/V,(Y[c].mean()+y0)/V
            if straight and len(l)==2:
                if l[0][0]==l[1][0]: l=[(cx,l[0][1]),(cx,l[1][1])]
                elif l[0][1]==l[1][1]: l=[(l[0][0],cy),(l[1][0],cy)]
                l[e]=(cx,cy)
            elif np.hypot(cx-l[e][0],cy-l[e][1])<2: l[e]=(cx,cy)
            else: l=[(cx,cy)]+l if e==0 else l+[(cx,cy)]
        out.append(l)
    return out
def patch(q,box,lines,width,straight):
    """Fill a box (or ellipse 'o') with the ground around it; ground does not spread across the lines, which are drawn again. q: map / paper * 100."""
    m=poly([box]) if not isinstance(box[0],str) else poly([curve([(box[1]+box[3]*np.cos(v),box[2]+box[4]*np.sin(v)) for v in np.linspace(0,2*np.pi,17)])])
    ys,xs=np.nonzero(m); y0,y1,x0,x1=ys.min()-22,ys.max()+23,xs.min()-22,xs.max()+23; z=np.s_[y0:y1,x0:x1]; T=q[z].copy(); M=m[z]
    lum=T.mean(-1); ground=N.percentile_filter(lum[::2,::2],70,11).repeat(2,0).repeat(2,1)[:lum.shape[0],:lum.shape[1]]; ln=(lum<ground*.75)&~M; dt=N.distance_transform_edt(ln); ridge=(dt==N.maximum_filter(dt,3))&(dt>1)
    if ridge.sum()>12: width=int(np.clip(round(float(np.median(dt[ridge]))*4-1),4,11))
    L=[l if straight else curve(l) for l in snap(lines,ln,x0,y0,straight)]
    im=Image.new('L',(W,W)); d=ImageDraw.Draw(im)
    for l in L: d.line([(x*V,y*V) for x,y in l],fill=255,width=3)
    wall=(np.asarray(im)[z]>0)
    seed=~M&~N.binary_dilation((lum<ground-9)|(lum>ground+7),iterations=2)&~wall; w=seed.astype(np.float32); v=T*w[...,None]; free=(~wall).astype(np.float32); f3=free[...,None]
    n=lambda p:(np.roll(p,1,0)+np.roll(p,-1,0)+np.roll(p,1,1)+np.roll(p,-1,1))/4
    for _ in range(min(9000,max(700,int(.35*min(m.any(0).sum(),m.any(1).sum())**2)))):
        w2,v2=n(w)*free,n(v)*f3; w=np.where(seed,1,w2); v=np.where(seed[...,None],T,v2)
    g=v/np.maximum(w,1e-7)[...,None]; near=N.distance_transform_edt(w<1e-6,return_distances=False,return_indices=True); g=g[near[0],near[1]]
    al=np.clip(N.gaussian_filter(M.astype(np.float32),.8)*1.6-.3,0,1)[...,None]; q[z]=T*(1-al)+g*al
    dark=lum<ground*.55; col=np.median(T[dark&~M],0) if (dark&~M).sum()>25 else (38,24,8); draw(q,L,col,width)
def glyph(text,h,style='serif'):
    """Text in P052, cap height h; returns coverage and the baseline's distance from the top."""
    f=ImageFont.truetype('/usr/share/fonts/urw-base35/P052-%s.otf'%('Italic' if style=='italic' else 'Roman'),round(h*4/.70)); im=Image.new('L',(int(f.getlength(text))+80,round(h*9))); ImageDraw.Draw(im).text((40,h*6),text,255,font=f,anchor='ls',stroke_width=1)
    x0,_,x1,_=im.getbbox(); im=im.crop((x0-x0%4,0,x1+4,im.height)); return np.asarray(im.reduce(4),np.float32)/255,round(h*1.5)
def stamp(a,c,x,y,col=INK,glow=.45):
    """Coverage c with its top left at x,y, with Remapster's light glow behind it."""
    pad=16; c=np.pad(c,pad); x,y=round(x)-pad,round(y)-pad; h,w=c.shape; s=np.s_[max(y,0):y+h,max(x,0):x+w]; c=c[max(-y,0):,max(-x,0):][:a[s].shape[0],:a[s].shape[1]]
    g=np.clip(N.gaussian_filter(c,4.5)*2,0,1)[...,None]*glow; c=c[...,None]; t=a[s]*(1-g)+np.array([250,230,180],np.float32)*g; a[s]=t*(1-c)+np.asarray(col,np.float32)*c
def matte(m,F,nomark=(),nobrown=False,color=()):
    """XIVision's arrows, lines and crosses: coverage and color at full size, from the plain upscale."""
    s,g=rgb(f'src/{m}.png'),rgb(f'game/{m}.png'); dy=1 if m in SHIFT else 0
    if dy: g=np.roll(g,-1,0)
    d=np.abs(s-g).max(-1)<40; T=np.empty_like(g)
    for i in range(3): p=np.polyfit(g[d][:,i],s[d][:,i],1); T[...,i]=g[...,i]*p[0]+p[1]
    low=np.stack([N.gaussian_filter(np.where(np.abs(s-T).max(-1)<30,s[...,i]-T[...,i],0),6) for i in range(3)],-1); T=T+low; e=np.abs(s-T).max(-1)
    k=e>38; txt=np.zeros((512,512),bool)
    for l in F: txt|=LB.place(LB.ink(l['font'],l['text'],l['track'],LB.WEIGHT[l['style']]),l['box'],(512,512))>.04
    k&=~N.binary_dilation(txt,iterations=2); k[470:490,15:285]=False; k[:18]=k[-18:]=False; k[:,:18]=k[:,-18:]=False
    ps=f'placed/{m}.json'
    if os.path.exists(ps):
        for _,x,y,*b in json.load(open(ps)):
            if b: x0,y0,x1,y1=b[0]; k[y0:y1,x0:x1]=False
    for x0,y0,x1,y1 in nomark: k[y0:y1,x0:x1]=False
    r,gr,b=np.moveaxis(s,-1,0); kind=np.full(k.shape,1); kind[(gr>r+28)&(gr>b+28)]=2; kind[(r>gr+75)&(r>b+60)]=3; kind[(b>gr+25)&(b>r+25)]=4; kind[(b>gr+30)&(r>gr+30)]=5; kind[(kind==1)&(s.min(-1)>205)]=6; lab=np.zeros(k.shape,int); n=0
    for c in range(1,7):
        q,m1=N.label(k&(kind==c),np.ones((3,3))); size=np.bincount(q.ravel()); ok=(q>0)&(size[q]>=3); lab[ok]=q[ok]+n; n+=m1
    U=rgb(f'out/seedvr2-7b/{m}.png'); bg=np.stack([np.asarray(Image.fromarray(T[...,i].astype(np.float32)).resize((W,W),Image.BICUBIC)) for i in range(3)],-1)
    C=np.zeros((W,W),np.float32); O=np.zeros((W,W,3),np.float32); info=[]
    for i,q in enumerate(N.find_objects(lab)):
        if q is None: continue
        c=lab[q]==i+1; col=np.median(s[q][c][np.argsort(-e[q][c])[:max(3,c.sum()//3)]],0); y0,y1,x0,x1=max(q[0].start-2,0),q[0].stop+2,max(q[1].start-2,0),q[1].stop+2
        own=[v for (cx0,cy0,cx1,cy1),v in color if cx0<=(q[1].start+q[1].stop)/2<=cx1 and cy0<=(q[0].start+q[0].stop)/2<=cy1]
        if own: col=np.array(own[0],np.float32)
        elif nobrown and kind[q][c][0]==1 and col[0]-col[2]>25: continue
        elif c.sum()<15 and 100<col[0]<240 and 35<col[0]-col[2]<140 and col[1]<col[0]: continue      # discolored paper around an icon
        near=N.binary_dilation(lab[y0:y1,x0:x1]==i+1,iterations=2); near=np.kron(near,np.ones((4,4)))>0; z=np.s_[y0*4:y1*4,x0*4:x1*4]; near=near[:C[z].shape[0],:C[z].shape[1]]; v=bg[z]-col
        cov=((bg[z]-U[z])*v).sum(-1)/((v**2).sum(-1)+1); cov=np.clip((cov-.35)/.3,0,1)*near; up=cov>C[z]; C[z][up]=cov[up]; O[z][up]=col; info.append((x0+2,y0+2,x1-2,y1-2,int(c.sum()),tuple(int(v) for v in col)))
    solid=N.binary_opening(k&((kind>1)|(s.mean(-1)<90)),np.ones((3,3))); sl,sn=N.label(solid); size=np.bincount(sl.ravel()); solid&=size[sl]>=16; big=np.kron(N.binary_dilation(solid,iterations=1)&N.binary_dilation(k),np.ones((4,4)))>0      # dots and gates: the upscale's own colors
    if solid.any():
        cov=np.clip((np.abs(U-bg).max(-1)-30)/45,0,1)*big; i=N.distance_transform_edt(~((cov>=1)&np.kron(solid,np.ones((4,4))).astype(bool)),return_distances=False,return_indices=True); C=np.where(big,cov,C); O=np.where(big[...,None],U[i[0],i[1]],O)
    C=np.clip((N.gaussian_filter(C,1)-.3)/.4,0,1); w=N.gaussian_filter((O.sum(-1)>0).astype(np.float32),2)+1e-4; O=np.where(O.sum(-1,keepdims=True)>0,O,np.stack([N.gaussian_filter(O[...,i],2)/w for i in range(3)],-1))
    if dy: C=np.roll(C,4,0); O=np.roll(O,4,0)
    return C,O,info
def build(m):
    o=json.load(open('remapster.json'))[m]; P=rgb(B+'paper-land.png'); src=land(m); a=src.copy(); lab,L=parts(a,P); t=o.get('banner'); out=[find(L,b)[0] for b in o.get('drop',[])+([t] if t else [])]
    drop=np.isin(lab,out); good=(lab>0)&~drop; drop=N.binary_dilation(drop,iterations=11)&~N.binary_dilation(good,iterations=2)
    drop|=poly(o.get('cut',[]))
    al=np.clip(N.gaussian_filter(drop.astype(np.float32),1)*1.5,0,1)[...,None]; a=a*(1-al)+P*al
    q=100*a/np.maximum(P,8); across(q,o.get('line',[])); lw=o.get('stroke',5); st=bool(o.get('straight'))      # the drawing without paper and grid
    for b in [*o.get('fill',[]),*o.get('flat',[])]: patch(q,b,[],lw,st)
    for b,*l in o.get('patch',[]): patch(q,b,l,lw,st)
    a=np.clip(q*np.maximum(P,8)/100,0,255)
    for h in o.get('shape',[]):
        x,y=(round(v*V) for v in h['at']); z=np.s_[y-3:y+4,x-3:x+4]; r=np.median((a[z]/np.maximum(P[z],8)).reshape(-1,3),0) if h['at']!=[0,0] else np.ones(3)
        k=N.gaussian_filter(poly([curve(f) for f in h['fill']]).astype(np.float32),.8)[...,None]; a=a*(1-k)+P*r*k; draw(a,[curve(l) for l in h.get('ink',[])],h.get('col',(92,52,14)),h.get('width',lw))
    draw(a,[l if st else curve(l) for l in o.get('ink',[])],o.get('inkcolor',(92,52,14)),lw); draw(a,o.get('thin',[]),(120,82,40),3)
    for bx,(dx,dy) in o.get('move',[]):
        x0,y0,x1,y1=(round(v*V) for v in bx); dx,dy=round(dx*V),round(dy*V); r=a[y0:y1,x0:x1]/np.maximum(P[y0:y1,x0:x1],1); a[y0:y1,x0:x1]=P[y0:y1,x0:x1]; a[y0+dy:y1+dy,x0+dx:x1+dx]*=np.clip(r,0,1.4)
    if o.get('compass'):
        D=rgb(B+'remap/rom_285_37.png'); r=(D/np.maximum(P,1)); x0,y0,x1,y1=CB=(1530,1480,1930,1935); dx,dyy={'right':(0,0),'left':(-1408,0)}[o['compass']]; q=np.s_[y0+dyy:y1+dyy,x0+dx:x1+dx]; a[q]=P[q]*r[y0:y1,x0:x1]
    for x0,y0,x1,y1 in o.get('arrow',[]):      # Remapster's style: thin tail, long head
        n=np.hypot(x1-x0,y1-y0); ux,uy=(x1-x0)/n,(y1-y0)/n; hx,hy=x1-ux*20,y1-uy*20; k=N.gaussian_filter(poly([[(x0,y0),(hx-uy*1.6,hy+ux*1.6),(hx-ux*2-uy*5.5,hy-uy*2+ux*5.5),(x1,y1),(hx-ux*2+uy*5.5,hy-uy*2-ux*5.5),(hx+uy*1.6,hy-ux*1.6)]]).astype(np.float32),.8)[...,None]*.9; a=a*(1-k)+np.array([140,100,56],np.float32)*k
    if t: title(a,P,src,[round(v*V) for v in t],o,m)
    for st,text,x,y,h,*c in o.get('text',[]):
        g,b=glyph(text,h,st); stamp(a,g,x*V,y*V-b,c[0] if c else ((168,128,84) if st=='italic' else INK))
    dy=4 if m in SHIFT else 0; ff=f'fitted/{m}.json'; F=json.load(open(ff)) if os.path.exists(ff) else []; info=[]
    if F or o.get('marks'):
        tt=[[max(int(l['box'][0])-14,0),max(int(l['box'][1])-9,0),int(l['box'][2])+45,int(l['box'][3])+9] for l in F if l['style']=='serif' and l['text'].isupper() and len(l['text'])>6]      # the original title
        if o.get('marks',True): C,O,info=matte(m,F,[*o.get('nomark',[]),*tt],o.get('nobrown'),o.get('color',())); a=a*(1-C[...,None])+O*C[...,None]
        for l in F:
            if l['text']=='[S]' and any(x0<=l['box'][0]<=x1+20 and y0-4<=l['box'][1]<=y1 for x0,y0,x1,y1 in tt+o.get('nomark',[])): continue      # already in the title or label
            if l['text'] in o.get('skip',[]) or (l['style'] in('serif','italic') and l['text'] not in o.get('also',[])): continue
            g=LB.place(LB.ink(l['font'],l['text'],l['track'],LB.WEIGHT[l['style']]),l['box'],(512,512),4); g=np.roll(g,dy,0); halo=np.clip(N.gaussian_filter(g,5)*2,0,1)[...,None]*.35
            a=a*(1-halo)+np.array([250,230,180],np.float32)*halo; a=a*(1-g[...,None])+np.array(l['color'],np.float32)*g[...,None]
    a=a*np.clip(np.asarray(Image.open(B+f'remap/{m}-alpha.png'),np.float32)[...,None]/128,0,1)      # black around the paper, as in the game
    im=Image.fromarray(np.uint8(np.clip(a,0,255)+.5)); ps=f'placed/{m}.json'
    if os.path.exists(ps): im=pasteicons.paste(im,[[n,x,y+dy/4,*b] for n,x,y,*b in json.load(open(ps))+o.get('icon',[]) if not n.startswith('emblem') and n not in o.get('noicon',[])],Image.open(f'src/{m}.png'))
    os.makedirs(B+'new',exist_ok=True); im.save(B+f'new/{m}.png'); return m,info
def title(a,P,src,box,o,m):
    D=rgb(B+'remap/rom_285_37.png'); r=D/np.maximum(P,1); _,DL=parts(D,P); bx=min(DL,key=lambda l:l[2])[1:5]; p=10; r=r[bx[1]-p:bx[3]+p,bx[0]-p:bx[2]+p].copy(); w=r.shape[1]
    r[45:105,330:w-330]=1; X0,Y0,X1,Y1=box; q=src[Y0+22:Y0+90,X0+150:X1-150]/np.maximum(P[Y0+22:Y0+90,X0+150:X1-150],1)      # this title's letters
    dark=(q.mean(-1)<.78); xs=np.flatnonzero(dark[6:-6].sum(0)>2); gap=np.flatnonzero(np.diff(xs)>45); mid=q.shape[1]//2; lo=max([xs[i+1] for i in gap if xs[i+1]<mid],default=xs[0]); hi=min([xs[i] for i in gap if xs[i]>mid],default=xs[-1]); xs=xs[(xs>=lo)&(xs<=hi)]; q=q[:,max(xs[0]-9,0):xs[-1]+10]; dark=dark[:,max(xs[0]-9,0):xs[-1]+10]; ys=np.flatnonzero(dark.sum(1)>dark.sum(1).max()*.35); base,cap=ys[-1]+1,ys[-1]+1-ys[0]
    s=None; cap=36 if o.get('title') else cap; tw=q.shape[1]
    if o.get('s'): s,b=glyph('[S]',cap); tw+=s.shape[1]+16
    if o.get('title'): own,ob=glyph(o['title'],cap); tw=own.shape[1]
    bw=max(X1-X0,tw+2*175)-0; half=w//2; need=bw+2*p; L,R=r[:,:half],r[:,half:]; e=need-w
    if e>0: r=np.concatenate([L,np.repeat(r[:,half:half+1],e,1),R],1)
    elif e<0: r=np.concatenate([L[:,:half+e//2],R[:,-(need-(half+e//2)):]],1)
    cx=(X0+X1)//2; x=min(max(cx-need//2,60),W-60-need); y=Y0-p; z=np.s_[y:y+r.shape[0],x:x+need]; a[z]=P[z]*r[:a[z].shape[0]]
    tx=x+(need-tw)//2
    if o.get('title'): stamp(a,own,tx,Y0+22+base-ob,(122,82,42),.35); return
    z=np.s_[Y0+22:Y0+90,tx:tx+q.shape[1]]; a[z]=P[z]*q
    if s is not None: stamp(a,s,tx+q.shape[1]+6,Y0+22+base-b,np.median(P[z][dark[:, :]]*q[dark],0),.35)
if __name__=='__main__':
    ms=['rom_285_'+n.split('_')[-1] for n in sys.argv[2:]] or list(json.load(open(B+'pairs.json' if sys.argv[1]=='view' else 'remapster.json')))
    with ProcessPoolExecutor(8) as ex:
        for r in ex.map({'view':view,'build':build}[sys.argv[1]],ms):
            if r: print(r[0],*r[1])
