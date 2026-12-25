# ShoeBilly 4x test (microwave short paths). Head = build the scene from short_mwdoor.py; then 468x832, 2 spp, every 2nd frame, smooth.py, safe in-betweens. Appended to a script that defines s, r, rnd(frame,name).
import sys,time,os
src=open("scripts/short_mwdoor.py").read(); src=src[:src.index('if mode == "stills":')]
sys.argv=["x","none","/tmp/e_h/o","540","960","4"]; sys.path.insert(0,"scripts")
g={"__name__":"m","__file__":os.path.abspath("scripts/short_mwdoor.py")}; exec(compile(src,"m","exec"),g)
import bpy,cv2,numpy as np
s=g["s"]; r=s.render
def rnd(f,name):
    s.frame_set(f); r.filepath=f"/tmp/e_h/{name}.png"; t=time.time(); bpy.ops.render.render(write_still=True); return time.time()-t
import subprocess,glob
c=s.cycles
def interp(src,dst):
    F={int(os.path.basename(p)[:-4]):cv2.imread(p) for p in glob.glob(src+"/*.png")}; K=sorted(F); H,W=F[K[0]].shape[:2]; os.makedirs(dst,exist_ok=True)
    dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); dis.setFinestScale(1); G=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
    xx,yy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
    wp=lambda im,fl:cv2.remap(im,xx+.5*fl[...,0],yy+.5*fl[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    for i,k in enumerate(K):
        p=F[k]; cv2.imwrite(f"{dst}/{2*i:04d}.png",p)
        if i+1<len(K):
            q=F[K[i+1]]; A=wp(p,dis.calc(G(q),G(p),None)); B=wp(q,dis.calc(G(p),G(q),None))
            bad=(cv2.absdiff(cv2.GaussianBlur(A,(0,0),2),cv2.GaussianBlur(B,(0,0),2)).max(2)>22).astype(np.uint8)
            bad=cv2.dilate(cv2.morphologyEx(bad,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),np.ones((31,31),np.uint8))
            m=cv2.GaussianBlur(bad.astype(np.float32),(0,0),5)[...,None]
            out=(((A.astype(np.uint16)+B)//2)*(1-m)+p*m).astype(np.uint8)
        else: out=p
        cv2.imwrite(f"{dst}/{2*i+1:04d}.png",out)
for n,a in (("A",175),("B",470)):
    c.samples=2; r.resolution_x,r.resolution_y=468,832; T=time.time()
    for f in range(a,a+60,2): rnd(f,f"{n}_half/{f:04d}")
    t1=time.time()-T; T=time.time()
    subprocess.run([sys.executable,"/tmp/e_h/smooth.py",f"/tmp/e_h/{n}_half",f"/tmp/e_h/{n}_sm"],check=True,capture_output=True)
    for p in glob.glob(f"/tmp/e_h/{n}_sm/*.png"):
        im=cv2.imread(p)
        if im.shape[1]!=540: cv2.imwrite(p,cv2.resize(im,(540,960),interpolation=cv2.INTER_LANCZOS4))
    interp(f"/tmp/e_h/{n}_sm",f"/tmp/e_h/{n}_new"); t2=time.time()-T
    print("H FAST",n,round(t1),round(t2),flush=True)
    c.samples=4; r.resolution_x,r.resolution_y=540,960; T=time.time()
    for f in range(a,a+60): rnd(f,f"{n}_old/{f-a:04d}")
    print("H TODAY",n,round(time.time()-T),flush=True)
