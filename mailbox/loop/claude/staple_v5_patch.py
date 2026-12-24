"""Staple Short: V4 -> V5. Two repairs, nothing else. Written and tested by Claude, 24 December 2026.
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
open(dst, "w", encoding="utf-8", newline="\n").write(s); print("V5 written", hashlib.sha256(s.encode()).hexdigest())
