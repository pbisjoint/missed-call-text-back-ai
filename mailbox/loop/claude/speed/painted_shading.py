exec(open("/home/claude/sb_work/head.py").read())
def flatten():
    done=0
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        nt=m.node_tree
        for b in [n for n in nt.nodes if n.type=="BSDF_PRINCIPLED"]:
            N=nt.nodes.new
            geo=N("ShaderNodeNewGeometry")
            def dot(v):
                d=N("ShaderNodeVectorMath"); d.operation="DOT_PRODUCT"; l=np.array(v)/np.linalg.norm(v); d.inputs[1].default_value=tuple(l); nt.links.new(geo.outputs["Normal"],d.inputs[0]); return d.outputs["Value"]
            def mth(op,a,b_,clamp=False):
                x=N("ShaderNodeMath"); x.operation=op; x.use_clamp=clamp
                for i,v in enumerate((a,b_)):
                    if isinstance(v,(int,float)): x.inputs[i].default_value=v
                    else: nt.links.new(v,x.inputs[i])
                return x.outputs[0]
            key=mth("MAXIMUM",dot((-.4,-.7,.6)),0.0); fill=mth("MULTIPLY_ADD" if False else "ADD",mth("MULTIPLY",dot((0,0,1)),0.18),0.55)
            lit=mth("ADD",fill,mth("MULTIPLY",key,0.55))
            mul=N("ShaderNodeVectorMath"); mul.operation="SCALE"
            bc=b.inputs["Base Color"]
            if bc.links: nt.links.new(bc.links[0].from_socket,mul.inputs[0])
            else: mul.inputs[0].default_value=bc.default_value[:3]
            nt.links.new(lit,mul.inputs["Scale"])
            spec=mth("MULTIPLY",mth("POWER",mth("MAXIMUM",dot((-.3,-.85,.42)),0.0),40.0),0.5*max(0.0,1-b.inputs["Roughness"].default_value*1.6))
            add=N("ShaderNodeVectorMath"); add.operation="ADD"; nt.links.new(mul.outputs[0],add.inputs[0]); cx=N("ShaderNodeCombineXYZ")
            for i in range(3): nt.links.new(spec,cx.inputs[i])
            nt.links.new(cx.outputs[0],add.inputs[1])
            em=N("ShaderNodeEmission"); nt.links.new(add.outputs[0],em.inputs["Color"])
            es=b.inputs["Emission Strength"].default_value
            if es>0: nt.links.new(mth("ADD",1.0,es*.5),em.inputs["Strength"])
            out_sock=em.outputs[0]; a=b.inputs["Alpha"].default_value; tr=b.inputs["Transmission Weight"].default_value
            if a<.99 or tr>.5:
                t=N("ShaderNodeBsdfTransparent"); mx=N("ShaderNodeMixShader"); mx.inputs[0].default_value=a if a<.99 else .2; nt.links.new(t.outputs[0],mx.inputs[1]); nt.links.new(em.outputs[0],mx.inputs[2]); out_sock=mx.outputs[0]
            for l in list(b.outputs[0].links): nt.links.new(out_sock,l.to_socket)
            done+=1
    return done
print("R flattened",flatten())
c.use_denoising=False; c.max_bounces=0; c.transparent_max_bounces=8; c.use_adaptive_sampling=True
F=(178,190,470,520)
for tag,W,H,spp in (("f4",540,960,4),("f2",468,832,4)):
    r.resolution_x,r.resolution_y=W,H; c.samples=spp
    t=[rnd(f,f"{tag}_{f}") for f in (F[0],)+F]; print("R %s %.2f s"%(tag,np.mean(t[1:])),flush=True)
rows=[np.hstack([cv2.imread(f"o/ref_{f}.png"),cv2.imread(f"o/f4_{f}.png")]) for f in (190,470,520)]
cv2.imwrite("cmp.png",cv2.resize(np.vstack(rows),None,fx=.6,fy=.6,interpolation=cv2.INTER_AREA))
