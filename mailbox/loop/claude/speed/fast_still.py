# FAST still-background shot (grape film paths): python fast_still.py SHOT -> frames in SHOT/, camera drift in SHOT.json. Then smooth.py SHOT SHOT_s, then cv2.warpAffine each frame to 540x960 with SHOT.json[frame].
import sys,time,json
D="/tmp/t5_new/export_v2/rerender/shoe"; sys.path.insert(0,D); n=sys.argv[1]; sys.argv=["grapefilm.py","x"]
g={"__name__":"g"}; exec(compile(open(D+"/grapefilm.py").read().split('if __name__ == "__main__":')[0],"g","exec"),g)
import bpy,cv2,numpy as np,os
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view as w2c
W,H=405,720; T0=time.time()
s=g["setup"](W,H,2,exposure=.2); g["Goat"].me=None; g[n](); r=s.render; r.image_settings.file_format="PNG"; a,b=g["SHOT"][n]; mid=(a+b)//2; c=s.camera
O={}
for f in range(a,b+1): s.frame_set(f); O[f]=(c.matrix_world.copy(),c.data.lens)
s.frame_set(mid); M,L=O[mid]; c.animation_data_clear(); c.data.animation_data_clear(); c.constraints.clear(); c.matrix_world=M; c.data.lens=L*0.93
os.makedirs(n,exist_ok=True)
def rnd(f,p):
    s.frame_set(f); r.filepath=os.path.abspath(p); bpy.ops.render.render(write_still=True); return cv2.imread(r.filepath)
r.resolution_percentage=35; base=None
for f in list(range(a,b+1,4))+[b]:
    im=cv2.GaussianBlur(rnd(f,"probe.png"),(0,0),1.2).astype(int)
    if base is None: base=im; u=np.zeros(im.shape[:2],bool)
    else: u|=np.abs(im-base).max(2)>8
r.resolution_percentage=100
u=cv2.morphologyEx(cv2.resize(u.astype(np.uint8),(W,H),interpolation=cv2.INTER_NEAREST),cv2.MORPH_OPEN,np.ones((5,5),np.uint8))
ys,xs=np.nonzero(u); x0,x1,y0,y1=max(0,xs.min()-20),min(W,xs.max()+20),max(0,ys.min()-20),min(H,ys.max()+20)
w=np.zeros((H,W),np.float32); w[y0+(6 if y0>0 else 0):y1-(6 if y1<H else 0),x0+(6 if x0>0 else 0):x1-(6 if x1<W else 0)]=1
w=cv2.GaussianBlur(w,(0,0),2.5,borderType=cv2.BORDER_REPLICATE)[...,None]
plate=rnd(a,"plate.png")
r.use_border=True; r.use_crop_to_border=False; r.border_min_x=x0/W; r.border_max_x=x1/W; r.border_min_y=1-y1/H; r.border_max_y=1-y0/H
for f in range(a,b+1):
    part=rnd(f,"part.png"); cv2.imwrite(f"{n}/{f:05d}.png",(part*w+plate*(1-w)).astype(np.uint8))
# 2D camera drift: fit the original framing onto the locked wide one
P=[o for o in s.objects if o.type=="MESH" and not o.hide_render]
d=float(np.clip(np.median([(o.matrix_world.translation-M.translation).length for o in P]),2,6))
pts=[M@Vector((x*d*.2,y*d*.35,-d)) for x in(-1,0,1) for y in(-1,0,1)]
def proj(m,l):
    c.matrix_world=m; c.data.lens=l; bpy.context.view_layer.update()
    return np.float32([[w2c(s,c,p).x*540,(1-w2c(s,c,p).y)*960] for p in pts])
src=proj(M,L*0.93)
T={f:cv2.estimateAffinePartial2D(src,proj(*O[f]))[0].tolist() for f in range(a,b+1)}
json.dump(T,open(n+".json","w"))
print("DONE",n,"frames",b-a+1,"box %.0f%%"%(100*(x1-x0)*(y1-y0)/(W*H)),"seconds %.0f"%(time.time()-T0),flush=True)
