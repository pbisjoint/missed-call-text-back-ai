# swap out a handful of bad frames, keep length and timing; re-render only the GOPs that change
import subprocess,sys,cv2,numpy as np,glob,os
import eng
from epi import *
def hold(*runs): return [(a,b,(lambda a: lambda i:a-1)(a)) for a,b in runs]
FIX={'06b':hold(*[(246, 250), (433, 437), (522, 530), (550, 553), (619, 625), (650, 655), (851, 854), (868, 871), (875, 884), (906, 917), (2440, 2452), (2960, 2963)]),'11d':hold(*[(549, 552)])}
C_={}
def grab(c,i):
    if (c,i) not in C_:
        d=eng.Dec(c,i); C_[(c,i)]=d.get(i).copy(); d.close()
    return C_[(c,i)]
class Fixed:
    def __init__(s,d,c): s.d=d; s.c=c
    def get(s,i):
        f=s.d.get(i)
        for a,b,m in FIX.get(s.c,[]):
            if a<=i<b: return grab(s.c,m(i))
        return f
    def close(s): s.d.close()
frame0=eng.frame
def frame(s,k,dec,cp): return frame0(s,k,Fixed(dec,s['c']),cp)
eng.frame=frame
# output frames that change
bad=[]
for s in SEG:
    if s['c'] not in FIX: continue
    a0=round(s['t0']*FPS); n=round((s['t0']+s['dur'])*FPS)-a0
    for k in range(n):
        i=min(s['b']-1,s['a']+int(k/FPS*FPS*s['sp']+1e-6))
        if any(a<=i<b for a,b,m in FIX[s['c']]): bad.append(a0+k)
p=subprocess.run(['ffprobe','-v','error','-select_streams','v','-show_entries','packet=pts_time,flags','-of','csv=p=0','video.mp4'],capture_output=True,text=True).stdout
keys=sorted(round(float(l.split(',')[0])*FPS) for l in p.split() if ',K' in l)
total=round(T[0]*FPS); W_=[]
for f in bad:
    a=max(k for k in keys if k<=f); b=min([k for k in keys if k>f]+[total])
    if W_ and a<=W_[-1][1]: W_[-1][1]=max(W_[-1][1],b)
    else: W_.append([a,b])
print(len(bad),'frames change; windows',W_)
cuts=sorted({x for w in W_ for x in w if 0<x<total})
os.makedirs('parts',exist_ok=True); [os.remove(x) for x in glob.glob('parts/*')]
subprocess.run(['ffmpeg','-v','error','-y','-i','video.mp4','-c','copy','-f','segment','-segment_frames',','.join(map(str,cuts)),'-reset_timestamps','1','parts/o%03d.mp4'],check=True)
edges=[0]+cuts+[total]; out=[]
for j,(a,b) in enumerate(zip(edges,edges[1:])):
    if [a,b] in W_:
        n=eng.render(f'parts/n{j:03d}.mp4',a/FPS,b/FPS); assert n==b-a,(n,b-a); out.append(f'n{j:03d}.mp4')
    else: out.append(f'o{j:03d}.mp4')
open('parts/list.txt','w').write(''.join(f"file '{x}'\n" for x in out))
subprocess.run(['ffmpeg','-v','error','-y','-f','concat','-i','parts/list.txt','-c','copy','video2.mp4'],check=True)
print('PATCHED')
