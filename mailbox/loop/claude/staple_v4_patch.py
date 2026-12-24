"""Staple Short: V3 -> V4. Five small repairs, nothing else. Written and tested by Claude, 24 December 2026.
  python staple_v4_patch.py <RECONSTRUCTED_grade48_visual_v3_motion.py> <new V4 file>
Stops if the V3 file is not exactly the known one or if one place is not found once."""
import hashlib, sys
src, dst = sys.argv[1:3]; s = open(src, encoding="utf-8").read()
if hashlib.sha256(s.encode()).hexdigest() != "d5e9366f775838a1a5167dcca929884b191d942a234c49910c65a938c7bf4dcb": sys.exit("this is not the V3 source")
def rep(a, b, n=1):
    global s
    if s.count(a) != n: sys.exit("found %d times instead of %d: %s" % (s.count(a), n, a[:70]))
    s = s.replace(a, b)
# 1. squeezed eyes were two blank grey balls (0.20-1.06 s, 3.00-3.60 s, 9.40-9.57 s): a narrow, trembling slit with a pupil instead
rep("def ease(x):u=max", "fk.EYES['strain']=(.62,.44)\ndef ease(x):u=max")
rep("eyes='wide' if t<.20 else 'squeeze' if t<1.06 else 'angry'", "eyes='wide' if t<.20 else 'strain' if t<1.06 else 'angry'")
rep("eyes='open' if t<2.65 else 'angry' if t<3.0 else 'squeeze' if t<3.6 else 'squeeze' if t<4.25 else 'open'", "eyes='open' if t<2.65 else 'angry' if t<3.0 else 'strain' if t<4.25 else 'open'")
rep("eyes='sad' if t<9.4 else 'squeeze' if t<10.2 else 'sad'", "eyes='sad' if t<9.4 else 'strain' if t<10.2 else 'sad'")
rep("    set_face(HX,i,eyes,mouth,look=look,one=one)", "    if eyes=='strain':look=(look[0]+.10*math.sin(2*math.pi*8*t),look[1])\n    set_face(HX,i,eyes,mouth,look=look,one=one)")
# 2. 4.3-4.67 s: the sheets cut through the metal leg. In both close-ups he sits .055 lower (this also removes a fold in the metal at 10.1 s)
rep("wire_depth=mix(.80,.25,u);wire_u=(ease((t-3.70)/.93) if not outward else u)", "wire_depth=mix(.80,.25,u)+(.055 if cutaway else 0);wire_u=(ease((t-3.70)/.93) if not outward else u)")
# 3. 9.57-10.20 s: blown-out metal. Less key light in this close-up only
rep("620 if cur==END else 950 if not warm else 1350", "620 if cur==END else 260 if cutaway and mode=='outward' else 950 if not warm else 1350")
rep("K.light('fill',(3,-3,2.8),310 if cur==END else 540", "K.light('fill',(3,-3,2.8),310 if cur==END else 170 if cutaway and mode=='outward' else 540")
# 4. 10.90-11.60 s: the voice says 'slides out' and nothing slid out. Now he does. The camera is set on the resting pose, then he rises
rep("PEEL.location.z=0;ground_before=None;eyes='open' if t<11.10 else 'happy' if t<11.9 else 'happy'", "PEEL.location.z=0;HR['root'].location.z=.62;HR['root'].rotation_euler.y=0;ground_before=None;eyes='open' if t<10.92 else 'wide' if t<11.32 else 'happy'")
rep("look=(.45,-.12);cam,tgt=(2.1,-.35,1.15)", "look=(.45,-.12) if t<10.45 else (.25,-.75) if t<10.92 else (.45,.35);cam,tgt=(2.1,-.35,1.15)")
rep("wire_depth=.38;wire_u=1;body_arc=-.14*ease((t-10.20)/.70)", "wire_depth=.38;wire_u=1;body_arc=.02")
rep("    insert_foot=None;terminal_tip=None;macro_camera=None\n", """    if cur==PEEL:
        up=ease((t-10.92)/.44);free=max(0,min(1,(t-11.36)/.24));wire_u=1-ease((t-10.92)/.30)+.7*ease((t-11.36)/.16);wire_depth=mix(.38,.74,ease((t-10.92)/.34));body_arc=.02-.10*math.sin(math.pi*ease((t-10.55)/.37))+.13*math.sin(math.pi*up)-.05*math.sin(math.pi*free)
        HR['root'].location.z=.62+.95*up+.05*math.sin(math.pi*free);HR['root'].rotation_euler.y=math.radians(3.5*math.sin(2*math.pi*4*(t-10.45))*(1 if 10.45<t<10.92 else 0)-9*up);update_wire(HR['mouth_wire'],curve_points(wire_depth,body_arc,mode,wire_u))
        for loc,(g,upl,lo) in zip(HR['eye_orig'],HR['face'].eyes):g.parent.location.z=loc.z+body_arc*(1-(loc.x/.68)**2)
        bpy.context.view_layer.update()
    insert_foot=None;terminal_tip=None;macro_camera=None
""")
# 5. 11.60-13.43 s: the crowd had exactly his eyes. Now darker whites and brown eyes, only he has blue ones
rep("proto=empty('sixteen large witness prototype',None)", "CWHITE=fk.mat('crowd eye whites',(.52,.50,.46),.34,.15);CIRIS=fk.mat('crowd iris',(.20,.085,.025),.34,.12)\nproto=empty('sixteen large witness prototype',None)")
rep("white=K.ball(r,WHITE,proto,(x,yc,z),seg=20)", "white=K.ball(r,CWHITE,proto,(x,yc,z),seg=20)")
rep("iris=K.ball(r*.63,IRIS,gaze", "iris=K.ball(r*.63,CIRIS,gaze")
open(dst, "w", encoding="utf-8", newline="\n").write(s); print("V4 written", hashlib.sha256(s.encode()).hexdigest())
