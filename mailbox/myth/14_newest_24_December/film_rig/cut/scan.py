# look for camera-inside-something and magenta squares in every frame the episode uses
import subprocess,numpy as np,cv2
from epi import *
use={}
for s in SEG: use.setdefault(s['c'],[]).append((s['a'],s['b']))
W,H=240,135
for c,rr in sorted(use.items()):
    lo=min(a for a,b in rr); hi=max(b for a,b in rr)
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f'../raw/{c}.mkv','-vf',f'scale={W}:{H}:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE)
    n=0; D=[]; M=[]
    while n<hi:
        b=p.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        if any(a<=n<e for a,e in rr):
            f=np.frombuffer(b,np.uint8).reshape(H,W,3).astype(np.int16)
            B,G,R=f[:,:,0],f[:,:,1],f[:,:,2]
            top=f[:60,40:200]; 
            mg=((top[:,:,2]-top[:,:,1]>55)&(top[:,:,0]-top[:,:,1]>25)&(top[:,:,2]>95)&(top[:,:,0]>65)).astype(np.uint8)
            mg=cv2.erode(mg,np.ones((5,5),np.uint8)); 
            if mg.sum()>30: M.append(n)
            g=cv2.cvtColor(f.astype(np.uint8),cv2.COLOR_BGR2GRAY).astype(np.float32)
            m=cv2.blur(g,(5,5)); v=cv2.blur(g*g,(5,5))-m*m
            flat=((v<1.5)&(g<45)&(g>8)).mean()
            if flat>.22: D.append(n)
        n+=1
    p.kill()
    def runs(L):
        o=[]
        for x in L:
            if o and x-o[-1][1]<=3: o[-1][1]=x
            else: o.append([x,x])
        return o
    if D or M: print(c,'dark',runs(D),'magenta',runs(M),flush=True)
