"""iconsheet.py CLUSTERS.json      one clean copy of every map icon -> icons/icons.png (original size, flat paper color),
icons/icons.json (name, cell, source map and box) and icons/preview.png (enlarged and named, only for looking up)."""
import sys,re,json,numpy as np
from PIL import Image,ImageDraw
from scipy import ndimage as N
C=json.load(open(sys.argv[1])); CELL,COLS,FLAT=40,14,np.array([222,196,136],np.float32)
# name: cluster (cleanest member), (cluster, member) or (map, box); 'T' = a tile copied whole
P=[('weapons',139,'T'),('armor',117,'T'),('items',82,'T'),('auction',83,'T'),('air-travel',89,'T'),('magic',90,'T'),('residential',112,'T'),
('black-1',(211,0)),('black-2',(211,1)),('black-3',(217,0)),('black-4',(224,0)),('black-5',(217,1)),('black-6',(217,2)),('red-1',('18_21',(248,57,259,68))),
('white-1',(212,9)),('white-2',(212,4)),('white-3',(212,6)),('white-4',(215,3)),('white-5',(214,4)),('white-6',(214,5)),('white-7',(212,11)),('white-8',(212,5)),('white-9',(214,6)),('white-10',(223,0)),('white-empty',213),
('pink-1',(187,0)),('pink-2',(187,1)),('pink-3',(179,0)),('pink-4',(187,2)),('green-1',(392,0)),('green-2',(270,0)),
('blue-big-1',(79,1)),('blue-big-2',(79,4)),('blue-big-3',(79,0)),('cyan-big-2',(84,0)),('cyan-big-3',(95,0)),('salmon-1',(115,1)),
('ring-white-large',43),('ring-gray-large',46),('ring-red-large',55),('ring-white',338),('ring-gray',411),('ring-red-soft',341),
('ring-red',183),('ring-green',186),('ring-blue',185),('ring-magenta',170),('ring-cyan',202),('ring-pink',192),('ring-pale-cyan',231),('ring-pale-green',159),
('ring-red-small',471),('ring-green-small',472),('ring-cyan-small',473),('ring-magenta-small',474),('ring-yellow-small',585),
('dot-teal-outlined',312),('dot-salmon-outlined',320),('dot-purple-outlined',323),('dot-orange-outlined',294),
('dot-red-tiny-ring',652),('dot-blue-tiny-ring',653),('dot-green-tiny-ring',531),('dot-black-light-ring',642),('hole-brown',438),
('altar-orange',296),('altar-crimson',299),('altar-blue',304),
('dot-blue-large',180),('dot-red-large',292),('dot-magenta-large',333),('dot-green-large',334),('dot-red',521),('dot-sky',522),('dot-lime',593),('dot-violet',594),
('dot-purple',491),('dot-orange',492),('dot-green',439),('dot-navy',516),('dot-blue',527),('dot-black',681),('dot-crimson',228),('dot-cyan',436),
('dot-pink',817),('dot-dark-green',818),('dot-indigo',761),('dot-light-blue',844),('dot-brown-orange',530),('dot-plum',394),
('dot-violet-soft',720),('dot-dark-blue',773),('dot-black-small',758),('dot-orange-red',850),
('tiny-black',915),('tiny-blue',841),('tiny-pink',843),('tiny-green',919),('tiny-red',('285_28',(160,120,166,126))),('tiny-sky',('285_18',(338,265,344,271))),('tiny-olive',('285_18',(338,251,345,257))),('tiny-dark-green',('285_18',(338,289,344,295))),('tiny-orange',917),('tiny-yellow',924),
('outpost',638),('fortification',682),('pixie',644),('pawprints',680),('triangle-yellow',(416,0)),
('maw',757),('square-blue',755),('square-bright-blue',866),('square-gray-blue',('18_11',(353,210,359,216))),('square-wine',834),('square-pink',845),('square-hatch',849),('monument',738,'R'),
('square-red',747),('square-azure',752),('square-green',923),('square-orange',('285_34',(69,448,75,454))),('square-purple',953),('square-brown',351),('square-glow',555),
('ring-purple',835),('ring-ward-green',862),('diamond-magenta',836),('diamond-orchid',848),('crystal-purple',445),
('star-blue',('282_127',(258,273,266,281)),'R'),('quest-blue',679),('quest-star',735),('quest-pink',959),
('gate-h',838),('gate-v',839),('door-orange-h',528,'R'),('door-orange-v',613,'R'),('door-red-v',943),('door-red-h',768),('door-brown-h',('285_34',(65,437,78,443))),
('rock-h',287),('rock-v',375),('lever-blue',791),('lever-cyan-h',873),('lever-cyan-v',765),('bridge',('285_51',(270,362,275,373))),
('ladder-1',771),('ladder-2',888),('ladder-3',795),('ladder-4',889),('ladder-5',690),
('cross-black',780),('cross-small',859),('cross-bold',558),('dot-brown',('284_80',(284,444,292,452))),('cross-gate',('283_97',(383,350,395,362))),
('face-green',520),('face-cyan',636),('face-yellow',457),('face-orange',658),('face-magenta',697),('face-violet',659),('face-gray',869),('face-teal-large',284),
('gem-start',195),('gem-nm',56,'N'),('escort-start-red',425),('escort-start-orange',450),('escort-start-magenta',453),('escort-goal-red',420),('escort-goal-orange',448),('escort-goal-magenta',455,'R'),
('door-destination',('283_119',(26,449,48,454))),('door-obstacle',('283_119',(26,456,48,462))),
('door-teal',('283_119',(217,215,223,218)),'R'),('door-cyan',('283_119',(261,198,267,201)),'R'),('door-brown',('283_120',(361,248,367,251)),'R'),
('door-violet-v',('283_120',(277,314,280,320)),'R'),('door-magenta-v',('283_120',(197,325,200,331)),'R'),('pin-navy',('285_77',(343,242,346,250)),'R'),('dot-forest',671),('room-tile',('285_16',(219,219,226,226)),'R'),
('emblem-bastok',('285_40',(372,339,430,396)),'E'),('emblem-windurst',('285_50',(359,314,414,369)),'E')]
im={}
def load(f):
    if f not in im: im[f]=np.asarray(Image.open(f).convert('RGB'),np.float32)
    return im[f]
def ring(a,b,g=4):
    x0,y0,x1,y1=b; m=np.ones((y1-y0+2*g,x1-x0+2*g),bool); m[g-1:-g+1,g-1:-g+1]=False
    return a[max(0,y0-g):y1+g,max(0,x0-g):x1+g][m[:a.shape[0],:a.shape[1]]] if y0>=g and x0>=g else a[y0:y1,x0:x1].reshape(-1,3)
def score(m): r=ring(load(m[0]),m[1:5]); return np.abs(r-np.median(r,0)).mean()+(20 if '/rom_285_2' in m[0] else 0)
ROUND=re.compile('black-|white-|red-1|pink-|green-|blue-big|cyan-big|salmon|ring-|dot-|altar|hole|face|outpost|fort|pixie|paw|crystal|quest-star')
def cut(src,kind,name):
    if isinstance(src,int): m=min(C[src]['m'],key=score); f,b=m[0],tuple(m[1:5])
    elif isinstance(src[1],int): m=C[src[0]]['m'][src[1]]; f,b=m[0],tuple(m[1:5])
    else: f,b=f'in-all/rom_{src[0]}.png',src[1]
    a=load(f); bg=np.median(ring(a,b),0); x0,y0,x1,y1=b
    if kind=='T': return f,b,a[y0:y1,x0:x1].copy()
    if kind=='E': return f,b,np.clip(FLAT+a[y0:y1,x0:x1]-bg,0,255)
    if kind=='N': cx,cy=(x0+x1)//2,(y0+y1)//2; b=(cx-6,cy-6,cx+7,cy+6); bg=np.median(ring(a,b,1),0)
    elif kind!='R': b=(x0-1,y0-1,x1+1,y1+1)
    p=a[b[1]:b[3],b[0]:b[2]]; d=np.abs(p-bg).max(-1)
    lab,n=N.label(d>30,np.ones((3,3))); size=np.bincount(lab.ravel())[1:]; keep=np.isin(lab,[i+1 for i in range(n) if size[i]>=.25*size.max()])
    keep=N.binary_fill_holes(keep); w=np.clip((d-20)/30,0,1)[...,None]          # the edge fades from paper to icon
    if ROUND.match(name):                                                   # round icons: nothing outside the ellipse
        h,w2=d.shape; yy,xx=np.mgrid[:h,:w2]; e=np.hypot((xx-(w2-1)/2)/(w2/2-.4),(yy-(h-1)/2)/(h/2-.4)); keep&=e<=1
    out=FLAT+(p-bg)*(1-w)*.5+(p-FLAT)*w; out[~keep]=FLAT
    return f,b,np.clip(out,0,255)
rows=-(-(len(P)-2)//COLS)+2; S=np.zeros((rows*CELL,COLS*CELL,3),np.float32)+FLAT; J=[]
for n,(name,src,*k) in enumerate(P):
    f,b,p=cut(src,k[0] if k else '',name); h,w=p.shape[:2]; big=k==['E']
    cx,cy,cw=((n-len(P)+2)*2*CELL,(rows-2)*CELL,2*CELL) if big else (n%COLS*CELL,n//COLS*CELL,CELL)
    assert w<=cw-6 and h<=cw-6,(name,w,h)
    x,y=cx+(cw-w)//2,cy+(cw-h)//2; S[y:y+h,x:x+w]=p
    J.append(dict(name=name,cell=[cx,cy,cx+cw,cy+cw],box=[x,y,x+w,y+h],map=f.split('/')[-1][:-4],source=list(b)))
s=Image.fromarray(np.uint8(S+.5)); s.save('icons/icons.png'); json.dump(J,open('icons/icons.json','w'),indent=1)
v=s.resize((s.width*3,s.height*3),0); d=ImageDraw.Draw(v)
for j in J: d.rectangle([c*3 for c in j['cell']],outline=(170,140,90)); d.text((j['cell'][0]*3+3,j['cell'][1]*3+2),j['name'],fill=(90,30,120))
v.save('icons/preview.png'); print(len(P),'icons',s.size)
