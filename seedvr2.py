"""seedvr2.py IN OUT [COLOR [map...]]   4x upscale of every PNG in IN (or only the maps named) with SeedVR2 7B, through a running ComfyUI. Skips finished maps."""
import json,os,sys,time,urllib.parse,urllib.request as R,uuid
inp,out=sys.argv[1:3]; color=sys.argv[3] if len(sys.argv)>3 else 'wavelet'; url='http://127.0.0.1:8199'  # COLOR: wavelet (keeps label colors), lab (turns blue purple), adain or none
def post(p,data,ct): return json.load(R.urlopen(R.Request(url+p,data,{'Content-Type':ct})))
def upload(f):
    b=uuid.uuid4().hex
    d=(f'--{b}\r\nContent-Disposition: form-data; name="overwrite"\r\n\r\ntrue\r\n--{b}\r\nContent-Disposition: form-data; name="image"; filename="{os.path.basename(f)}"\r\nContent-Type: image/png\r\n\r\n').encode()+open(f,'rb').read()+f'\r\n--{b}--\r\n'.encode()
    return post('/upload/image',d,f'multipart/form-data; boundary={b}')['name']
def graph(name,color):
    n=lambda t,**i:{'class_type':t,'inputs':i}
    return {'1':n('LoadImage',image=name),'2':n('UNETLoader',unet_name='seedvr2_7b_int8_convrot.safetensors',weight_dtype='default'),
     '3':n('VAELoader',vae_name='seedvr2_ema_vae_fp16.safetensors'),
     '4':n('ResizeImageMaskNode',**{'input':['1',0],'resize_type':'scale by multiplier','resize_type.multiplier':4.0,'scale_method':'lanczos'}),
     '5':n('SeedVR2Preprocess',resized_images=['4',0]),'6':n('VAEEncode',pixels=['5',0],vae=['3',0]),
     '7':n('SeedVR2Conditioning',model=['2',0],vae_conditioning=['6',0]),
     '8':n('KSampler',model=['2',0],positive=['7',0],negative=['7',1],latent_image=['6',0],seed=42,steps=1,cfg=1.0,sampler_name='euler',scheduler='simple',denoise=1.0),
     '9':n('VAEDecode',samples=['8',0],vae=['3',0]),
     '10':n('SeedVR2PostProcessing',images=['9',0],original_resized_images=['4',0],color_correction_method=color),
     '11':n('SaveImage',images=['10',0],filename_prefix='map')}
os.makedirs(out,exist_ok=True)
for f in sorted(os.listdir(inp)):
    dst=os.path.join(out,f)
    if not f.endswith('.png') or (sys.argv[4:] and f[:-4] not in sys.argv[4:]) or os.path.exists(dst): continue
    t=time.time(); i=post('/prompt',json.dumps({'prompt':graph(upload(os.path.join(inp,f)),color)}).encode(),'application/json')['prompt_id']
    while not (h:=json.load(R.urlopen(f'{url}/history/{i}')).get(i)): time.sleep(.5)
    if h['status']['status_str']!='success': sys.exit(f'{f}: {json.dumps(h["status"])[-1500:]}')
    im=h['outputs']['11']['images'][0]; data=R.urlopen(f'{url}/view?'+urllib.parse.urlencode({k:im[k] for k in('filename','subfolder','type')})).read()
    open(dst+'.part','wb').write(data); os.rename(dst+'.part',dst); print(f,f'{time.time()-t:.0f}s',flush=True)
