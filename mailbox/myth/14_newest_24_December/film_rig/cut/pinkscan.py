import subprocess,numpy as np,cv2
from epi import *
W,H=480,270
use={}
for s in SEG: use.setdefault(s['c'],[]).append((s['a'],s['b']))
for c,rr in sorted(use.items()):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f'../raw/{c}.mkv','-vf',f'scale={W}:{H}:flags=neighbor','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    n=0; hit=[]; hi=max(b for a,b in rr)
    while n<hi:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        if any(a<=n<e for a,e in rr):
            f=np.frombuffer(b,np.uint8).reshape(H,W,3)
            # flat saturated pink or magenta block (a particle right in front of the camera)
            hsv=cv2.cvtColor(f,cv2.COLOR_BGR2HSV)
            m=((hsv[...,0]>=148)&(hsv[...,0]<=176)&(hsv[...,1]>110)&(hsv[...,2]>110)).astype(np.uint8)
            flat=(cv2.absdiff(f,cv2.blur(f,(5,5))).max(2)<4).astype(np.uint8)
            k=cv2.erode(m&flat,np.ones((5,5),np.uint8)).sum()
            if k>250: hit.append(n)
        n+=1
    p.kill()
    runs=[]
    for x in hit:
        if runs and x-runs[-1][1]<=2: runs[-1][1]=x
        else: runs.append([x,x])
    if runs: print(c,runs,flush=True)
