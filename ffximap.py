"""Read and write the map texture in an FFXI menumap DAT."""
import io,re,struct
from PIL import Image
HDR=re.compile(rb'(?:m_.{3}_\d\d|m_ex\d_rg|conquest)\x28\0\0\0',re.S)     # the last two: world maps
def find(b):
    m=HDR.search(b); i=m.end()-4            # i: start of BITMAPINFOHEADER
    w,h=struct.unpack_from('<ii',b,i+4)
    return i,w,h
def decode(b):
    i,w,h=find(b); o=i+40
    if b[o:o+4]==b'3TXD':
        size,=struct.unpack_from('<I',b,o+4)
        dds=struct.pack('<4s7I44x',b'DDS ',124,0x81007,h,w,size,0,0)+struct.pack('<2I4s5I',32,4,b'DXT3',0,0,0,0,0)+struct.pack('<5I',0x1000,0,0,0,0)
        return Image.open(io.BytesIO(dds+b[o+12:o+12+size])).convert('RGBA'),'dxt3'
    o+=4      # a 4-byte field (always 10) comes before the palette
    im=Image.frombytes('P',(w,h),b[o+1024:o+1024+w*h])
    im.putpalette(b''.join(bytes((b[j+2],b[j+1],b[j],b[j+3])) for j in range(o,o+1024,4)),'RGBA')
    return im.convert('RGBA').transpose(Image.FLIP_TOP_BOTTOM),'pal8'
def encode(orig,im):
    """Return a copy of DAT `orig` holding RGBA image `im` as DXT3, laid out like Remapster's files."""
    i,ow,oh=find(orig); w,h=im.size
    f=io.BytesIO(); im.save(f,'DDS',pixel_format='DXT3'); px=f.getvalue()[128:]
    assert len(px)==w*h
    start=0x20; v,=struct.unpack_from('<I',orig,start+4); old=((v>>7)&0x7ffff)*16
    assert v&127==0x20 and start<i<start+old
    bih=bytearray(orig[i:i+40]); struct.pack_into('<ii',bih,4,w,h)
    # The byte before the 16-character texture name says how the pixels are stored: 0xB1 palette, 0xA1 DXT. The game trusts it.
    assert orig[i-17] in (0xa1,0xb1),'unknown storage byte'
    body=orig[start+8:i-17]+b'\xa1'+orig[i-16:i]+bytes(bih)+b'3TXD'+struct.pack('<II',len(px),w*4)+px
    size=(8+len(body)+15)//16*16; body+=bytes(size-8-len(body))
    head=orig[start:start+4]+struct.pack('<I',(v&~(0x7ffff<<7))|(size//16)<<7)
    # The record after the image also holds its size; if it stays 512x512, the game draws the map 4x too large.
    rest=orig[start+old:]; m=list(re.finditer(re.escape(struct.pack('<HH',ow,oh))+rb'\0\0[\0\1]\0\0\x7f',rest))
    assert len(m)==1,'size record not found'
    k=m[0].start(); rest=rest[:k]+struct.pack('<HH',w,h)+rest[k+4:]
    return orig[:start]+head+body+rest
