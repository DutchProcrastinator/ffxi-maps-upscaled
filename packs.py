"""packs.py VERSION DATZIP OUT
Make the release packs of VERSION (such as v1.2.0) in the folder OUT, from DATZIP (a release zip with the 2048 DATs)
and done/ (the same maps before compression): DATs in 1024, images in 2048 and 1024, and both for Mappy, FFXIDB and Ashita's Minimap
plugin (GIF, named as for Mappy; not tested with Ashita).
Mappy's file names come from mappy.json: Mappy numbers floors its own way, so they were matched picture by picture. Needs 7z."""
import sys,os,re,json,shutil,subprocess,zipfile,collections
from concurrent.futures import ProcessPoolExecutor
from PIL import Image,ImageChops,ImageStat
import ffximap as F
MOD='ffxi-maps-upscaled'
def half(im):
    """Half size. Colors are weighted by alpha, so that nothing outside the paper bleeds into its edge."""
    top=im.getchannel('A').getextrema()[1]      # 255, or 136 in maps that use the game's half range
    im=im.copy(); im.putalpha(im.getchannel('A').point(lambda v:round(v*255/top)))
    s=(im.width//2,im.height//2); out=im.resize(s,Image.LANCZOS)
    out.putalpha(out.getchannel('A').point(lambda v:round(v*top/255))); return out
def picture(m,dat):
    """The map as an image, with the DAT's transparency: lossless from a PNG that matches the DAT, else from the DAT."""
    im=F.decode(dat)[0]; a=im.getchannel('A'); top=a.getextrema()[1]; lossy=True
    seen=a.point(lambda v:255 if v else 0)
    for p in(f'review/remapster-base/new/{m}.png',f'done/{m}.png'):
        if not os.path.exists(p): continue
        big=Image.open(p).convert('RGB')
        if big.size==im.size and sum(ImageStat.Stat(ImageChops.difference(big,im.convert('RGB')),seen).mean)/3<5: im=big.convert('RGBA'); lossy=False; break
    im.putalpha(a.point(lambda v:min(255,round(v*255/top)))); return im,lossy
def save(im,p): os.makedirs(os.path.dirname(p),exist_ok=True); im.save(p,compress_level=9)
def one(job):
    m,src,out,names=job; dat=open(src,'rb').read(); rel=m.replace('_','/').upper()+'.DAT'
    small=F.encode(dat,half(F.decode(dat)[0])); back,k=F.decode(small); assert k=='dxt3' and back.size==(1024,1024)
    p=f'{out}/dats-1024/{MOD}/{rel}'; os.makedirs(os.path.dirname(p),exist_ok=True); open(p,'wb').write(small)
    big,lossy=picture(m,dat)
    for size,im in((2048,big),(1024,half(big))):
        first=None
        for kind,n in names:
            p=f'{out}/{kind}-{size}/{n}.png'
            if first: os.makedirs(os.path.dirname(p),exist_ok=True); os.link(first,p)
            else: save(im,p); first=p
    return m,lossy
def gif(job):
    """A Mappy PNG as a GIF for Ashita's Minimap plugin: 255 colors, and one more for what is outside the paper."""
    src,dst=job; im=Image.open(src).convert('RGBA'); rgb=im.convert('RGB')
    p=rgb.quantize(palette=rgb.quantize(255))
    p.paste(255,mask=im.getchannel('A').point(lambda v:255 if v<128 else 0))
    p.putpalette((p.getpalette()+[0]*768)[:768]); os.makedirs(os.path.dirname(dst),exist_ok=True); p.save(dst,transparency=255,optimize=False)
def gifs(out,size):
    names=sorted(f for f in os.listdir(f'{out}/mappy-{size}') if f.endswith('.png'))
    with ProcessPoolExecutor(8) as ex: list(ex.map(gif,[(f'{out}/mappy-{size}/{f}',f'{out}/ashita-{size}/{f[:-4]}.gif') for f in names]))
def slug(s): return re.sub(r'[^a-z0-9]+','_',s.lower().replace("'",'')).strip('_')
def named(maps):
    """{map: [(pack, file name without .png)]}. FFXIDB only shows maps of zones, named <zone>_<map number>; for Mappy see mappy.json."""
    zone={e['map']:(int(x[1]),int(x[2])) for e in maps for x in[re.match(r'm_(\d+)_(\d+)$',e['id'])] if x}
    # Zones with one map in the game have number 0 for FFXIDB, also where the game calls it 1.
    alone={32,43,85,291}
    zone={m:(z,0 if z in alone else n) for m,(z,n) in zone.items()}
    # Two DATs with the same zone and number: the later one (ROM/283 over ROM/18) goes to FFXIDB.
    order=lambda m:[int(v) for v in re.findall(r'\d+',m)]
    use={k:m for m,k in sorted(zone.items(),key=lambda x:order(x[0]))}
    per=collections.Counter((e['name'],e['id']) for e in maps); ids=collections.Counter(e['name'] for e in maps); seen=collections.Counter()
    mappy=collections.defaultdict(list)
    for n,m in json.load(open('mappy.json')).items(): mappy[m].append(('mappy',n))
    out={}
    for e in sorted(maps,key=lambda e:order(e['map'])):
        m=e['map']; n=slug(e['name']) or 'zone_'+str(int(e['id'].split('_')[1]))
        if ids[e['name']]>1: n+=f"_{int(e['id'].split('_')[-1]) if e['id'][-1].isdigit() else 0}"
        seen[n]+=1
        if seen[n]>1: n+='_'+'abcdefgh'[seen[n]-1]
        out[m]=[('images',n)]+mappy[m]
        if m in zone and use[zone[m]]==m:
            z,i=zone[m]; out[m]+=[('ffxidb',f'{z}_{i}')]
    return out
ABOUT={
 'dats-1024':"The maps as 1024x1024 DATs for XIPivot. Install them like the 2048x2048 version: put the folder ffxi-maps-upscaled in Windower4\\addons\\XIPivot\\data\\DATs\\ and add it to the overlays.",
 'images':"The maps as {size}x{size} PNG files, named after the area and the map number. For wikis and other tools.",
 'mappy':"The maps as {size}x{size} PNG files for Mappy. Copy the PNG files into Mappy's Maps folder. Mappy takes a PNG over a GIF of the same name, so your old maps can stay.",
 'ashita':"The maps as {size}x{size} GIF files for the Minimap plugin of Ashita. Put the GIF files in Ashita's plugins\\minimap\\maps\\ folder (make it if it is missing). NOT TESTED: this pack has never been tried with Ashita, and it is not checked whether the plugin numbers floors as Mappy does.",
 'ffxidb':"The maps as {size}x{size} PNG files for the FFXIDB minimap plugin of Windower. Put the PNG files in Windower4\\plugins\\FFXIDB\\map\\maps\\.",
}
TRIED='\n\nTried in the game in one area, Jugner Forest [S].'
TESTED={'dats-1024':TRIED,'mappy':TRIED,'ffxidb':TRIED,'images':'','ashita':''}
def about(version,key,size):
    text=open('README.md',encoding='utf8').read(); credits=text.split('## Credits\n')[1].split('\n## ')[0].strip()
    credits=re.sub(r'\[([^\]]+)\]\(([^)]+)\)',r'\1 (\2)',credits)
    return f"ffxi-maps-upscaled {version}\nhttps://github.com/DutchProcrastinator/ffxi-maps-upscaled\n\n{ABOUT[key].format(size=size)}{TESTED[key]}\n\nCredits\n{credits}\n"
def pack(version,out,key,size):
    """Add the README to the folder of one pack and zip it."""
    d=f'{out}/{key}-{size}'
    open(f'{d}/README.txt' if key!='dats' else f'{d}/{MOD}/README.txt','w',newline='\r\n').write(about(version,'dats-1024' if key=='dats' else key,size))
    # GitHub takes release files up to 2 GiB: a bigger pack goes into parts that unpack on their own.
    files=sorted(os.path.relpath(os.path.join(p,f),d) for p,_,fs in os.walk(d) for f in fs if f!='README.txt')
    parts=[[]]; size_=0
    for f in files:
        n=os.path.getsize(f'{d}/{f}')
        if size_+n>1900<<20: parts.append([]); size_=0
        parts[-1].append(f); size_+=n
    readme=['README.txt'] if key!='dats' else [f'{MOD}/README.txt']
    for i,part in enumerate(parts):
        zp=os.path.abspath(f'{out}/{MOD}-{version}-{key}-{size}'+(f'-part{i+1}' if len(parts)>1 else '')+'.zip')
        # PNGs are compressed already, so they are only stored.
        subprocess.run(['7z','a','-tzip','-mx=5' if key=='dats' else '-mx=0','-mmt=on','-bso0','-bsp0',zp,*readme,*part],cwd=d,check=True)
        print(os.path.basename(zp),f'{os.path.getsize(zp)/2**20:.0f} MiB',len(part),'maps')
def main():
    version,datzip,out=sys.argv[1:4]
    maps=json.load(open('maps.json')); names=named(maps)
    assert not os.path.exists(out) or not os.listdir(out),f'{out} is not empty'
    with zipfile.ZipFile(datzip) as z: z.extractall(f'{out}/dats-2048')
    jobs=[]
    for e in maps:
        src=f"{out}/dats-2048/{MOD}/{e['map'].replace('_','/').upper()}.DAT"; assert os.path.exists(src),src
        jobs.append((e['map'],src,out,names[e['map']]))
    with ProcessPoolExecutor(8) as ex: made=list(ex.map(one,jobs))
    lossy=sorted(m for m,l in made if l); print(len(made),'maps,',len(lossy),'images taken from the DAT:',*lossy)
    for s in(2048,1024): gifs(out,s)
    for key,size in[('dats',1024)]+[(k,s) for k in('images','mappy','ffxidb','ashita') for s in(2048,1024)]: pack(version,out,key,size)
    shutil.copy(datzip,f'{out}/{MOD}-{version}.zip')
if __name__=='__main__': main()
