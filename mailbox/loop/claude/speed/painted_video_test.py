exec(open("/home/claude/sb_work/flat2.py").read().split("r.resolution_x,r.resolution_y=540,960; F=")[0])
import subprocess,glob,shutil
def interp(K,F):
    H,W=F[K[0]].shape[:2]; dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); dis.setFinestScale(1); G=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
    xx,yy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
    wp=lambda im,fl:cv2.remap(im,xx+.5*fl[...,0],yy+.5*fl[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
    for i,k in enumerate(K):
        p=F[k]; yield p
        if i+1<len(K):
            q=F[K[i+1]]; A=wp(p,dis.calc(G(q),G(p),None)); B=wp(q,dis.calc(G(p),G(q),None))
            bad=(cv2.absdiff(cv2.GaussianBlur(A,(0,0),2),cv2.GaussianBlur(B,(0,0),2)).max(2)>22).astype(np.uint8)
            bad=cv2.dilate(cv2.morphologyEx(bad,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),np.ones((31,31),np.uint8))
            m=cv2.GaussianBlur(bad.astype(np.float32),(0,0),5)[...,None]
            yield (((A.astype(np.uint16)+B)//2)*(1-m)+p*m).astype(np.uint8)
        else: yield p
tune(.65,.4); r.resolution_x,r.resolution_y=540,960
for n,a in (("A",175),("B",470)):
    c.samples=2; c.use_denoising=False; T=time.time(); F={}
    for f in range(a,a+60,2): rnd(f,f"v{n}/{f}"); F[f]=cv2.imread(f"o/v{n}/{f}.png")
    os.makedirs(f"o/new{n}",exist_ok=True)
    for i,im in enumerate(interp(sorted(F),F)): cv2.imwrite(f"o/new{n}/{i:03d}.png",im)
    print("R new",n,round(time.time()-T),flush=True)
