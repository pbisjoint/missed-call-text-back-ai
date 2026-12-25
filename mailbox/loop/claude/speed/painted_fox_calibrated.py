import sys,time,os
D=os.getcwd(); sys.path.insert(0,D); sys.argv=["g","x"]
g={"__name__":"g","__file__":D+"/grapefilm.py"}; exec(compile(open("grapefilm.py").read().split('if __name__ == "__main__":')[0],"g","exec"),g)
import bpy,cv2,numpy as np
g["setup"](540,960,12,exposure=.2); g["Goat"].me=None; g["S7"](); s=bpy.context.scene; r=s.render; c=s.cycles
a,b=g["SHOT"]["S7"]
def rnd(f,tag):
    s.frame_set(f); r.filepath=f"{D}/o/{tag}.png"; t=time.time(); bpy.ops.render.render(write_still=True); return time.time()-t
r.image_settings.file_format="PNG"; r.resolution_x,r.resolution_y=540,960; c.samples=12
F=(a+10,a+30,a+50)
t=[rnd(f,f"old_{f}") for f in F]; print("R today",[round(x,1) for x in t],flush=True)
K=[];LIFT=[];AMT=[];GAIN=[]
GA=[];AOD=.7;AOK=.6
def flatten():
    n_=0
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        nt=m.node_tree
        for bs in [n for n in nt.nodes if n.type=="BSDF_PRINCIPLED"]:
            N=nt.nodes.new; geo=N("ShaderNodeNewGeometry")
            def dot(v):
                d=N("ShaderNodeVectorMath"); d.operation="DOT_PRODUCT"; d.inputs[1].default_value=tuple(np.array(v)/np.linalg.norm(v)); nt.links.new(geo.outputs["Normal"],d.inputs[0]); return d.outputs["Value"]
            def mth(op,x,y):
                q=N("ShaderNodeMath"); q.operation=op
                for i,v in enumerate((x,y)):
                    if isinstance(v,(int,float)): q.inputs[i].default_value=v
                    else: nt.links.new(v,q.inputs[i])
                return q.outputs[0]
            lit=mth("ADD",mth("ADD",mth("MULTIPLY",dot((0,0,1)),.18),.65),mth("MULTIPLY",mth("MAXIMUM",dot((-.4,-.7,.6)),0.0),.4))
            mul=N("ShaderNodeVectorMath"); mul.operation="SCALE"; bc=bs.inputs["Base Color"]
            if bc.links: nt.links.new(bc.links[0].from_socket,mul.inputs[0])
            else: mul.inputs[0].default_value=bc.default_value[:3]
            ao=N("ShaderNodeAmbientOcclusion"); ao.samples=1; ao.inputs["Distance"].default_value=AOD
            aof=mth("ADD",mth("MULTIPLY",ao.outputs["AO"],AOK),1-AOK); nt.links.new(mth("MULTIPLY",lit,aof),mul.inputs["Scale"]); GA.append(lit.node); em=N("ShaderNodeEmission")
            lw=N("ShaderNodeLayerWeight"); lw.inputs["Blend"].default_value=.35
            lift=mth("ADD",mth("MULTIPLY",mth("MAXIMUM",dot((-.4,-.7,.6)),0.0),.05),mth("ADD",mth("MULTIPLY",lw.outputs["Facing"],.05),.04)); K.append((lift.node,None)); LIFT.append(lift.node)
            amt=N("ShaderNodeValue"); amt.outputs[0].default_value=1.0; AMT.append(amt); sc=mth("MULTIPLY",lift,amt.outputs[0])
            cx=N("ShaderNodeCombineXYZ")
            for i in range(3): nt.links.new(sc,cx.inputs[i])
            add=N("ShaderNodeVectorMath"); add.operation="ADD"; nt.links.new(mul.outputs[0],add.inputs[0]); nt.links.new(cx.outputs[0],add.inputs[1])
            rough=bs.inputs["Roughness"].default_value
            sp=mth("MULTIPLY",mth("POWER",mth("MAXIMUM",dot((-.3,-.85,.42)),0.0),30),.45*max(0,1-rough*1.3)+.08)
            rim=mth("MULTIPLY",mth("POWER",lw.outputs["Facing"],3),mth("MAXIMUM",dot((.8,.1,.3)),0.0))
            col=N("ShaderNodeVectorMath"); col.operation="SCALE"; col.inputs[0].default_value=(.45,.22,.8); nt.links.new(rim,col.inputs["Scale"])
            a2=N("ShaderNodeVectorMath"); a2.operation="ADD"; nt.links.new(add.outputs[0],a2.inputs[0]); nt.links.new(col.outputs[0],a2.inputs[1])
            s3=N("ShaderNodeCombineXYZ")
            for i in range(3): nt.links.new(sp,s3.inputs[i])
            a3=N("ShaderNodeVectorMath"); a3.operation="ADD"; nt.links.new(a2.outputs[0],a3.inputs[0]); nt.links.new(s3.outputs[0],a3.inputs[1])
            nt.links.new(a3.outputs[0],em.inputs["Color"])
            GAIN.append(GA[-1])
            es=bs.inputs["Emission Strength"]
            if es.default_value>0 and any(x>0 for x in bs.inputs["Emission Color"].default_value[:3]): em.inputs["Strength"].default_value=1+es.default_value*.5
            out=em.outputs[0]; al=bs.inputs["Alpha"]
            if al.links or al.default_value<.99:
                tr=N("ShaderNodeBsdfTransparent"); mx=N("ShaderNodeMixShader")
                if al.links: nt.links.new(al.links[0].from_socket,mx.inputs[0])
                else: mx.inputs[0].default_value=al.default_value
                nt.links.new(tr.outputs[0],mx.inputs[1]); nt.links.new(em.outputs[0],mx.inputs[2]); out=mx.outputs[0]
            for l in list(bs.outputs[0].links): nt.links.new(out,l.to_socket)
            n_+=1
    return n_
r.image_settings.file_format="PNG"; print("R engine",r.engine); print("R flattened",flatten()); c.samples=2; c.use_denoising=False; c.max_bounces=0; c.transparent_max_bounces=8

def gain(g):
    for nd in GAIN:
        lit=nd; a=lit.inputs[0].links[0].from_node; a.inputs[1].default_value=.65*g; lit.inputs[1].links[0].from_node.inputs[1].default_value=.4*g
def tune(l,g):
    for v in AMT: v.outputs[0].default_value=l
    gain(g)

R=[cv2.imread(f"o/old_{f}.png") for f in F]
tune(1.2,1.35)

MT=[]; 
for m in bpy.data.materials:
    if not m.use_nodes: continue
    nt=m.node_tree
    ems=[n for n in nt.nodes if n.type=="EMISSION" and n.inputs["Color"].links]
    for em in ems:
        src=em.inputs["Color"].links[0].from_socket
        mu=nt.nodes.new("ShaderNodeVectorMath"); mu.operation="MULTIPLY"; mu.inputs[1].default_value=(1,1,1)
        nt.links.new(src,mu.inputs[0]); nt.links.new(mu.outputs[0],em.inputs["Color"]); MT.append((m.name,nt,em,mu))
names=sorted({m for m,*_ in MT}); rng=np.random.default_rng(1)
import colorsys
vals=[(i%5,(i//5)%5,i//25) for i in range(len(names))]
def lin2s(x): return x
rf=F[1]
def ids():
    old_vs=(s.view_settings.view_transform,s.view_settings.exposure,s.view_settings.look); s.view_settings.view_transform="Raw"; s.view_settings.exposure=0; s.view_settings.look="None"; s.render.dither_intensity=0
    col={n:((v[0]+1)/5,(v[1]+1)/5,(v[2]+1)/5) for n,v in zip(names,vals)}
    for n,nt,em,mu in MT:
        cx=nt.nodes.new("ShaderNodeRGB"); cx.outputs[0].default_value=(*col[n],1); l=nt.links.new(cx.outputs[0],em.inputs["Color"]); cx.name="IDC"
        em["st"]=em.inputs["Strength"].default_value; em.inputs["Strength"].default_value=1
    c.samples=1; c.filter_width=.01; rnd(rf,"ids")
    for n,nt,em,mu in MT:
        nt.nodes.remove(nt.nodes["IDC"]); nt.links.new(mu.outputs[0],em.inputs["Color"]); em.inputs["Strength"].default_value=em["st"]
    s.view_settings.view_transform,s.view_settings.exposure,s.view_settings.look=old_vs; c.filter_width=1.5; s.render.dither_intensity=1
    im=cv2.imread(f"o/ids.png")[...,::-1].astype(float)/255
    k=np.ones((3,3),np.uint8)
    return {n:cv2.erode((np.abs(im-np.array(col[n])).max(2)<.03).astype(np.uint8),k).astype(bool) for n in names}
M=ids(); print("R masks",len(names),sum(1 for m in M.values() if m.sum()>60),flush=True)
ref=cv2.imread(f"o/old_{rf}.png").astype(float)
gains={n:np.ones(3) for n in names}
c.samples=4; c.use_adaptive_sampling=False; r.use_persistent_data=True
for it in range(4):
    rnd(rf,"g"); new=cv2.imread("o/g.png").astype(float)
    print("R it",it,round(float(np.abs(new-ref).mean()),1),flush=True)
    for n,m in M.items():
        if m.sum()<=60: continue
        ratio=(np.median(ref[m],0)+4)/(np.median(new[m],0)+4)
        gains[n]=np.clip(gains[n]*(ratio**1.8)[::-1][::-1] if False else gains[n]*(ratio[::-1]**1.8),.2,4)
    for n,nt,em,mu in MT: mu.inputs[1].default_value=tuple(gains[n])
rnd(F[0],"warm"); rows=[]
for f in F:
    dt=rnd(f,f"m_{f}"); a=cv2.imread(f"o/old_{f}.png"); b=cv2.imread(f"o/m_{f}.png")
    print("R",f,round(dt,2),"diff",round(float(np.abs(a.astype(float)-b).mean()),1),flush=True); rows.append(np.hstack([a,b]))
cv2.imwrite("o/cmp6.png",cv2.resize(np.vstack(rows[::2]),None,fx=.6,fy=.6))
