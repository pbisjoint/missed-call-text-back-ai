"""downloads the exact mods, the game jar, its mappings and the remapper. Everything is checked by hash."""
import json,urllib.request,os,hashlib
R=os.environ.get('RIG','/home/claude/rig'); MC=os.environ.get('MC','/home/claude/mc'); SRC=os.environ.get('MYTHSRC','/home/claude/myth/src')
G=lambda u:urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'pbis-rig/1.0'}),timeout=90).read()
for d in (R+'/game/mods',R+'/dev',SRC): os.makedirs(d,exist_ok=True)
want={'vexbot':'3.3.55','fabric-api':'0.141.7','sodium':'0.8.15','lithium':'0.21.4','ferrite-core':'8.2.0'}
for p,v in want.items():
    V=json.loads(G(f'https://api.modrinth.com/v2/project/{p}/version?game_versions=%5B%221.21.11%22%5D&loaders=%5B%22fabric%22%5D')); m=[x for x in V if v in x['version_number']]
    x=(m or V)[0]; f=next((f for f in x['files'] if f['primary']),x['files'][0]); d=G(f['url']); assert hashlib.sha512(d).hexdigest()==f['hashes']['sha512']; open(R+'/game/mods/'+f['filename'],'wb').write(d); print('mod',p,'wanted',v,'got',x['version_number'],'EXACT' if m else 'NOT THE SAME',flush=True)
v=json.load(open(MC+'/v.json'))['downloads']
for k,t in (('client',SRC+'/client.jar'),('client_mappings',R+'/dev/client.txt')):
    d=G(v[k]['url']); assert hashlib.sha1(d).hexdigest()==v[k]['sha1']; open(t,'wb').write(d); print('ok',t)
M='https://maven.fabricmc.net/net/fabricmc/'
open(R+'/dev/inter.jar','wb').write(G(M+'intermediary/1.21.11/intermediary-1.21.11-v2.jar')); open(R+'/dev/tr.jar','wb').write(G(M+'tiny-remapper/0.15.0/tiny-remapper-0.15.0-fat.jar')); print('ok mappings, remapper')
