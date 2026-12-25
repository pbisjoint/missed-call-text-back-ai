# where does a point land on screen in a take?  python3 proj.py take x y z frame...
import json,math,sys,subprocess
take=sys.argv[1]; T=list(map(float,sys.argv[2:5]))
L={j['f']:j for j in map(json.loads,open(f'raw/{take}.jsonl')) if 'p' in j and 'r' in j}
for i,fr in enumerate(map(int,sys.argv[5:])):
    j=L[min(L,key=lambda f:abs(f-fr))]; p=j['p']; yaw,pit=map(math.radians,j['r'])
    d=[T[0]-p[0],T[1]-(p[1]+1.62),T[2]-p[2]]
    fw=[-math.sin(yaw)*math.cos(pit),-math.sin(pit),math.cos(yaw)*math.cos(pit)]; rt=[-math.cos(yaw),0,-math.sin(yaw)]
    up=[rt[1]*fw[2]-rt[2]*fw[1],rt[2]*fw[0]-rt[0]*fw[2],rt[0]*fw[1]-rt[1]*fw[0]]
    z=sum(a*b for a,b in zip(d,fw)); f=360/math.tan(math.radians(75)/2)
    X=640+f*sum(a*b for a,b in zip(d,rt))/z; Y=360-f*sum(a*b for a,b in zip(d,up))/z
    print(fr,round(X),round(Y),round(z,1))
    x0=max(0,min(1040,int(X)-120)); y0=max(0,min(540,int(Y)-90))
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{fr/30:.3f}','-i',f'raw/{take}.mkv','-frames:v','1','-vf',f'crop=240:180:{x0}:{y0},scale=480:360:flags=neighbor,drawtext=text={fr}:x=4:y=4:fontsize=20:fontcolor=yellow',f'/tmp/s/pr{i}.png'])
n=len(sys.argv[5:])
subprocess.run(f'ffmpeg -v error -y -i /tmp/s/pr%d.png -frames:v 1 -vf tile={min(n,3)}x{(n+2)//3} /tmp/s/proj.jpg',shell=True)
