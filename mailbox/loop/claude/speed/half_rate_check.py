import cv2,numpy as np,time,sys
dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_FAST)
gx=gy=None
def mid(a,b):
    global gx,gy
    h,w=a.shape[:2]
    if gx is None: gx,gy=np.meshgrid(np.arange(w,dtype=np.float32),np.arange(h,dtype=np.float32))
    s=(w//2,h//2); A=cv2.cvtColor(cv2.resize(a,s,interpolation=cv2.INTER_AREA),6); B=cv2.cvtColor(cv2.resize(b,s,interpolation=cv2.INTER_AREA),6)
    out=[]
    for img,f in ((a,dis.calc(A,B,None)),(b,dis.calc(B,A,None))):
        f=cv2.resize(f,(w,h))           # half-size flow: full-size pixels = *2, half way = *0.5
        out.append(cv2.remap(img,gx-f[...,0],gy-f[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE))
    return cv2.addWeighted(out[0],.5,out[1],.5,0)
for name in sys.argv[1:]:
    c=cv2.VideoCapture(f'/home/claude/mcrig/T/rig/raw/{name}.mkv'); prev=None; P=[];D=[];T=0;worst=(99,0)
    ok,a=c.read(); i=0
    while True:
        ok1,m=c.read(); ok2,b=c.read()
        if not(ok1 and ok2): break
        t=time.time(); cut=cv2.mean(cv2.absdiff(cv2.resize(a,(160,90)),cv2.resize(b,(160,90))))[:3]; g=a if sum(cut)/3>18 else mid(a,b); T+=time.time()-t; K=globals().setdefault('K',[]); K.append((cv2.PSNR(g,m),len(P),m,g)) if len(P)%9==0 else None
        p=cv2.PSNR(g,m); P.append(p); D.append(cv2.PSNR(a,m)); i+=1
        if p<worst[0]: worst=(p,i*2-1); cv2.imwrite(f'/home/claude/interp/{name}_worst.jpg',np.hstack([cv2.resize(m,(960,540)),cv2.resize(g,(960,540))]))
        a=b
    K.sort(key=lambda x:x[0]); q=K[len(K)//4]; cv2.imwrite(f'/home/claude/interp/{name}_q.jpg',np.hstack([q[2][270:810,480:1440],q[3][270:810,480:1440]])); K.clear()
    print(f'10th percentile {np.percentile(P,10):.1f}; under 25 dB: {sum(x<25 for x in P)}'); print(f'{name}: rebuilt {np.mean(P):.1f} dB (worst {min(P):.1f} at frame {worst[1]}) | just repeating a frame {np.mean(D):.1f} dB | {T/len(P)*1000:.0f} ms per rebuilt frame, {len(P)} checked',flush=True)
