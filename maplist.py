"""maplist.py DRIVE_C COMBINED   write maps.json and MAPS.md: every map the game uses that Remapster lacks, with the best source.
COMBINED: the 2048x2048 folder of XICombinedMaps. Sources, best first: a sharp 2048 map in COMBINED (install as it is),
a labeled 512 map (COMBINED or XIVision), the game's own map."""
import sys,os,re,json,struct,collections,numpy as np
from concurrent.futures import ProcessPoolExecutor
from PIL import Image
import ffximap as F
GAME="/Program Files (x86)/PlayOnline/SquareEnix/FINAL FANTASY XI"; DATS="/Windower4/addons/XIPivot/data/DATs/"
CITY=dict(san="San d'Oria",bas='Bastok',win='Windurst',jun='Jeuno',sky='Sky chart',conquest='World map (conquest)',ex3='World map (Aht Urhgan)',ex4='World map (Shadowreign)',ex5='World map (Adoulin)')
PREFER={'rom_258_126','rom_258_127'}     # Abyssea maps with more labels in COMBINED than in XIVision
# XIVision's palette maps are damaged. Repaired with the game's clean map; some of them show another floor's map, named here.
BASE={'rom_18_114':'rom_18_20','rom_18_121':'rom_18_37'}
def files(r): return {os.path.relpath(os.path.join(p,f),r).lower():os.path.join(p,f) for p,_,fs in os.walk(r) for f in fs if f.lower().endswith('.dat')}
name=lambda k:k[:-4].replace('/','_')
def used(game):
    """Paths of the DATs that the game's file tables point to."""
    for n in range(1,10):
        d=game+(f'/ROM{n}' if n>1 else ''); s=str(n) if n>1 else ''
        if not os.path.exists(f'{d}/VTABLE{s}.DAT'): continue
        v,f=open(f'{d}/VTABLE{s}.DAT','rb').read(),open(f'{d}/FTABLE{s}.DAT','rb').read()
        for i,x in enumerate(v):
            if x==n: q,=struct.unpack_from('<H',f,i*2); yield f'rom{s}/{q>>7}/{q&127}.dat'
def ident(p):
    """Map id such as m_088_00, or None for other textures (furniture has the same layout)."""
    if os.path.getsize(p)<200000: return
    b=open(p,'rb').read(512); m=F.HDR.search(b)
    if m and re.match(rb'(menumap |(ex\d?|dl|gf|us)_data)',b[m.start()-8:m.start()]): return m.group()[:8].decode('latin1')
def thumb(p):     # the middle, where "NO MAP" is written
    a=np.asarray(F.decode(open(p,'rb').read())[0].convert('L').crop((130,200,380,300)),np.float32); return (a-a.mean())/a.std()
def zones(d):
    t=open(d+'/Windower4/res/zones.lua',encoding='utf8').read()
    return {int(i):n.replace('\\','') for i,n in re.findall(r'\{id=(\d+),en="((?:[^"\\]|\\.)*)"',t)}
if __name__=='__main__':
    D,C=sys.argv[1:3]; G=files(D+GAME); R,V,Z=files(D+DATS+'Remapster'),files(D+DATS+'XIVision'),files(C); Zn=zones(D)
    todo=sorted((set(used(D+GAME))&set(G))-set(R),key=lambda k:[int(v) for v in re.findall(r'\d+',k)])
    with ProcessPoolExecutor(8) as ex:
        ids=dict(zip(todo,ex.map(ident,[G[k] for k in todo],chunksize=256))); todo=[k for k in todo if ids[k]]
        T=dict(zip(todo,ex.map(thumb,[G[k] for k in todo],chunksize=8)))
    empty=[T[k] for k in('rom/17/100.dat','rom/18/105.dat','rom/17/58.dat','rom/17/83.dat','rom/17/50.dat')]      # "Dummy Map" and the "NO MAP" kinds
    out=[]; skipped=[]
    for k in todo:
        if k not in V and k not in Z and max(float((T[k]*e).mean()) for e in empty)>.95: skipped.append(name(k)); continue
        i=ids[k]; n=i[2:5]; m=name(k)
        label=CITY.get('conquest') if i=='conquest' else CITY[n] if n in CITY else Zn.get(int(n),'?') if n.isdigit() else '?'
        sharp=k in Z and F.find(open(Z[k],'rb').read())[1]==2048 and i!='conquest'      # its conquest map is a red "Quality Test"
        if sharp: src='combined-2048'
        elif k in V: src='combined-512' if m in PREFER else 'xivision-repaired' if F.decode(open(V[k],'rb').read())[1]=='pal8' else 'xivision'
        else: src='game'
        e=dict(map=m,id=i,name=label,source=src)
        if m in BASE: e['base']=BASE[m]
        out.append(e)
    out.sort(key=lambda e:{'combined-2048':0,'game':2}.get(e['source'],1))
    open('maps.json','w').write('[\n'+',\n'.join(json.dumps(e,ensure_ascii=False) for e in out)+'\n]\n')
    n=collections.Counter(e['source'] for e in out); up=[e for e in out if e['source']!='combined-2048']; lab=[e for e in up if e['source']!='game']
    t=['# Maps',f'\nMade by `maplist.py`; don\'t edit by hand. {len(up)} maps to upscale, {len(out)-len(up)} sharp ones to install as they are. Maps in Remapster are left out, and so are {len(skipped)} placeholders ("NO MAP", "Dummy Map").']
    for h,s in(('1. Already sharp in XICombinedMaps: install, no upscale',[e for e in out if e['source']=='combined-2048']),('2. Labeled maps: upscale',lab),("3. The game's own maps, no labeled version: upscale",[e for e in out if e['source']=='game'])):
        t+=[f'\n## {h} ({len(s)})\n','| Map | Id | Area | Source |','|---|---|---|---|']+[f"| {e['map']} | {e['id']} | {e['name']} | {e['source']} |" for e in s]
    open('MAPS.md','w').write('\n'.join(t)+'\n'); print(dict(n),'skipped',len(skipped),skipped)
