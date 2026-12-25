import sys,time,os
D="/tmp/r_new/export_v2/rerender/shoe"; sys.path.insert(0,D); sys.argv=["grapefilm.py","x"]
g={"__name__":"g"}; exec(compile(open(D+"/grapefilm.py").read().split('if __name__ == "__main__":')[0],"g","exec"),g)
import bpy,cv2,numpy as np
from mathutils import Vector
W,H,GW,GH=405,720,203,360
s=g["setup"](W,H,2,exposure=.2); g["Goat"].me=None; g["S7"](); r=s.render; r.image_settings.file_format="PNG"; a,b=g["SHOT"]["S7"]; f0=a+20
im={}; rt=[]
for f in range(f0,f0+9):
    s.frame_set(f); r.filepath=f"./{f}.png"; t=time.time(); bpy.ops.render.render(write_still=True); rt.append(time.time()-t); im[f]=cv2.imread(r.filepath)
print("R render per frame %.2f"%np.mean(rt[1:]),flush=True)
import ctypes as C
lib=C.CDLL("./z.so"); nms={}; G={}
def geom(f):
    if f in G: return G[f]
    s.frame_set(f); dg=bpy.context.evaluated_depsgraph_get(); c=s.camera; M=np.array(c.matrix_world)
    V=[Vector(v) for v in c.data.view_frame(scene=s)]; V=[v/-v.z for v in V]; L,R=min(v.x for v in V),max(v.x for v in V); B,T=min(v.y for v in V),max(v.y for v in V)
    inv=np.linalg.inv(M); TR=[]; ID=[]; mats={}
    for inst in dg.object_instances:
        o=inst.object
        if o.type not in ("MESH","CURVE","FONT") or o.original.hide_render: continue
        try: me=o.to_mesh()
        except Exception: continue
        if me is None: continue
        me.calc_loop_triangles(); n=len(me.loop_triangles)
        if n:
            co=np.empty(len(me.vertices)*3,np.float32); me.vertices.foreach_get("co",co); tv=np.empty(n*3,np.int32); me.loop_triangles.foreach_get("vertices",tv)
            mw=np.array(inst.matrix_world); P=co.reshape(-1,3)@mw[:3,:3].T+mw[:3,3]; P=P@inv[:3,:3].T+inv[:3,3]
            nm=o.name; k=nms.setdefault(nm,len(nms)); mats[k]=mw
            TR.append(P[tv].astype(np.float32)); ID.append(np.full(n,k,np.int32))
        o.to_mesh_clear()
    TR=np.ascontiguousarray(np.concatenate(TR).reshape(-1,9),np.float32); ID=np.ascontiguousarray(np.concatenate(ID))
    iz=np.empty((H,W),np.float32); idm=np.empty((H,W),np.int32); cf=C.c_float
    lib.raster(TR.ctypes.data_as(C.c_void_p),ID.ctypes.data_as(C.c_void_p),len(ID),cf(L),cf(R),cf(B),cf(T),W,H,iz.ctypes.data_as(C.c_void_p),idm.ctypes.data_as(C.c_void_p))
    z=np.where(iz>0,1/np.maximum(iz,1e-9),1000).astype(np.float32)
    G[f]=(z,idm,mats,M,(L,R,B,T)); return G[f]
ii,jj=np.meshgrid(np.arange(W),np.arange(H))
def warp(t,k):
    z,idm,mt,Mt,(L,R,B,T)=geom(t); zk,_,mk,Mk,(l,r_,b_,tp)=geom(k)
    X=np.stack([(L+(R-L)*(ii+.5)/W)*z,(T-(T-B)*(jj+.5)/H)*z,-z],-1).astype(np.float32)
    P=X@Mt[:3,:3].T.astype(np.float32)+Mt[:3,3].astype(np.float32); gone=np.zeros((H,W),bool)
    for n in np.unique(idm):
        if n<0: continue
        m=idm==n
        if n not in mk: gone|=m; continue
        if np.abs(mt[n]-mk[n]).max()>1e-5:
            A=(mk[n]@np.linalg.inv(mt[n])).astype(np.float32); P[m]=P[m]@A[:3,:3].T+A[:3,3]
    I=np.linalg.inv(Mk).astype(np.float32); Y=P@I[:3,:3].T+I[:3,3]; d=np.maximum(-Y[...,2],1e-3)
    mx=((Y[...,0]/d-l)/(r_-l)*W-.5).astype(np.float32); my=((tp-Y[...,1]/d)/(tp-b_)*H-.5).astype(np.float32)
    got=cv2.remap(zk,mx,my,cv2.INTER_NEAREST,borderValue=-1e3)
    sky=idm<0
    ok=((np.abs(got-d)<.03*d+.03)|sky)&(Y[...,2]<0)&(mx>-1)&(mx<W)&(my>-1)&(my<H)&~gone
    return cv2.remap(im[k],mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32),ok
hm=bpy.data.materials.new("hold"); hm.use_nodes=True; nt=hm.node_tree; nt.nodes.clear(); h_=nt.nodes.new("ShaderNodeHoldout"); o_=nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(h_.outputs[0],o_.inputs[0])
def patch(f,need,cell=8):
    s.frame_set(f); c=s.camera; dof=c.data.dof
    if dof.use_dof:
        d=-(c.matrix_world.inverted()@dof.focus_object.matrix_world.translation).z if dof.focus_object else dof.focus_distance
    else: d=max(.5,c.data.clip_start*3)
    V=[Vector(v) for v in c.data.view_frame(scene=s)]; V=[v*(d/-v.z) for v in V]; L,R=min(v.x for v in V),max(v.x for v in V); B,T=min(v.y for v in V),max(v.y for v in V)
    nx,ny=(W+cell-1)//cell,H//cell; verts=[]; faces=[]; px=lambda i:L+(R-L)*min(i*cell,W)/W; py=lambda j:T-(T-B)*j*cell/H
    for j in range(ny):
        for i in range(nx):
            if not need[j*cell:(j+1)*cell,i*cell:(i+1)*cell].any():
                k=len(verts); verts+=[(px(i),py(j),-d),(px(i+1),py(j),-d),(px(i+1),py(j+1),-d),(px(i),py(j+1),-d)]; faces.append((k,k+1,k+2,k+3))
    me=bpy.data.meshes.new("hm"); me.from_pydata(verts,[],faces); me.materials.append(hm); ob=bpy.data.objects.new("hm",me); s.collection.objects.link(ob); ob.parent=c
    for a_ in("visible_diffuse","visible_glossy","visible_transmission","visible_volume_scatter","visible_shadow"): setattr(ob,a_,False)
    r.filepath="./p.png"; bpy.ops.render.render(write_still=True); bpy.data.objects.remove(ob); return cv2.imread("./p.png")
def wrong(x,y): return 100*(cv2.absdiff(cv2.GaussianBlur(x,(0,0),1.2),cv2.GaussianBlur(y,(0,0),1.2)).max(2)>25).mean()
show=[]
for gap in (2,4):
    G.clear(); made=[]; tg=tp_=0; area=[]
    for k0 in range(f0,f0+8,gap):
        k1=k0+gap
        for t in range(k0+1,k1):
            T0=time.time(); A,a_=warp(t,k0); B_,b_=warp(t,k1)
            wa=a_*(1-(t-k0)/gap); wb=b_*((t-k0)/gap); w=(wa+wb)[...,None]
            out=((A*wa[...,None]+B_*wb[...,None])/np.maximum(w,1e-3)).clip(0,255).astype(np.uint8)
            need=(~(a_|b_))|(a_&b_&(cv2.absdiff(cv2.GaussianBlur(A,(0,0),2),cv2.GaussianBlur(B_,(0,0),2)).max(2)>22))
            need=cv2.morphologyEx(need.astype(np.uint8),cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); need=cv2.dilate(need,np.ones((9,9),np.uint8)); tg+=time.time()-T0
            T0=time.time(); part=patch(t,need); m=cv2.GaussianBlur(need.astype(np.float32),(0,0),2)[...,None]; out=(part*m+out*(1-m)).astype(np.uint8); tp_+=time.time()-T0
            area.append(100*need.mean()); made.append((t,out))
    W_=[wrong(o,im[t]) for t,o in made]; keys=8//gap
    fast=np.mean(rt[1:])*keys+tg+tp_; full=np.mean(rt[1:])*8
    print("R gap %d: redraw %.1f%% of pixels, wrong %.2f%% (worst %.2f), math %.2fs/frame patch %.2fs/frame, speedup %.2fx"%(gap,np.mean(area),np.mean(W_),max(W_),tg/len(made),tp_/len(made),full/fast),flush=True)
    t,o=made[len(made)//2]; show.append(np.hstack([im[t],o]))
cv2.imwrite("cmp.png",np.hstack(show))
