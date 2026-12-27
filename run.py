"""run.py plan                 what is done and what is left
run.py [--limit N] [map...]     upscale the maps of maps.json in order, as far as possible, into done/*.png. Needs src/ (maps.py extract)
                                and ComfyUI (comfy.sh). Finished steps are skipped, so it can be stopped and started again.
A labeled map needs labels/<map>.json (and placed/<map>.json for its icons); without it only its plain upscale is made.
The game's own maps, and maps equal to them, need no labels file: their plain upscale is the result, unless there is one."""
import sys,os,json,shutil,subprocess
from concurrent.futures import ThreadPoolExecutor
import numpy as np
from PIL import Image
from specks import MAPS as SPECKS
PLAIN,CLEAN='out/seedvr2-7b','out/seedvr2-7b-noicons'; here=lambda *p:all(os.path.exists(q) for q in p)
def sh(*a): subprocess.run([sys.executable,'-B',*a],check=True,stdout=subprocess.DEVNULL)
def fresh(out,*src): return here(out) and all(os.path.getmtime(out)>=os.path.getmtime(s) for s in src)
def plain(e):
    """The plain upscale is the result: the game's own maps, and pack maps that equal them (nothing was added)."""
    if e['source']=='game': return True
    f=[f"{d}/{e['map']}.png" for d in('src','game')]
    if here(f"labels/{e['map']}.json") or not here(*f): return False
    a,b=(np.asarray(Image.open(p).convert('RGB'),int) for p in f); return a.shape==b.shape and np.abs(a-b).max()<=8
def before(m):
    """Everything up to the clean map without labels and icons."""
    s,l,p,f,n,c=f'src/{m}.png',f'labels/{m}.json',f'placed/{m}.json',f'fitted/{m}.json',f'noicons/{m}.png',f'clean/{m}.png'
    if not fresh(f,l): sh('labels.py','fit',s,l,f)
    if here(p):
        if not fresh(n,p): sh('pasteicons.py','erase',s,p,n)
    elif not here(n): shutil.copy(s,n)
    if not fresh(c,f,n):
        sh('labels.py','clean',n,f,c)
        if here(f'{CLEAN}/{m}.png'): os.remove(f'{CLEAN}/{m}.png')      # made from the old clean map
def after(m):
    t,d=f'out/labeled/{m}.png',f'done/{m}.png'
    sh('labels.py','draw',f'{CLEAN}/{m}.png',f'fitted/{m}.json',t,f'noicons/{m}.png',f'{PLAIN}/{m}.png')
    if here(f'placed/{m}.json'): sh('pasteicons.py','paste',t,f'placed/{m}.json',d+'.part.png',f'src/{m}.png'); os.replace(d+'.part.png',d)
    else: shutil.copy(t,d)
if __name__=='__main__':
    for d in('fitted','noicons','clean','done',PLAIN,CLEAN,'out/labeled'): os.makedirs(d,exist_ok=True)
    a=sys.argv[1:]; L=[e for e in json.load(open('maps.json')) if e['source']!='combined-2048']
    if a==['plan']:
        for h,q in(('labeled',[e for e in L if e['source']!='game']),('game',[e for e in L if e['source']=='game'])):
            print(h,len(q),*(f"{n} {sum(here(p%e['map']) for e in q)}" for n,p in(('extracted','src/%s.png'),('plain upscale',PLAIN+'/%s.png'),('labels written','labels/%s.json'),('done','done/%s.png'))),sep=', ')
        sys.exit()
    limit=None
    if a[:1]==['--limit']: limit=int(a[1]); a=a[2:]
    q=[e for e in L if (not a or e['map'] in a) and not (here(f"done/{e['map']}.png") and (not here(f"labels/{e['map']}.json") or fresh(f"done/{e['map']}.png",f"labels/{e['map']}.json"))) and (a or here(f"labels/{e['map']}.json") or not here(f"{PLAIN}/{e['map']}.png") or plain(e))][:limit]
    if not q: sys.exit('nothing to do')
    ms=[e['map'] for e in q]; lab=[m for m in ms if here(f'labels/{m}.json')]
    up=lambda i,o,n:n and subprocess.run([sys.executable,'-B','seedvr2.py',i,o,'wavelet',*n],check=True)
    with ThreadPoolExecutor(2) as ex: list(ex.map(before,lab))
    sp=[m for m in ms if m in SPECKS and not here(f'{PLAIN}/{m}.png')]
    if sp: sh('specks.py','src','smooth',*sp); up('smooth',PLAIN,sp)      # low-color maps: smooth the colored specks first
    up('src',PLAIN,ms); up('clean',CLEAN,lab)
    with ThreadPoolExecutor(4) as ex: list(ex.map(after,lab))
    for e in q:
        m=e['map']
        if m not in lab and plain(e): shutil.copy(f'{PLAIN}/{m}.png',f'done/{m}.png')
        print(m,e['name'],'done' if here(f'done/{m}.png') else 'plain upscale only: labels/ is missing')
