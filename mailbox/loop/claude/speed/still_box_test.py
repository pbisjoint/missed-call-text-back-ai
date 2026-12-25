# TEST SCRIPT (grape film paths). python b.py SHOTNAME. Locks the camera, finds what changes, renders only that box, compares with a full render.
import sys,time
D="/tmp/sp_new/export_v2/rerender/shoe"; sys.path.insert(0,D); n=sys.argv[1]; sys.argv=["grapefilm.py","x"]
g={"__name__":"g"}; exec(compile(open(D+"/grapefilm.py").read().split('if __name__ == "__main__":')[0],"g","exec"),g)
import bpy,cv2,numpy as np
s=g["setup"](540,960,12,exposure=.2); g["Goat"].me=None; g[n](); r=s.render; r.image_settings.file_format="PNG"; a,b=g["SHOT"][n]; mid=(a+b)//2
s.frame_set(mid); c=s.camera; M=c.matrix_world.copy(); c.animation_data_clear(); c.constraints.clear(); c.matrix_world=M
def shot(f,name):
    s.frame_set(f); r.filepath=f"/tmp/sp_h/{name}.png"; t=time.time(); bpy.ops.render.render(write_still=True); return time.time()-t, cv2.imread(r.filepath)
# cheap probe of where things change
r.resolution_percentage=50; s.cycles.samples=4; u=None; tp=0
fs=list(range(a,b+1,6))+[b]; base=None
for f in fs:
    t,im=shot(f,"p"); tp+=t; im=cv2.GaussianBlur(im,(0,0),1.5).astype(int)
    if base is None: base=im; u=np.zeros(im.shape[:2],bool)
    else: u|=(np.abs(im-base).max(2)>8)
u=cv2.resize(u.astype(np.uint8),(540,960),interpolation=cv2.INTER_NEAREST)
ys,xs=np.nonzero(cv2.morphologyEx(u,cv2.MORPH_OPEN,np.ones((5,5),np.uint8)))
x0,x1,y0,y1=max(0,xs.min()-24),min(540,xs.max()+24),max(0,ys.min()-24),min(960,ys.max()+24)
print("BOX area %.0f%%"%(100*(x1-x0)*(y1-y0)/(540*960)),"changed pixels %.1f%%"%(100*u.mean()),"probe s %.0f"%tp,flush=True)
r.resolution_percentage=100; s.cycles.samples=12
tf0,plate=shot(a,"plate")
for f in (mid,b-2):
    r.use_border=False; tf,full=shot(f,"full")
    r.use_border=True; r.use_crop_to_border=False; r.border_min_x=x0/540; r.border_max_x=x1/540; r.border_min_y=1-y1/960; r.border_max_y=1-y0/960
    tb,part=shot(f,"part")
    w=np.zeros((960,540),np.float32); w[y0+(8 if y0>0 else 0):y1-(8 if y1<960 else 0),x0+(8 if x0>0 else 0):x1-(8 if x1<540 else 0)]=1; w=cv2.GaussianBlur(w,(0,0),3,borderType=cv2.BORDER_REPLICATE)[...,None]
    comp=(part*w+plate*(1-w)).astype(np.uint8); cv2.imwrite(f"comp{f}.png",comp); cv2.imwrite(f"full{f}.png",full)
    d=cv2.absdiff(comp,full)
    print("frame",f,"full %.1fs box %.1fs"%(tf,tb),"meandiff %.2f"%d.mean(),"pixels off>12: %.2f%%"%(100*(d.max(2)>12).mean()),flush=True)
    r.use_border=False
