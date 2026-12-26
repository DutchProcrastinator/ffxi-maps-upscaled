"""specks.py IN OUT [map...]   smooth the colored specks of the low-color city maps and charts, before upscaling.
The specks are palette dithering: averaging the colors gives the intended tint. Brightness is only half smoothed, so lines stay sharp."""
import os,sys
import numpy as np
from PIL import Image
from scipy import ndimage as N
import labels
MAPS=[f'rom_18_{i}' for i in(68,74,79,*range(89,98),123,124)]      # San d'Oria (63, 86 to 88) and the Stellar Map (122) have no specks
def bright(a): return (a@np.array([.299,.587,.114],np.float32))[...,None]
def smooth(img):
    a=np.asarray(img.convert('RGB'),np.float32); y=bright(a)
    c=np.stack([N.gaussian_filter((a-y)[...,i],3) for i in range(3)],-1)
    return Image.fromarray(np.uint8(np.clip((y+bright(np.asarray(labels.clean(img,[]),np.float32)))/2+c,0,255)+.5))
if __name__=='__main__':
    inp,out=sys.argv[1:3]; os.makedirs(out,exist_ok=True)
    for m in sys.argv[3:] or MAPS: smooth(Image.open(f'{inp}/{m}.png')).save(f'{out}/{m}.png')
