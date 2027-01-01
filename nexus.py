"""Put the optional packs of a GitHub release and its changelog on Nexus Mods.

Run by .github/workflows/nexus.yml, which uploads the main ZIP itself.
Needs GH_TOKEN, GITHUB_REPOSITORY and NEXUSMODS_API_KEY in the environment.
"""
import argparse, json, os, re, subprocess, sys, tempfile, time, urllib.error, urllib.request

MOD='ffxi-maps-upscaled'
API=os.environ.get('NEXUSMODS_API_BASE','https://api.nexusmods.com/v3')
# kind of pack: (name on Nexus, what it is for)
PACKS={'dats':('XIPivot','Smaller alternative to the main file, for XIPivot. Download this OR the main file, not both.'),
       'mappy':('Mappy','Only for the Mappy program.'),
       'ffxidb':('FFXIDB','Only for the FFXIDB minimap plugin of Windower.'),
       'ashita':('Ashita Minimap','Only for the Minimap plugin of Ashita. NOT TESTED.'),
       'images':('images','Plain images for wikis and other tools. Not needed to play.')}

def call(method,url,body=None,headers={},tries=1):
    for attempt in range(1,tries+1):
        try:
            with urllib.request.urlopen(urllib.request.Request(url,body,dict(headers),method=method),timeout=600) as r:
                return r.read(),r.headers
        except (urllib.error.URLError,TimeoutError,ConnectionError) as e:
            detail=e.read().decode(errors='replace') if isinstance(e,urllib.error.HTTPError) else ''
            # never print the URL of an upload part: it is signed
            if attempt==tries: sys.exit(f'{method} {url.split("?")[0]} failed: {e} {detail}')
            time.sleep(10*attempt)

def api(method,path,data=None):
    headers={'apikey':os.environ['NEXUSMODS_API_KEY'],'Content-Type':'application/json','User-Agent':MOD}
    body=None if data is None else json.dumps(data).encode()
    # only reading is safe to repeat
    text=call(method,API+path,body,headers,3 if method=='GET' else 1)[0]
    return json.loads(text).get('data') if text else None

def upload(path):
    """Upload one file in parts and return the upload's id."""
    u=api('POST','/uploads/multipart',{'filename':os.path.basename(path),'size_bytes':str(os.path.getsize(path))})
    etags=[]
    with open(path,'rb') as f:
        for url in u['part_presigned_urls']:
            part=f.read(int(u['part_size_bytes']))
            etags.append(call('PUT',url,part,{'Content-Type':'application/octet-stream'},3)[1]['ETag'].strip('"'))
    xml=''.join(f'<Part><PartNumber>{i}</PartNumber><ETag>{e}</ETag></Part>' for i,e in enumerate(etags,1))
    call('POST',u['complete_presigned_url'],f'<CompleteMultipartUpload>{xml}</CompleteMultipartUpload>'.encode(),
         {'Content-Type':'application/xml'})
    api('POST',f'/uploads/{u["id"]}/finalise')
    for _ in range(120):
        if api('GET',f'/uploads/{u["id"]}')['state']=='available': return u['id']
        time.sleep(10)
    sys.exit(f'Nexus did not finish processing {os.path.basename(path)}')

def describe(asset,tag):
    """Nexus file name and description for one release ZIP."""
    m=re.fullmatch(rf'{MOD}-{re.escape(tag)}-([a-z]+)-(\d+)(?:-part(\d+))?\.zip',asset)
    if not m or m[1] not in PACKS: sys.exit(f'Unknown release file: {asset}')
    kind,size,part=m.groups(); label,use=PACKS[kind]
    name=f'{MOD} {label} {size}'+(f' part {part}' if part else '')
    text=f'OPTIONAL, most people only need the main file. {use} {size}x{size}.'
    if part: text+=' Split in parts: get all of them and unpack into the same folder.'
    return name,text

def changelog(body):
    """The bullets under "New in" of the release notes, as plain text."""
    m=re.search(r'^## New in.*?\n(.*?)(?=^## |\Z)',body,re.M|re.S)
    lines=[l[2:].strip() for l in (m[1] if m else '').splitlines() if l.startswith('- ')]
    return '\n'.join(re.sub(r'\[([^\]]*)\]\([^)]*\)|\*\*|`',lambda x:x[1] or '',l) for l in lines)

def gh(*args):
    return subprocess.run(['gh',*args,'--repo',os.environ['GITHUB_REPOSITORY']],
                          check=True,capture_output=True,text=True).stdout

def mod_id(file_id):
    versions=api('GET',f'/mod-files/{file_id}/versions')['versions']
    found=api('POST','/mod-file-versions/batch',{'version_ids':[versions[-1]['id']]})['versions']
    return found[0]['mod_id']

def main():
    p=argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument('tag'); p.add_argument('--main-file',required=True,help='Nexus file ID of the main ZIP')
    p.add_argument('--packs',action='store_true'); p.add_argument('--changelog',action='store_true')
    a=p.parse_args()
    version=a.tag.removeprefix('v')
    release=json.loads(gh('release','view',a.tag,'--json','assets,body'))
    mod=mod_id(a.main_file)
    if a.changelog:
        text=changelog(release['body'])
        if text:
            api('POST',f'/mods/{mod}/changelogs',{'version':version,'changelog':text})
            print('Added the changelog',flush=True)
        else: print('No "New in" list in the release notes: no changelog added')
    if not a.packs: return
    packs=sorted(x['name'] for x in release['assets']
                 if x['name'].endswith('.zip') and x['name']!=f'{MOD}-{a.tag}.zip')
    wanted={asset:describe(asset,a.tag) for asset in packs}  # fail before uploading anything
    files={f['name']:f['id'] for f in api('GET',f'/mods/{mod}/files')['mod_files']}
    for asset,(name,text) in wanted.items():
        file=files.get(name)
        if file and any(v['version']==version for v in api('GET',f'/mod-files/{file}/versions')['versions']):
            print(f'{name}: {version} is already there',flush=True); continue
        with tempfile.TemporaryDirectory() as d:
            gh('release','download',a.tag,'--pattern',asset,'--dir',d)
            fields={'upload_id':upload(os.path.join(d,asset)),'name':name,'version':version,'description':text,
                    'file_category':'optional','primary_mod_manager_download':False,
                    'allow_mod_manager_download':True,'show_requirements_pop_up':False,'update_mod_version':False}
        if file: api('POST',f'/mod-files/{file}/versions',{**fields,'archive_existing_file':True})
        else: api('POST','/mod-files',{**fields,'mod_id':mod})
        print(f'{name}: uploaded {version}',flush=True)
    stale=[n for n in files if n.startswith(MOD+' ') and n not in {n for n,_ in wanted.values()}]
    if stale: print('::warning::Not in this release, archive by hand on Nexus:',', '.join(stale))

if __name__=='__main__': main()
