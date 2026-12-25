import json,math,sys,subprocess
# frames of a take where a spot is near the middle of the view
take,x,y,z=sys.argv[1],*map(float,sys.argv[2:5])
hits=[]
for l in open(f'raw/{take}.jsonl'):
    j=json.loads(l)
    if 'p' not in j or 'r' not in j: continue
    p=j['p']; r=j['r']; dx,dy,dz=x-p[0],y+1-(p[1]+1.6),z-p[2]; h=math.hypot(dx,dz)
    a=(math.degrees(math.atan2(-dx,dz))-r[0]+180)%360-180; b=-math.degrees(math.atan2(dy,h))-r[1]
    if abs(a)<38 and abs(b)<22: hits.append((abs(a)+abs(b),j['f'],round(h)))
print(len(hits))
pick=[]
for s,f,d in sorted(hits):
    if all(abs(f-g)>60 for g,_ in pick): pick.append((f,d))
    if len(pick)==6: break
print(sorted(pick))
for i,(f,d) in enumerate(sorted(pick)):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{f/30:.3f}','-i',f'raw/{take}.mkv','-frames:v','1','-vf',f"scale=640:-1,drawtext=text='{take} {f} {d}m':x=4:y=4:fontsize=22:fontcolor=yellow:box=1:boxcolor=black",f'/tmp/s/seen{i}.png'])
for i in range(len(pick),6): subprocess.run(['ffmpeg','-v','error','-y','-f','lavfi','-i','color=black:s=640x360','-frames:v','1',f'/tmp/s/seen{i}.png'])
subprocess.run('ffmpeg -v error -y -i /tmp/s/seen%d.png -vf tile=2x3 -frames:v 1 /tmp/s/seen.jpg',shell=True)
