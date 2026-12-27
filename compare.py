"""compare.py [folder]    before/after images for README.md -> docs/images/ (or the folder)
Left: the original of 512x512, enlarged 4x with a plain bicubic filter. Right: the finished map. Same part of the map, same scale.
PARTS: name, map, box in pixels of the original (left, top, right, bottom). WHOLE: name, map; the finished map at half size."""
import os,sys
from PIL import Image

PARTS=[
    ('eastern-altepa-desert','rom_282_122',(130,200,300,328)),
    ('windurst-waters-s','rom_285_48',(150,240,320,368)),
    ('north-gustaberg-s','rom_285_40',(255,185,425,313)),
    ('bastok','rom_18_68',(25,345,245,511)),
    ('chocobo-circuit','rom_284_96',(110,270,280,398)),
]
WHOLE=('sauromugue-champaign-s','rom_285_54')
GAP=16

def finished(m):
    p=f'review/remapster-base/new/{m}.png'   # rebuilt on Remapster's drawing
    return p if os.path.exists(p) else f'done/{m}.png'

def main():
    out=sys.argv[1] if len(sys.argv)>1 else 'docs/images'
    os.makedirs(out,exist_ok=True)
    for name,m,box in PARTS:
        src=f'in-all/{m}.png'   # labeled maps
        if not os.path.exists(src): src=f'game/{m}.png'   # the game's own maps
        old,new=Image.open(src).convert('RGB'),Image.open(finished(m)).convert('RGB')
        assert old.size==(512,512) and new.size==(2048,2048),m
        big=tuple(4*v for v in box)
        w,h=big[2]-big[0],big[3]-big[1]
        im=Image.new('RGB',(2*w+GAP,h),'white')
        im.paste(old.resize(new.size,Image.BICUBIC).crop(big),(0,0))
        im.paste(new.crop(big),(w+GAP,0))
        path=os.path.join(out,name+'.jpg')
        im.save(path,quality=88,optimize=True)
        print(path,im.size,os.path.getsize(path)//1024,'KB',src)
    name,m=WHOLE
    path=os.path.join(out,name+'.jpg')
    Image.open(finished(m)).convert('RGB').resize((1024,1024),Image.LANCZOS).save(path,quality=88,optimize=True)
    print(path,os.path.getsize(path)//1024,'KB')

if __name__=='__main__': main()
