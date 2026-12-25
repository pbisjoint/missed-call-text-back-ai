# Finishing for S1 S2 S6 (edit list/paths): smooth.py, 2D drift, clean 60fps in-betweens. Run beside smooth.py.
import json,glob,os,subprocess,sys,cv2,numpy as np
from concurrent.futures import ThreadPoolExecutor
plan=json.load(open("/tmp/o_new/export_v2/rerender/shoe/plan_grape.json"))["shots"]
def one(n):
    subprocess.run([sys.executable,"smooth.py",n,n+"_s"],check=True,capture_output=True)
    T=json.load(open(n+".json")); a=plan[n][0]; os.makedirs(n+"_w",exist_ok=True)
    for i,p in enumerate(sorted(glob.glob(n+"_s/*.png"))):
        cv2.imwrite(f"{n}_w/{i:05d}.png",cv2.warpAffine(cv2.imread(p),np.float32(T[str(a+i)]),(540,960),flags=cv2.INTER_LANCZOS4,borderMode=cv2.BORDER_REPLICATE))
    F=[cv2.imread(p) for p in sorted(glob.glob(n+"_w/*.png"))]; H,W=F[0].shape[:2]
    dis=cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM); dis.setFinestScale(1); G=lambda x:cv2.cvtColor(x,cv2.COLOR_BGR2GRAY)
    xx,yy=np.meshgrid(np.arange(W,dtype=np.float32),np.arange(H,dtype=np.float32))
    enc=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-framerate","60","-i","-","-c:v","libx264","-crf","17","-pix_fmt","yuv420p",n+".mp4"],stdin=subprocess.PIPE)
    for i,p in enumerate(F):
        enc.stdin.write(p.tobytes())
        if i+1==len(F): enc.stdin.write(p.tobytes()); break
        q=F[i+1]
        wp=lambda im,fl:cv2.remap(im,xx+.5*fl[...,0],yy+.5*fl[...,1],cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE)
        A=wp(p,dis.calc(G(q),G(p),None)); B=wp(q,dis.calc(G(p),G(q),None))
        bad=(cv2.absdiff(cv2.GaussianBlur(A,(0,0),2),cv2.GaussianBlur(B,(0,0),2)).max(2)>18).astype(np.uint8)
        bad=cv2.dilate(cv2.morphologyEx(bad,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)),np.ones((41,41),np.uint8))
        k=cv2.GaussianBlur(bad.astype(np.float32),(0,0),6)[...,None]
        enc.stdin.write((((A.astype(np.uint16)+B)//2)*(1-k)+p*k).astype(np.uint8).tobytes())
    enc.stdin.close(); enc.wait()
with ThreadPoolExecutor(2) as ex: list(ex.map(one,["S1","S2","S6"]))
open("list.txt","w").write("".join(f"file '{n}.mp4'\n" for n in ["S1","S2","S6"]))
subprocess.run("ffmpeg -y -v error -f concat -i list.txt -c copy new.mp4",shell=True,check=True)
