"""Staple Short: V4 -> V5. Three repairs, nothing else. Pictures 0 to 305 change only by 1 and 2, pictures 306 to 402 by 3. Written and tested by Claude, 24 December 2026.
  python staple_v4_patch.py <V3 source> <V4 source>      first
  python staple_v5_patch.py <V4 source> <V5 source>
Stops if the V4 file is not exactly the known one or if one place is not found once."""
import hashlib, sys
src, dst = sys.argv[1:3]; s = open(src, encoding="utf-8").read()
if hashlib.sha256(s.encode()).hexdigest() != "275028b7c4390ebbd2c5334955f545f8f6fa8848ed75a197ee4a4f92e701b533": sys.exit("this is not the V4 source")
def rep(a, b):
    global s
    if s.count(a) != 1: sys.exit("found %d times instead of 1: %s" % (s.count(a), a[:70]))
    s = s.replace(a, b)
# 1. 8.77-9.57 s and 11.2-11.6 s: a lamp was mirrored in the pupils, they were grey and he looked blind. Pupils do not mirror any more, the white glint stays
rep("def ease(x):u=max", """for _m in bpy.data.materials:
    if _m.name.startswith('fk_pupil'):
        _i=_m.node_tree.nodes['Principled BSDF'].inputs;_i['Coat Weight'].default_value=0;_i['Specular IOR Level'].default_value=0;_i['Roughness'].default_value=.9
def ease(x):u=max""")
# 2. 4.67-5.53 s 'keeps the sheets together': his smile hung down INTO the paper, the sheets cut through his face. He sits .08 higher with legs .08 longer: feet stay where they were, the smile lies on the paper
rep("wire_u=(ease((t-3.70)/.93) if not outward else u)", "smile_up=.08 if not outward and t>=4.666667 else 0;HM['root'].location.z+=smile_up;wire_depth+=smile_up;wire_u=(ease((t-3.70)/.93) if not outward else u)")
# 3. The voice says 'slides' at 11.53 s and 'out' at 11.86 s (measured in the voice file), the picture had already cut away at 11.60 s. Now he slides 11.56-12.00 s, pops free in the small silence of the 't' at 12.00 s, the cut is at 12.20 s. Before that he still wobbles from the stamp and tests his legs. The crowd blinks in the pause before 'just visiting' (12.78 s)
rep("elif t<11.60:", "elif t<12.20:")
rep("u=ease((t-10.20)/(11.60-10.20))", "u=ease((t-10.20)/(12.20-10.20))")
rep("eyes='open' if t<10.92 else 'wide' if t<11.32 else 'happy'", "eyes='open' if t<11.56 else 'wide' if t<11.96 else 'happy'")
rep("look=(.45,-.12) if t<10.45 else (.25,-.75) if t<10.92 else (.45,.35)", "look=(.45,-.12) if t<10.60 else (.25,-.75) if t<11.16 else (-.20,.05) if t<11.56 else (.45,.35)")
rep("        up=ease((t-10.92)/.44)", "        test=math.sin(math.pi*max(0,min(1,(t-10.62)/.40)));t0=t;t=t-.64\n        up=ease((t-10.92)/.44)")
rep("HR['root'].location.z=.62+.95*up", "t=t0;wire_u-=.34*test;body_arc+=.05*test+.09*math.exp(-5*(t-10.20))*math.sin(2*math.pi*4.5*(t-10.20));HR['root'].location.z=.62+.95*up")
rep("math.radians(3.5*math.sin(2*math.pi*4*(t-10.45))*(1 if 10.45<t<10.92 else 0)-9*up)", "math.radians(3.5*math.sin(2*math.pi*4*(t-11.09))*(1 if 11.09<t<11.56 else 0)-9*up)")
rep("et=t-11.60;u=ease(et/.50)", "et=t-12.20;u=ease(et/.28)")
rep("math.sin(math.pi*min(1,et/.5))", "math.sin(math.pi*min(1,et/.28))")
rep("body_arc=-.28*ease((t-12.18)/.62)+.012*math.sin(2*math.pi*max(0,min(1,(t-12.80)/.20)))", "body_arc=-.28*ease((t-12.58)/.42)+.012*math.sin(2*math.pi*max(0,min(1,(t-13.00)/.20)))")
rep("crowd_arc=-.28*ease((t-13.00)/.20)", "crowd_arc=-.28*ease((t-13.06)/.20)")
rep("gaze_deg=mix(-25,25,ease((t-12.10)/.50))", "gaze_deg=mix(-25,25,ease((t-12.36)/.36))")
rep("(t-12.34)/.12", "(t-12.72)/.12")
rep("eyes='wide' if 12.10<=t<12.80 else 'happy'", "eyes='wide' if 12.36<=t<13.00 else 'happy'")
rep("look=(.35,.02) if t<12.10 else (0,-.23)", "look=(.35,.02) if t<12.40 else (0,-.23)")
open(dst, "w", encoding="utf-8", newline="\n").write(s); print("V5 written", hashlib.sha256(s.encode()).hexdigest())
