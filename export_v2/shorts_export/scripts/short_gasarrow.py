"""Short (ShoeBilly 12:30 ET slot, 2026-12-26): what does the arrow on the fuel gauge mean? Everyday Object Secrets #7. Bet SB-1.
Fully procedural objects only (car, pump, gauge: machines with faces; no people, no animals). usage: short_gasarrow.py plan | stills <out> <w> <h> <spp> <frames..> | anim ..."""
import sys, os, json, math, re, random, time
_T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
FPS = 30; VO = os.environ.get("VO_DIR", "gasarrow_vo")
T = {t["id"]: t for t in json.load(open(f"{VO}/timings.json"))}; WD = json.load(open(f"{VO}/words.json"))
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
def fr(t): return int(round(t * FPS)) + 1
def W_(line, c, dflt=0.3):
    a = T[line]["start"] - 0.05
    for x in WD:
        if norm(x["w"]) == c and a - 1e-6 <= x["s"] <= T[line]["end"] + 0.3: return x["s"]
    print("word fallback", line, c); return T[line]["start"] + dflt
END_T = T["end"]["end"] + 0.70; N = fr(END_T)
t_tiny = W_("hook", "tiny", 1.4); t_side = W_("b1", "side", 1.5); t_gascap = W_("b1", "gas", 2.0)
t_click = W_("b2", "click", 1.5); t_left = W_("b3", "left", 2.0); t_right = W_("b3", "right", 2.6)
t_nineteen = W_("b4", "nineteen", 1.2); t_can = W_("b5", "can", 2.2); t_twice = W_("b6", "twice", 1.4); t_or = W_("end", "or", 1.2)
RAW = [("S1", 0.0), ("S1b", max(t_tiny - 0.10, 1.45)), ("S2", T["b1"]["start"] - 0.08), ("S2b", min(max(t_side - 0.55, T["b1"]["start"] + 0.95), T["b1"]["start"] + 1.35)),
       ("S3", T["b2"]["start"] - 0.08), ("S3b", t_click - 0.35), ("S4", T["b3"]["start"] - 0.08), ("S4b", t_left - 0.22), ("S5", T["b4"]["start"] - 0.08),
       ("S6", T["b5"]["start"] - 0.08), ("S6b", t_can - 0.20), ("S7", T["b6"]["start"] - 0.08), ("S8", T["end"]["start"] - 0.08), ("S8b", t_or - 0.10)]
CUTS = []; _prev = -1.0
for n, t in RAW:
    t = t if _prev < 0 else max(t, _prev + 0.75); CUTS.append((n, t)); _prev = t
CUT = dict(CUTS); ORDER = [n for n, _ in CUTS]; SHOT = {}
for i, n in enumerate(ORDER):
    SHOT[n] = (fr(CUT[n]), (fr(CUT[ORDER[i + 1]]) - 1) if i + 1 < len(ORDER) else N)
SNAP1 = 0.92                                             # first hose snap lands on the pump
SNAP2 = CUT["S2"] - 0.42                                 # second snap lands on the car's face
t_arrow = CUT["S2"] + 0.35                               # the tiny arrow grows
t_open = max(t_gascap - 0.05, CUT["S2b"] + 0.45)         # cap pops open
t_in = max(t_click - 0.02, CUT["S3b"] + 0.3)             # nozzle clicks in
if sys.argv[1] == "plan":
    print("N", N, "dur", round(END_T, 2)); [print(n, a, b, round((b - a + 1) / FPS, 2), "s", "start_s", round((a - 1) / FPS, 2)) for n, (a, b) in SHOT.items()]
    print("SNAP1", SNAP1, "SNAP2", round(SNAP2, 2), "arrow", round(t_arrow, 2), "open", round(t_open, 2), "click", round(t_in, 2))
    os.makedirs("out", exist_ok=True)
    json.dump({"order": ORDER, "shots": {n: list(SHOT[n]) for n in ORDER}, "glows": [t_open + 0.05, t_in + 0.05],
               "nums": [0.02, t_arrow, t_open, t_in, t_twice],
               "zoom": [[SNAP1, 0.14, 1.08], [SNAP2, 0.14, 1.09], [t_arrow + 0.05, 0.18, 1.07], [t_in, 0.16, 1.07], [t_twice, 0.16, 1.08]], "shake": [],
               "whip": ["S2", "S3", "S4", "S5", "S6", "S7", "S8"],
               "boom": END_T - 0.12, "cuts": [SHOT[n][0] for n in ORDER], "demo": [round(CUT["S3"] + 0.1, 2), 2.2]}, open("out/sgasarrow_meta.json", "w")); sys.exit()

import zshorts as z, bpy, bmesh
from mathutils import Vector
mode, out = sys.argv[1], sys.argv[2]; W_PX, H_PX, SPP = (int(x) for x in sys.argv[3:6])
s = z.reset(W_PX, H_PX, fps=FPS, samples=SPP); z.look(s, mblur=False)
s.cycles.denoising_quality = "FAST"; s.cycles.denoising_input_passes = "RGB"; s.render.use_persistent_data = True
s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = False; s.cycles.glossy_bounces = 3; s.cycles.max_bounces = 4
try: z.sky(z.ph_hdri("studio_small_03"), float(os.environ.get("SKY_K", 0.85)))
except Exception as _e:
    print("HDRI fallback", _e); z.sky(z.ph_hdri("kiara_7_late-afternoon"), 0.6)
D2R = math.radians
bpy.context.preferences.edit.use_global_undo = False
def ease(t): t = max(0.0, min(1.0, t)); return t * t * (3 - 2 * t)
def seg(t, a, b): return ease((t - a) / max(b - a, 1e-6))
def lerp(p, q, t): return [p[i] + (q[i] - p[i]) * t for i in range(len(p))]
def track(t, pts):
    """piecewise eased value: pts = [(time, value), ...]"""
    if t <= pts[0][0]: return pts[0][1]
    for (a, va), (b, vb) in zip(pts, pts[1:]):
        if t <= b:
            u = seg(t, a, b)
            return [va[i] + (vb[i] - va[i]) * u for i in range(len(va))] if isinstance(va, (list, tuple)) else va + (vb - va) * u
    return pts[-1][1]
def pbr(name, col, rough=0.4, metal=0.0, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit; return m
def emat(col, strength=1.0, name="e"):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (*col, 1); em.inputs["Strength"].default_value = strength
    o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(em.outputs[0], o.inputs[0]); return m
def link(o): s.collection.objects.link(o); return o
def empty(name, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None); link(e); e.location = loc; return e
def child(o, p): o.parent = p; return o
def smooth(o):
    for p in o.data.polygons: p.use_smooth = True
    return o
_MESH = {}
def _obj(key, mat, build, smooth_=False):
    """object from a cached mesh (no bpy.ops: operators get very slow with many objects)"""
    k = (key, mat.name)
    me = _MESH.get(k)
    if me is None:
        bm = bmesh.new(); build(bm); me = bpy.data.meshes.new("m"); bm.to_mesh(me); bm.free(); me.materials.append(mat)
        if smooth_:
            for p in me.polygons: p.use_smooth = True
        _MESH[k] = me
    o = bpy.data.objects.new("o", me); link(o); return o
def box(c, sz, mat, rot=(0, 0, 0), bev=0.0):
    def build(bm):
        bmesh.ops.create_cube(bm, size=1.0)
        for v in bm.verts: v.co.x *= sz[0]; v.co.y *= sz[1]; v.co.z *= sz[2]
    o = _obj(("box",) + tuple(round(x, 5) for x in sz), mat, build); o.location = c; o.rotation_euler = rot
    if bev > 0:
        md = o.modifiers.new("bev", "BEVEL"); md.width = bev; md.segments = 3
    return o
def cyl(c, r, d, mat, v=40, rot=(0, 0, 0)):
    build = lambda bm: bmesh.ops.create_cone(bm, cap_ends=True, cap_tris=False, segments=v, radius1=r, radius2=r, depth=d)
    o = _obj(("cyl", round(r, 5), round(d, 5), v), mat, build, True); o.location = c; o.rotation_euler = rot
    md = o.modifiers.new("es", "EDGE_SPLIT"); md.split_angle = D2R(40); return o
def sph(c, r, mat, scale=(1, 1, 1), seg_=20, rings=10):
    build = lambda bm: bmesh.ops.create_uvsphere(bm, u_segments=seg_, v_segments=rings, radius=r)
    o = _obj(("sph", round(r, 5), seg_, rings), mat, build, True); o.location = c; o.scale = scale; return o
def torus(c, R, r, mat, rot=(0, 0, 0)):
    def build(bm, na=48, nb=10):
        vs = [[bm.verts.new(((R + r * math.cos(2 * math.pi * j / nb)) * math.cos(2 * math.pi * i / na), (R + r * math.cos(2 * math.pi * j / nb)) * math.sin(2 * math.pi * i / na), r * math.sin(2 * math.pi * j / nb))) for j in range(nb)] for i in range(na)]
        for i in range(na):
            for j in range(nb): bm.faces.new((vs[i][j], vs[(i + 1) % na][j], vs[(i + 1) % na][(j + 1) % nb], vs[i][(j + 1) % nb]))
    o = _obj(("torus", round(R, 5), round(r, 5)), mat, build, True); o.location = c; o.rotation_euler = rot; return o
def slab(name, pts, y0, y1, mat, loc=(0, 0, 0), bev=0.012):
    """extrude an (x, z) outline along y; pts counter-clockwise seen from the camera (-y)"""
    bm = bmesh.new(); f = [bm.verts.new((x, y0, zz)) for x, zz in pts]; b = [bm.verts.new((x, y1, zz)) for x, zz in pts]; n = len(pts)
    bm.faces.new(f); bm.faces.new(b[::-1])
    for i in range(n): bm.faces.new((f[i], b[i], b[(i + 1) % n], f[(i + 1) % n]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = bpy.data.objects.new(name, me); link(o); o.location = loc; me.materials.append(mat)
    if bev > 0:
        md = o.modifiers.new("bev", "BEVEL"); md.width = bev; md.segments = 2
    return o
def key_scale(o, pts):
    base = o.scale.copy()
    for f, k in pts: o.scale = (base[0] * k, base[1] * k, base[2] * k); o.keyframe_insert("scale", frame=f)
    o.scale = base
def key(ob, f, loc=None, rot=None):
    if loc is not None: ob.location = loc; ob.keyframe_insert("location", frame=f)
    if rot is not None: ob.rotation_euler = rot; ob.keyframe_insert("rotation_euler", frame=f)
def vis_window(o, t0, t1):
    a, b = fr(t0), fr(t1); key_scale(o, [(1, 0.001), (max(1, a - 1), 0.001), (a, 1.0), (b, 1.0), (b + 1, 0.001)])
def pop_in(o, t, over=1.3):
    f = fr(t); key_scale(o, [(1, 0.001), (max(1, f - 1), 0.001), (f + 3, over), (f + 6, 1.0)])
def lamp(loc, energy, color, size, rot):
    ld = bpy.data.lights.new("a", "AREA"); ld.energy = energy; ld.color = color; ld.size = size
    ob = bpy.data.objects.new("a", ld); link(ob); ob.location = loc; ob.rotation_euler = rot; return ob
def plane(size, loc, mat):
    build = lambda bm: bmesh.ops.create_grid(bm, x_segments=1, y_segments=1, size=size / 2.0)
    o = _obj(("plane", size), mat, build); o.location = loc; o.rotation_euler = (D2R(90), 0, 0); return o
def face_track(parts, kind, pts):
    """pts = [(time, state)], switches the visible eyes/mouth variant at each time"""
    for name, o in parts[kind].items():
        keys = []
        for t, st in pts:
            f = max(1, fr(t)); k = 1.0 if st == name else 0.001
            if keys: keys.append((f - 1, keys[-1][1]))
            keys.append((f, k))
        key_scale(o, keys)
def animate(o, fn, t0=0.0, t1=None):
    """fn(t) -> (loc, rot)"""
    a = max(1, fr(t0)); b = N if t1 is None else min(N, fr(t1))
    for f in range(a, b + 1):
        loc, rot = fn((f - 1) / FPS); key(o, f, loc, rot)
def noise_bump(m, scale=60.0, strength=0.15):
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]; tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = strength; bp.inputs["Distance"].default_value = 0.02
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"]); nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"]); return m
def gradient(x0, lo, hi, z1=2.6, strength=1.0):
    m = bpy.data.materials.new("g%d" % int(x0)); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    ge = nt.nodes.new("ShaderNodeNewGeometry"); sep = nt.nodes.new("ShaderNodeSeparateXYZ"); mr = nt.nodes.new("ShaderNodeMapRange")
    mr.inputs["From Min"].default_value = -0.3; mr.inputs["From Max"].default_value = z1
    rp = nt.nodes.new("ShaderNodeValToRGB"); el = rp.color_ramp.elements; el[0].color = (*lo, 1); el[1].color = (*hi, 1)
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Strength"].default_value = strength; om = nt.nodes.new("ShaderNodeOutputMaterial")
    nt.links.new(ge.outputs["Position"], sep.inputs[0]); nt.links.new(sep.outputs["Z"], mr.inputs["Value"]); nt.links.new(mr.outputs[0], rp.inputs[0]); nt.links.new(rp.outputs[0], em.inputs[0]); nt.links.new(em.outputs[0], om.inputs[0])
    return plane(36, (x0, 3.2, 1.0), m)
def checker_floor(x0, c1, c2, scale=2.6):
    m = pbr("fl%d" % int(x0), c1, 0.55, 0.0, 0.05); nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); ck = nt.nodes.new("ShaderNodeTexChecker"); ck.inputs["Scale"].default_value = scale
    ck.inputs["Color1"].default_value = (*c1, 1); ck.inputs["Color2"].default_value = (*c2, 1)
    mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Location"].default_value = (0.03, 0.03, 0.03)
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], ck.inputs["Vector"])
    nt.links.new(ck.outputs["Color"], b.inputs["Base Color"]); nt.links.new(ck.outputs["Color"], b.inputs["Emission Color"]); noise_bump(m, 30.0, 0.2)
    return box((x0, 0.0, -0.10), (30.0, 5.6, 0.2), m)
def sparkle(x, y, z_, n, rad, length, mat=None, name="sp"):
    g = empty(name, (x, y, z_))
    for i in range(n):
        a = 2 * math.pi * i / n; child(box((rad * math.cos(a), 0, rad * math.sin(a)), (length, 0.01, 0.034), mat or WHITE_E, (0, -a, 0)), g)
    return g
def burst(g, t, dur=0.35):
    f = fr(t); key_scale(g, [(1, 0.001), (max(1, f - 1), 0.001), (f, 0.55), (f + 3, 1.15), (f + int(dur * FPS), 1.3), (f + int(dur * FPS) + 1, 0.001)])
# ------------------------------------------------ materials
def bands(name, c1, c2, scale=5.0, emit=0.22, rough=0.22):
    m = pbr(name, c1, rough); nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); wv = nt.nodes.new("ShaderNodeTexWave"); wv.inputs["Scale"].default_value = scale; wv.inputs["Distortion"].default_value = 1.2
    rp = nt.nodes.new("ShaderNodeValToRGB"); el = rp.color_ramp.elements; el[0].position = 0.40; el[0].color = (*c1, 1); el[1].position = 0.60; el[1].color = (*c2, 1)
    nt.links.new(tc.outputs["Object"], wv.inputs["Vector"]); nt.links.new(wv.outputs["Fac"], rp.inputs[0])
    nt.links.new(rp.outputs[0], b.inputs["Base Color"]); nt.links.new(rp.outputs[0], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit; return m
SKIN = bands("skin", (1.0, 0.055, 0.0), (1.0, 0.23, 0.0), 3.2)
SKIN_H = pbr("skinh", (1.0, 0.10, 0.0), 0.2, 0.0, 0.22)
LABEL = SKIN_H
EYEW = pbr("eyew", (1.0, 1.0, 1.0), 0.2, 0.0, 0.6)
INK = pbr("ink", (0.008, 0.006, 0.012), 0.35)
CHEEK = pbr("cheek", (1.0, 0.04, 0.10), 0.5, 0.0, 0.25)
TONGUE = pbr("tongue", (0.95, 0.10, 0.14), 0.4, 0.0, 0.25)
SICK = pbr("sick", (0.20, 0.85, 0.10), 0.5, 0.0, 0.35)
MESHM = pbr("meshm", (0.030, 0.035, 0.050), 0.32, 0.85, 0.02)
STEEL = pbr("steel", (0.80, 0.82, 0.88), 0.24, 1.0, 0.04)
BODY = pbr("body", (0.0, 0.42, 0.40), 0.22, 0.35, 0.08)
BODY_D = pbr("bodyd", (0.0, 0.13, 0.15), 0.35, 0.3, 0.03)
CAV = pbr("cav", (1.0, 0.70, 0.24), 0.55, 0.0, 0.30)
CAV_D = pbr("cavd", (0.60, 0.33, 0.08), 0.6, 0.0, 0.22)
GLASS_P = pbr("glassp", (0.75, 0.95, 1.0), 0.2, 0.0, 0.5)
GOLD = pbr("gold", (1.0, 0.66, 0.10), 0.22, 1.0, 0.10)
RED = pbr("red", (0.85, 0.02, 0.02), 0.35, 0.0, 0.18)
PAPER = pbr("paper", (1.0, 0.93, 0.80), 0.6, 0.0, 0.22)
CORN = pbr("corn", (1.0, 0.82, 0.36), 0.6, 0.0, 0.22)
SHADE = pbr("shade", (0.004, 0.004, 0.008), 0.08, 0.4)
LIGHT = pbr("lightm", (1.0, 0.70, 0.0), 0.25, 0.0, 0.95)
WHITE_E = emat((1, 1, 1), 1.2, "whiteE")
PLATE = emat((0.012, 0.012, 0.02), 1.0, "plate")
YTXT = emat((1.0, 0.72, 0.0), 1.6, "ytxt"); WTXT = emat((1, 1, 1), 1.35, "wtxt"); RTXT = emat((1.0, 0.04, 0.02), 1.5, "rtxt"); GTXT = emat((0.15, 1.0, 0.3), 1.3, "gtxt")
ARROW = emat((1.0, 0.92, 0.05), 1.5, "arrow")
def brushed(m):
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]; tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.0, 1.0, 40.0)
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 4.0
    mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.3; mr.inputs["From Max"].default_value = 0.7; mr.inputs["To Min"].default_value = 0.18; mr.inputs["To Max"].default_value = 0.46
    nt.links.new(tc.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], nz.inputs["Vector"]); nt.links.new(nz.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs[0], b.inputs["Roughness"])
brushed(STEEL); brushed(MESHM)
def make_face(parent, name, yf, k=1.0):
    g = empty(name, (0, yf, 0.02)); child(g, parent); parts = {"eyes": {}, "mouth": {}}
    for n in ("open", "happy", "x", "smug", "sad", "mad", "strain"): parts["eyes"][n] = empty(name + "_e" + n); child(parts["eyes"][n], g)
    for n in ("smile", "open", "ouch", "grin", "frown", "flat"): parts["mouth"][n] = empty(name + "_m" + n); child(parts["mouth"][n], g)
    E, Mo = parts["eyes"], parts["mouth"]
    for sx in (-1, 1):
        ex = sx * 0.165 * k
        for st in ("open", "smug", "sad", "mad"):
            child(sph((ex, 0.0, 0.07 * k), 0.135 * k, EYEW, (1, 0.45, 1.12)), E[st])
            dz = {"open": 0.055, "smug": 0.03, "sad": 0.0, "mad": 0.055}[st]
            child(sph((ex - sx * 0.022 * k, -0.062 * k, dz * k), 0.072 * k, INK, (1, 0.45, 1.1)), E[st])
            child(sph((ex - sx * 0.022 * k + 0.028 * k, -0.098 * k, (dz + 0.04) * k), 0.022 * k, EYEW), E[st])
        child(box((ex, -0.085 * k, 0.155 * k), (0.29 * k, 0.04, 0.10 * k), SKIN_H, (0, D2R(-7 * sx), 0), 0.02), E["smug"])
        child(box((ex, -0.108 * k, 0.102 * k), (0.29 * k, 0.012, 0.028 * k), INK, (0, D2R(-7 * sx), 0)), E["smug"])
        for i in range(9):
            a = D2R(15 + i * 18.75); child(sph((ex - 0.105 * k * math.cos(a), -0.03, 0.03 * k + 0.09 * k * math.sin(a)), 0.030 * k, INK), E["happy"])
        for sg in (-1, 1): child(box((ex, -0.03, 0.07 * k), (0.23 * k, 0.016, 0.052 * k), INK, (0, D2R(40 * sg), 0)), E["x"])
        for sg in (-1, 1): child(box((ex, -0.035, (0.07 + 0.048 * sg) * k), (0.22 * k, 0.018, 0.050 * k), INK, (0, D2R(24 * sg * (1 if sx < 0 else -1)), 0)), E["strain"])
        child(box((ex * 1.05, -0.075 * k, 0.245 * k), (0.19 * k, 0.03, 0.052 * k), INK, (0, D2R(22 * sx), 0), 0.012), E["strain"])
        # eyebrows per mood
        for st, ang, zz in (("open", -8, 0.27), ("happy", -14, 0.27), ("x", 16, 0.27), ("smug", -4, 0.29), ("sad", -24, 0.27), ("mad", 26, 0.235)):
            child(box((ex * 1.05, -0.075 * k if st == "mad" else 0.02, zz * k), (0.19 * k, 0.03, 0.052 * k), INK, (0, D2R(ang * sx), 0), 0.012), E[st])
        child(sph((sx * 0.29 * k, 0.04 * k, -0.11 * k), 0.058 * k, CHEEK, (1, 0.3, 0.7)), g)
    def mz(x, z_): return (x * k, -0.035, z_ * k)
    for i in range(13):
        a = D2R(203 + i * 11.2); child(sph(mz(0.15 * math.cos(a), -0.10 + 0.12 * math.sin(a)), 0.030 * k, INK), Mo["smile"])
        a2 = D2R(23 + i * 11.2); child(sph(mz(0.14 * math.cos(a2), -0.30 + 0.12 * math.sin(a2)), 0.030 * k, INK), Mo["frown"])
    for i in range(9): child(sph(mz(-0.12 + 0.03 * i, -0.21), 0.028 * k, INK), Mo["flat"])
    child(sph((0, -0.012, -0.19 * k), 0.125 * k, INK, (1.0, 0.3, 0.92)), Mo["open"]); child(sph((0, -0.042, -0.245 * k), 0.066 * k, TONGUE, (1.15, 0.3, 0.55)), Mo["open"])
    child(sph((0, -0.012, -0.18 * k), 0.16 * k, INK, (1.2, 0.28, 0.66)), Mo["grin"]); child(box((0, -0.06, -0.125 * k), (0.27 * k, 0.015, 0.05 * k), EYEW, (0, 0, 0), 0.008), Mo["grin"])
    for i in range(6):
        x = (-0.15 + i * 0.06) * k; child(box((x, -0.04, -0.19 * k + (0.024 if i % 2 else -0.024) * k), (0.085 * k, 0.015, 0.036 * k), INK, (0, D2R(-38 if i % 2 == 0 else 38), 0)), Mo["ouch"])
    return g, parts
def face(parts, eyes, mouth): face_track(parts, "eyes", eyes); face_track(parts, "mouth", mouth)
rng = random.Random(7)
def text3d(body, size, mat, loc, parent=None):
    cu = bpy.data.curves.new("t", "FONT"); cu.body = body; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.offset = size * 0.02; cu.extrude = 0.008
    o = bpy.data.objects.new("t", cu); link(o); cu.materials.append(mat); o.location = loc; o.rotation_euler = (D2R(90), 0, 0)
    if parent: child(o, parent)
    return o

# ------------------------------------------------ extra materials
def mat_(n, c, rough=0.3, metal=0.0, emit=0.08): return pbr(n, c, rough, metal, emit)
BLUE = noise_bump(mat_("carblue", (0.006, 0.20, 0.95), 0.16, 0.45, 0.14), 180.0, 0.05)
REDCAR = noise_bump(mat_("carred", (0.90, 0.015, 0.01), 0.16, 0.4, 0.14), 180.0, 0.05)
GRNCAR = noise_bump(mat_("cargreen", (0.01, 0.55, 0.06), 0.16, 0.4, 0.12), 180.0, 0.05)
BROWN = noise_bump(mat_("carbrown", (0.33, 0.13, 0.025), 0.3, 0.55, 0.08), 60.0, 0.12)
PUMPR = noise_bump(mat_("pumpred", (0.80, 0.01, 0.01), 0.22, 0.3, 0.10), 150.0, 0.06)
PUMPY = mat_("pumpyel", (1.0, 0.58, 0.0), 0.25, 0.1, 0.28)
WINDOW = mat_("window", (0.010, 0.035, 0.10), 0.06, 0.6, 0.02)
TYRE = noise_bump(mat_("tyre", (0.012, 0.012, 0.015), 0.75, 0.0, 0.0), 40.0, 0.3)
HUB = mat_("hub", (0.75, 0.78, 0.85), 0.2, 1.0, 0.08)
CHROME = mat_("chrome", (0.82, 0.84, 0.90), 0.14, 1.0, 0.06)
TAIL = mat_("tail", (1.0, 0.03, 0.01), 0.2, 0.0, 0.7)
CAPY = mat_("capyel", (1.0, 0.80, 0.0), 0.2, 0.2, 0.55)
HOSE = mat_("hose", (0.012, 0.014, 0.022), 0.32, 0.2, 0.03)
NOZ = mat_("nozzle", (0.05, 0.85, 0.20), 0.2, 0.3, 0.35)
WHITEP = mat_("whitep", (0.92, 0.94, 1.0), 0.35, 0.0, 0.38)
PINKM = mat_("pinkm", (1.0, 0.12, 0.30), 0.5, 0.0, 0.3)
WOOD = noise_bump(mat_("wood", (0.20, 0.06, 0.015), 0.35, 0.1, 0.10), 8.0, 0.35)
LEATHER = noise_bump(mat_("leather", (0.035, 0.030, 0.055), 0.45, 0.0, 0.05), 90.0, 0.5)
DIAL = mat_("dial", (1.0, 0.93, 0.76), 0.45, 0.0, 0.42)
ARR = mat_("arry", (1.0, 0.72, 0.0), 0.22, 0.1, 0.75)
DKTXT = emat((0.01, 0.01, 0.015), 1.0, "dktxt"); REDG = emat((1.0, 0.02, 0.01), 2.2, "redg"); SUN = emat((1.0, 0.75, 0.15), 1.6, "sun")

def group(name, loc=(0, 0, 0), parent=None):
    g = empty(name, loc)
    if parent: child(g, parent)
    return g

# ------------------------------------------------ the hero: a chunky car seen from behind, face on the rear
def eyeballs(parts, k):
    for sx in (-1, 1):
        for st in ("happy", "x", "strain"): child(sph((sx * 0.165 * k, 0.055 * k, 0.07 * k), 0.145 * k, EYEW, (1, 0.45, 1.12)), parts["eyes"][st])
def make_car(name, paint, side=-1, boxy=False, face_=True):
    """local: ground z=0, centred; rear (with the face) looks at -y. side=-1: gas cap on screen-left."""
    global SKIN_H
    g = group(name)
    for sx in (-1, 1):
        for y in (-0.22, 0.55):
            child(cyl((sx * 0.57, y, 0.17), 0.17, 0.22, TYRE, 36, (0, D2R(90), 0)), g)
            child(cyl((sx * 0.69, y, 0.17), 0.085, 0.02, HUB, 24, (0, D2R(90), 0)), g)
    child(box((0, 0.18, 0.43), (1.30, 1.25, 0.44), paint, (0, 0, 0), 0.07 if boxy else 0.17), g)
    child(box((0, 0.06, 0.89), (0.96, 0.70, 0.54), paint, (0, 0, 0), 0.06 if boxy else 0.22), g)
    child(box((0, -0.295, 0.90), (0.82, 0.03, 0.40), WINDOW, (0, 0, 0), 0.04 if boxy else 0.10), g)
    child(box((0, -0.45, 0.235), (1.36, 0.14, 0.12), CHROME, (0, 0, 0), 0.045), g)
    for sx in (-1, 1):
        child(box((sx * 0.53, -0.455, 0.47), (0.17, 0.05, 0.13), TAIL, (0, 0, 0), 0.02), g)
    child(box((0.46, -0.50, 0.235), (0.17, 0.02, 0.07), PAPER, (0, 0, 0), 0.008), g)
    car = {"g": g}
    if face_:
        keep = SKIN_H; SKIN_H = paint
        fg, parts = make_face(g, name + "_f", -0.47, 1.28); fg.location = (0, -0.47, 0.82); car["parts"] = parts; eyeballs(parts, 1.28)
        SKIN_H = keep
    # gas cap on the rear shoulder: dark filler hole + hinged yellow lid
    cap = group(name + "_cap", (side * 0.55, -0.40, 0.675), g); cap.rotation_euler = (D2R(48), 0, 0)
    child(cyl((0, 0, 0), 0.150, 0.03, CHROME, 36), cap); child(cyl((0, 0, 0.012), 0.112, 0.03, INK, 36), cap)
    hinge = group(name + "_hinge", (0, 0.145, 0.045), cap)
    child(cyl((0, -0.145, 0), 0.148, 0.04, CAPY, 36), hinge)
    child(cyl((0, -0.145, 0.024), 0.055, 0.012, INK, 24), hinge)
    car["hinge"] = hinge; car["cap"] = cap; car["side"] = side
    return car
def open_cap(car, t):
    h = car["hinge"]; f = max(2, fr(t))
    for ff, a in ((1, 0), (f - 1, 0), (f + 3, 135), (f + 6, 112)):
        h.rotation_euler = (D2R(a), 0, 0); h.keyframe_insert("rotation_euler", frame=max(1, ff))

# ------------------------------------------------ the pump with a face
def make_pump(name, face_=True):
    global SKIN_H
    g = group(name)
    child(box((0, 0, 0.06), (0.66, 0.52, 0.12), CHROME, (0, 0, 0), 0.03), g)
    child(box((0, 0, 0.83), (0.52, 0.40, 1.46), PUMPR, (0, 0, 0), 0.11), g)
    child(box((0, 0, 1.68), (0.60, 0.46, 0.25), PUMPY, (0, 0, 0), 0.07), g)
    child(text3d("GAS", 0.155, DKTXT, (0, -0.245, 1.675)), g)
    child(box((0, -0.20, 1.17), (0.42, 0.03, 0.54), WHITEP, (0, 0, 0), 0.05), g)
    child(box((0, -0.21, 0.55), (0.34, 0.02, 0.30), CHROME, (0, 0, 0), 0.03), g)
    pump = {"g": g}
    if face_:
        keep = SKIN_H; SKIN_H = PUMPR
        fg, parts = make_face(g, name + "_f", -0.25, 0.80); fg.location = (0, -0.25, 1.17); pump["parts"] = parts; eyeballs(parts, 0.80)
        SKIN_H = keep
    return pump

# ------------------------------------------------ hose (a chain of beads on a bezier) and nozzle
def make_hose(name, n=84, r=0.047):
    return [sph((0, 0, -50), r, HOSE, (1, 1, 1), 12, 8) for _ in range(n)]
def bez(p0, p1, p2, p3, u):
    a, b, c, d = (1 - u) ** 3, 3 * u * (1 - u) ** 2, 3 * u * u * (1 - u), u ** 3
    return tuple(a * p0[i] + b * p1[i] + c * p2[i] + d * p3[i] for i in range(3))
def set_hose(h, f, p0, p1, p2, p3, thin=1.0):
    n = len(h)
    for i, o in enumerate(h):
        o.location = bez(p0, p1, p2, p3, i / (n - 1)); o.keyframe_insert("location", frame=f)
        o.scale = (thin,) * 3; o.keyframe_insert("scale", frame=f)
def make_nozzle(name):
    """local: spout points to -x, hose joins at +x"""
    g = group(name)
    child(box((0.0, 0, 0.0), (0.24, 0.13, 0.13), NOZ, (0, 0, 0), 0.035), g)
    child(cyl((-0.20, 0, 0.012), 0.033, 0.22, CHROME, 20, (0, D2R(90), 0)), g)
    child(box((0.03, 0, -0.115), (0.19, 0.05, 0.03), NOZ, (0, 0, 0), 0.012), g)
    child(box((0.11, 0, -0.065), (0.035, 0.05, 0.11), NOZ, (0, 0, 0), 0.012), g)
    child(box((0.135, 0, 0.0), (0.06, 0.105, 0.105), HOSE, (0, 0, 0), 0.02), g)
    return g
def noz_dir(th): return (math.cos(th), 0.0, -math.sin(th))
def noz_from_tip(tip, th):
    d = noz_dir(th); return (tip[0] + 0.31 * d[0], tip[1], tip[2] + 0.31 * d[2])
def noz_tail(pos, th):
    d = noz_dir(th); return (pos[0] + 0.16 * d[0], pos[1], pos[2] + 0.16 * d[2])
def rig(noz, hose, outlet, pose_fn, t0, t1):
    """pose_fn(t) -> (tip, theta, lift, thin): keys nozzle and hose for every frame of the window"""
    for f in range(max(1, fr(t0)), min(N, fr(t1)) + 1):
        t = (f - 1) / FPS; tip, th, lift, thin = pose_fn(t); pos = noz_from_tip(tip, th)
        noz.location = pos; noz.rotation_euler = (0, th, 0); noz.keyframe_insert("location", frame=f); noz.keyframe_insert("rotation_euler", frame=f)
        tail = noz_tail(pos, th)
        c1 = (outlet[0] + 0.45, outlet[1] - 0.30, outlet[2] + lift); c2 = (tail[0] + 0.42, tail[1], tail[2] + max(0.05, lift * 0.55))
        set_hose(hose, f, outlet, c1, c2, tail, thin)

def move(o, t0, t1, fn):
    """fn(t) -> (loc, rot, scale)"""
    for f in range(max(1, fr(t0)), min(N, fr(t1)) + 1):
        loc, rot, sc = fn((f - 1) / FPS); o.location = loc; o.rotation_euler = rot; o.scale = sc
        for p in ("location", "rotation_euler", "scale"): o.keyframe_insert(p, frame=f)
def squashk(t, t_hit, amp=0.16):
    u = t - t_hit
    return 0.0 if u < 0 else amp * math.exp(-u * 7.0) * math.cos(u * 24.0)
def stars_at(loc, times, rad=0.24, name="st"):
    g = sparkle(loc[0], loc[1], loc[2], 9, rad, rad * 0.55, ARROW, name)
    keys = {1: 0.001}
    for t in times:
        f = max(1, fr(t))
        if f > 1: keys[f - 1] = 0.001
        for ff, v in ((f, 0.6), (f + 3, 1.2), (f + 9, 1.35), (f + 10, 0.001)): keys[ff] = v
    for f in sorted(keys): g.scale = (keys[f],) * 3; g.keyframe_insert("scale", frame=f)
    return g

# ------------------------------------------------ the arrow, a little yellow guy
def big_arrow(name, mat=ARR, face_=True):
    """points to -x (left), centred; about 1.0 wide, 0.7 tall"""
    g = group(name)
    pts = [(-0.52, 0.0), (-0.06, -0.38), (-0.06, -0.19), (0.45, -0.19), (0.45, 0.19), (-0.06, 0.19), (-0.06, 0.38)]
    child(slab(name + "_s", pts, -0.09, 0.09, mat, (0, 0, 0), 0.035), g)
    a = {"g": g}
    if face_:
        global SKIN_H
        keep = SKIN_H; SKIN_H = mat
        fg, parts = make_face(g, name + "_f", -0.115, 0.74); fg.location = (0.02, -0.115, 0.02); a["parts"] = parts; eyeballs(parts, 0.74)
        SKIN_H = keep
    return a

# ------------------------------------------------ sets and lights
X = {n: 40.0 * i for i, n in enumerate(("A", "B", "C", "D", "E", "F", "G", "H", "I"))}
for x0 in X.values():
    lamp((x0 - 1.9, -2.6, 2.9), 80, (1.0, 0.93, 0.82), 2.0, (D2R(52), 0, D2R(-36))); lamp((x0 + 2.0, -2.0, 1.6), 45, (0.80, 0.9, 1.0), 2.0, (D2R(74), 0, D2R(46)))
    lamp((x0 + 0.3, 1.6, 3.2), 70, (1.0, 0.85, 0.7), 1.4, (D2R(-45), 0, 0))
def stage(x0, top, bottom, f1, f2):
    gradient(x0, bottom, top, 3.0); checker_floor(x0, f1, f2, 2.2)
stage(X["A"], (0.30, 0.01, 0.16), (1.0, 0.42, 0.0), (0.0, 0.20, 0.24), (0.02, 0.55, 0.55))       # sunset forecourt
stage(X["C"], (0.0, 0.10, 0.02), (0.30, 0.90, 0.05), (0.30, 0.02, 0.40), (0.62, 0.12, 0.72))       # green
stage(X["D"], (0.0, 0.06, 0.45), (0.05, 0.62, 1.0), (0.05, 0.28, 0.02), (0.30, 0.66, 0.05))        # blue sky, grass
stage(X["E"], (0.20, 0.0, 0.20), (1.0, 0.10, 0.50), (0.85, 0.45, 0.0), (1.0, 0.75, 0.10))          # pink
stage(X["F"], (0.0, 0.10, 0.16), (0.0, 0.66, 0.70), (0.55, 0.08, 0.0), (0.95, 0.35, 0.03))         # retro teal
stage(X["G"], (0.12, 0.0, 0.01), (0.95, 0.03, 0.05), (0.10, 0.01, 0.05), (0.32, 0.02, 0.14))       # red
stage(X["H"], (0.03, 0.0, 0.18), (0.45, 0.05, 0.90), (0.0, 0.25, 0.30), (0.10, 0.60, 0.62))        # violet
stage(X["I"], (0.02, 0.01, 0.30), (0.02, 0.45, 0.95), (0.80, 0.35, 0.0), (1.0, 0.68, 0.05))        # deep blue
def bg_dots(x0, mat, seed, n=16):
    r = random.Random(seed)
    for i in range(n): sph((x0 + r.uniform(-2.4, 2.4), 3.0, r.uniform(0.6, 4.2)), r.uniform(0.03, 0.08), mat, (1, 0.2, 1), 10, 6)
def skyline(x0, col, seed):
    r = random.Random(seed); m = mat_("sky%d" % seed, col, 0.8, 0.0, 0.25)
    for i in range(9):
        h = r.uniform(0.5, 1.4); box((x0 - 2.2 + i * 0.55, 2.9, h / 2), (0.45, 0.1, h), m, (0, 0, 0), 0.04)
skyline(X["A"], (0.22, 0.01, 0.10), 3); skyline(X["D"], (0.0, 0.10, 0.30), 5)
bg_dots(X["C"], WHITE_E, 11); bg_dots(X["E"], WHITE_E, 12); bg_dots(X["H"], ARROW, 13); bg_dots(X["I"], WHITE_E, 14)

# ================= set A: the wrong side (S1, S1b) and the loop (S8b)
XA = X["A"]; F0 = os.environ.get("F0", "a")
carA = make_car("carA", BLUE, -1); carA_x = XA - 0.22
pumpA = make_pump("pumpA"); pumpA["g"].location = (XA + 0.74, 0.55, 0.0)
OUT = (XA + 0.50, 0.40, 0.62)
nozA = make_nozzle("nozA"); hoseA = make_hose("hA")
CAPW = (carA_x - 0.55, -0.40, 0.69)                              # the gas cap in the world
SHORT = (CAPW[0] + 0.34, -0.55, CAPW[2] + 0.56)                  # where the hose runs out: clearly short of the cap
TH_S = D2R(-42)
FACE = (carA_x + 0.27, -0.70, 0.90)                              # where the snapping nozzle smacks the car
PUMPHIT = (XA + 0.66, 0.14, 1.20)
def mix(a, b, u): return tuple(a[i] + (b[i] - a[i]) * u for i in range(3))
def strain_tip(t, amp=1.0):
    return (SHORT[0] + 0.040 * amp * math.sin(t * 34.0), SHORT[1], SHORT[2] + 0.030 * amp * math.sin(t * 27.0 + 1.0))
def poseA(t):
    """(tip, angle, hose arch, hose thickness)"""
    hit = (FACE, D2R(6), 0.55, 1.02)
    if t < CUT["S2"]:
        if t < 0.09: return hit
        if t < 0.34:                                           # recoils off the face
            u = seg(t, 0.09, 0.34)
            return (mix(FACE, SHORT, u), D2R(6) * (1 - u) + TH_S * u, 0.55 + 0.45 * u, 1.02 - 0.30 * u)
        if t < SNAP1 - 0.14:                                   # strains toward the cap and cannot reach
            u = seg(t, 0.34, SNAP1 - 0.14)
            return (strain_tip(t), TH_S, 1.0, 0.72 - 0.10 * u)
        if t < SNAP1:                                          # snaps back into the pump
            u = (t - (SNAP1 - 0.14)) / 0.14
            return (mix(SHORT, PUMPHIT, u), TH_S + D2R(60) * u, 0.95 - 0.45 * u, 0.66 + 0.40 * u)
        if t < CUT["S1b"] + 0.10:                              # flops down by the pump
            u = seg(t, SNAP1, SNAP1 + 0.45)
            return (mix(PUMPHIT, (XA + 0.42, -0.20, 0.92), u), D2R(18) - D2R(40) * u + D2R(14) * math.sin((t - SNAP1) * 14) * math.exp(-(t - SNAP1) * 3), 0.55, 1.05)
        if t < SNAP2 - 0.14:                                   # second try
            u = seg(t, CUT["S1b"] + 0.10, CUT["S1b"] + 0.80)
            tip = mix((XA + 0.42, -0.20, 0.92), strain_tip(t, 1.4 * u), u)
            return (tip, TH_S * u + D2R(-22) * (1 - u), 0.55 + 0.45 * u, 1.05 - 0.45 * u)
        if t < SNAP2:                                          # snaps into the car's face
            u = (t - (SNAP2 - 0.14)) / 0.14
            return (mix(SHORT, FACE, u), TH_S + D2R(48) * u, 0.95 - 0.40 * u, 0.60 + 0.45 * u)
        u = seg(t, SNAP2 + 0.15, SNAP2 + 0.60)
        return (mix(FACE, (FACE[0] + 0.30, -0.70, 0.45), u), D2R(6) - D2R(35) * u, 0.55, 1.0)
    d = END_T - t                                              # the loop: stretch, then smack him again on the last frame
    if d < 0.16:
        u = 1.0 - max(0.0, d - 0.03) / 0.13
        return (mix(SHORT, FACE, u), TH_S * (1 - u) + D2R(6) * u, 1.0 - 0.45 * u, 0.62 + 0.40 * u)
    u = 1.0 - seg(d, 0.16, 0.85)
    return (mix((XA + 0.45, -0.20, 0.95), strain_tip(t), u), TH_S * u + D2R(-20) * (1 - u), 0.60 + 0.40 * u, 1.0 - 0.38 * u)
rig(nozA, hoseA, OUT, poseA, 0.0, CUT["S2"])
rig(nozA, hoseA, OUT, poseA, CUT["S8b"], END_T)
def carA_fn(t):
    lean = 0.0; dx = 0.0; k = 0.0
    if t < CUT["S2"]:
        k = squashk(t, 0.0, 0.18) + squashk(t, SNAP2, 0.20)
        if 0.34 < t < SNAP1 - 0.14: lean = -D2R(2.5) - D2R(1.0) * math.sin(t * 34.0); dx = 0.010 * math.sin(t * 40)
        elif SNAP1 < t < CUT["S1b"]: lean = D2R(3) * math.exp(-(t - SNAP1) * 4) * math.sin((t - SNAP1) * 16)
        elif CUT["S1b"] + 0.55 < t < SNAP2 - 0.14: u = seg(t, CUT["S1b"] + 0.55, CUT["S1b"] + 0.85); lean = -u * (D2R(2.5) + D2R(1.0) * math.sin(t * 34.0)); dx = u * 0.008 * math.sin(t * 40)
    else:
        k = 0.18 * seg(t, END_T - 0.09, END_T)
    return ((carA_x + dx, 0.0, 0.0), (0, lean, 0), (1 + k * 0.7, 1.0, 1 - k))
move(carA["g"], 0.0, CUT["S2"], carA_fn); move(carA["g"], CUT["S8b"], END_T, carA_fn)
def pumpA_fn(t):
    k = squashk(t, SNAP1, 0.22); tl = D2R(5) * math.exp(-max(0, t - SNAP1) * 4) * math.sin(max(0, t - SNAP1) * 18) if t < CUT["S2"] else 0.0
    return ((XA + 0.74, 0.55, 0.0), (0, tl, 0), (1 + k * 0.6, 1.0, 1 - k))
move(pumpA["g"], 0.0, CUT["S2"], pumpA_fn); move(pumpA["g"], CUT["S8b"], END_T, pumpA_fn)
face(carA["parts"], [(0.0, "x"), (0.30, "strain"), (SNAP1, "open"), (SNAP1 + 0.28, "sad"), (CUT["S1b"] + 0.35, "strain"), (SNAP2, "x"), (CUT["S8b"], "open"), (END_T - 0.55, "strain"), (END_T - 0.04, "x")],
     [(0.0, "open"), (0.30, "ouch"), (SNAP1, "open"), (SNAP1 + 0.28, "frown"), (CUT["S1b"] + 0.35, "ouch"), (SNAP2, "open"), (CUT["S8b"], "frown"), (END_T - 0.55, "ouch"), (END_T - 0.04, "open")])
face(pumpA["parts"], [(0.0, "strain"), (SNAP1, "x"), (SNAP1 + 0.35, "mad"), (CUT["S1b"] + 0.35, "strain"), (SNAP2, "open"), (CUT["S8b"], "strain")],
     [(0.0, "flat"), (SNAP1, "ouch"), (SNAP1 + 0.35, "frown"), (CUT["S1b"] + 0.35, "flat"), (SNAP2, "open"), (CUT["S8b"], "flat")])
stars_at((PUMPHIT[0], -0.55, PUMPHIT[2]), [SNAP1], 0.30, "stA1")
stars_at((FACE[0] - 0.05, -0.92, FACE[2]), [0.0, SNAP2, END_T - 0.04], 0.36, "stA2")
# ================= set B: the dashboard (S2)
XB = X["B"]
gradient(XB, (0.45, 0.02, 0.42), (0.05, 0.0, 0.14), 3.0)
box((XB, 0.55, 0.20), (3.6, 0.3, 1.15), LEATHER, (0, 0, 0), 0.14)
box((XB, 0.34, 1.05), (2.05, 0.10, 1.85), WOOD, (0, 0, 0), 0.30)
cyl((XB, 0.24, 1.08), 0.82, 0.08, CHROME, 72, (D2R(90), 0, 0))
cyl((XB, 0.19, 1.08), 0.75, 0.08, DIAL, 72, (D2R(90), 0, 0))
for i in range(13):
    a = D2R(160 - i * (140 / 12)); big = i % 3 == 0
    box((XB + 0.62 * math.cos(a), 0.14, 1.08 + 0.62 * math.sin(a)), (0.11 if big else 0.07, 0.01, 0.030 if big else 0.018), INK, (0, -a, 0))
text3d("E", 0.20, RTXT, (XB - 0.47, 0.13, 1.33)); text3d("F", 0.20, DKTXT, (XB + 0.47, 0.13, 1.33))
needle = group("needle", (XB, 0.11, 1.08))
child(box((0.27, 0, 0), (0.55, 0.012, 0.035), RED, (0, 0, 0), 0.004), needle); child(cyl((0, 0, 0), 0.06, 0.03, INK, 28, (D2R(90), 0, 0)), needle)
for f in range(max(1, fr(CUT["S2"])), fr(CUT["S2b"]) + 1):
    t = (f - 1) / FPS; needle.rotation_euler = (0, -D2R(146 + 4 * math.sin(t * 19)), 0); needle.keyframe_insert("rotation_euler", frame=f)
def pump_icon(name, mat, k=1.0, screen=DIAL):
    """the dashboard pump symbol: body, window, and the hose on its RIGHT"""
    g = group(name)
    child(box((0, 0, 0), (0.22 * k, 0.04, 0.34 * k), mat, (0, 0, 0), 0.03 * k), g)
    child(box((0, -0.025, 0.075 * k), (0.15 * k, 0.012, 0.10 * k), screen, (0, 0, 0), 0.01 * k), g)
    child(box((0, 0, -0.19 * k), (0.28 * k, 0.04, 0.045 * k), mat, (0, 0, 0), 0.01 * k), g)
    pts = [(0.11, -0.07), (0.19, -0.08), (0.20, 0.07), (0.205, 0.12), (0.17, 0.17), (0.12, 0.19)]
    for (ax, az), (bx, bz) in zip(pts, pts[1:]):
        for j in range(7):
            u = j / 6; child(sph(((ax + (bx - ax) * u) * k, 0, (az + (bz - az) * u) * k), 0.022 * k, mat, (1, 1, 1), 10, 6), g)
    return g
icon = pump_icon("icB", INK, 1.05); icon.location = (XB + 0.10, 0.11, 0.72)
# the tiny arrow grows into a little guy pointing left
tiny = big_arrow("arB", ARR, True)
def tiny_fn(t):
    u = seg(t, t_arrow, t_arrow + 0.30); over = 1.0 + 0.22 * math.sin(min(1, u) * math.pi)
    k = (0.19 + 0.66 * u) * over
    bob = 0.05 * math.sin((t - t_arrow) * 11.0) * u
    return ((XB - 0.19 - 0.20 * u - abs(bob), 0.08 - 0.45 * u, 0.72 + 0.04 * u), (0, 0, 0), (k, k, k))
move(tiny["g"], CUT["S2"], CUT["S2b"], tiny_fn)
face(tiny["parts"], [(0.0, "open"), (t_arrow + 0.45, "smug")], [(0.0, "flat"), (t_arrow, "open"), (t_arrow + 0.45, "grin")])
burstB = stars_at((XB - 0.42, -0.55, 0.78), [t_arrow + 0.06], 0.36, "stB")

# ================= set C: the arrow flies to the cap and it pops open (S2b)
XC = X["C"]
carC = make_car("carC", BLUE, -1); carC["g"].location = (XC + 0.12, 0, 0)
arC = big_arrow("arC", ARR, False)
capC = (XC + 0.12 - 0.55, -0.40, 0.69)
def arC_fn(t):
    u = seg(t, CUT["S2b"] + 0.02, t_open)
    p = mix((XC - 0.50, -0.80, 1.78), (XC - 0.49, -0.80, 1.17), u)
    bob = 0.07 * abs(math.sin((t - t_open) * 11.0)) if t > t_open else 0.0
    return ((p[0] - bob * 0.3, p[1], p[2] + bob), (0, D2R(-68), 0), (0.52, 0.52, 0.52))
move(arC["g"], CUT["S2b"], CUT["S3"], arC_fn)
open_cap(carC, t_open)
def carC_fn(t):
    k = squashk(t, t_open, 0.14); hop = max(0.0, math.sin((t - t_open) * 9.0)) * 0.12 if t > t_open + 0.15 else 0.0
    return ((XC + 0.12, 0, hop), (0, 0, 0), (1 + k * 0.6, 1, 1 - k))
move(carC["g"], CUT["S2b"], CUT["S3"], carC_fn)
face(carC["parts"], [(0.0, "sad"), (t_open - 0.15, "open"), (t_open + 0.35, "happy")], [(0.0, "frown"), (t_open - 0.15, "open"), (t_open + 0.35, "grin")])
stars_at((capC[0], -0.78, capC[2] + 0.06), [t_open], 0.34, "stC")
ringC = group("ringC", (capC[0], -0.60, capC[2] + 0.02)); child(torus((0, 0, 0), 0.215, 0.028, ARROW, (D2R(90), 0, 0)), ringC)
for f in range(max(1, fr(CUT["S2b"])), fr(CUT["S3"]) + 1):
    t = (f - 1) / FPS; k = 0.001 if t < t_open else 1.0 + 0.22 * abs(math.sin((t - t_open) * 10.0)); ringC.scale = (k,) * 3; ringC.keyframe_insert("scale", frame=f)

# ================= set D: around the pump and CLICK (S3, S3b)
XD = X["D"]
pumpD = make_pump("pumpD"); pumpD["g"].location = (XD, 0.25, 0.0)
carD = make_car("carD", BLUE, -1); open_cap(carD, CUT["S3"] - 0.3)
PARK = (XD + 1.12, 0.0, 0.0)
def drive(t):
    u = seg(t, CUT["S3"] + 0.05, CUT["S3b"] - 0.02)
    x = (XD - 1.00) + (PARK[0] - (XD - 1.00)) * u
    y = -0.15 - 0.45 * math.sin(u * math.pi) + 0.15 * u
    z_ = 1.65 * math.sin(u * math.pi)
    yaw = D2R(-360) * u; roll = D2R(14) * math.sin(u * math.pi * 2)
    k = squashk(t, CUT["S3b"] - 0.02, 0.20) + squashk(t, t_in, 0.14)
    happy = max(0.0, math.sin((t - t_in) * 10.0)) * 0.10 if t > t_in + 0.2 else 0.0
    return ((x, y, z_ + happy), (0, roll, yaw), (1 + k * 0.6, 1, 1 - k))
move(carD["g"], CUT["S3"], CUT["S4"], drive)
face(carD["parts"], [(0.0, "mad"), (CUT["S3b"] - 0.1, "open"), (t_in, "happy")], [(0.0, "grin"), (CUT["S3b"] - 0.1, "open"), (t_in, "grin")])
face(pumpD["parts"], [(0.0, "open"), (t_in, "happy")], [(0.0, "open"), (CUT["S3b"], "smile"), (t_in, "grin")])
CAPD = (PARK[0] - 0.55, -0.40, 0.69)
nozD = make_nozzle("nozD"); hoseD = make_hose("hD", 70)
def poseD(t):
    u = seg(t, t_in - 0.42, t_in)
    rest = (XD + 0.34, -0.42, 1.30); seat = (CAPD[0] + 0.035, CAPD[1] - 0.06, CAPD[2] + 0.075)
    th = D2R(0) * (1 - u) + D2R(-50) * u
    tip = mix(rest, seat, u)
    # the spout points down-right into the cap, so this nozzle is mirrored: aim its spout at +x
    return (tip, D2R(180) - th if False else D2R(180) + D2R(50) * u, 0.45 - 0.15 * u, 1.0)
rig(nozD, hoseD, (XD + 0.27, 0.05, 0.62), lambda t: poseD(t), CUT["S3"], CUT["S4"])
stars_at((CAPD[0], -0.82, CAPD[2] + 0.10), [t_in], 0.30, "stD")

# ================= set E: left or right (S4)
XE = X["E"]
carL = make_car("carL", REDCAR, -1); carR = make_car("carR", GRNCAR, 1)
arL = big_arrow("arL", ARR, False); arR = big_arrow("arR", ARR, False)
open_cap(carL, t_left - 0.05); open_cap(carR, t_right - 0.05)
def two(t, x, t_hit):
    k = squashk(t, t_hit, 0.18); hop = max(0.0, math.sin((t - t_hit) * 10.0)) * 0.14 * math.exp(-(t - t_hit) * 1.5) if t > t_hit else 0.02 * abs(math.sin(t * 7))
    return ((XE + x, 0, hop), (0, 0, 0), (0.76 * (1 + k * 0.6), 0.76, 0.76 * (1 - k)))
move(carL["g"], CUT["S4"], CUT["S5"], lambda t: two(t, -0.55, t_left)); move(carR["g"], CUT["S4"], CUT["S5"], lambda t: two(t, 0.55, t_right))
def arrowE(t, x, t_hit, flip):
    p = 1.0 + 0.45 * max(0.0, math.sin(min(max((t - t_hit) / 0.35, 0.0), 1.0) * math.pi))
    nud = (-0.05 if not flip else 0.05) * abs(math.sin(t * 8.0))
    return ((XE + x + nud, -0.15, 1.19), (0, D2R(180) if flip else 0, 0), (0.54 * p, 0.54, 0.54 * p))
move(arL["g"], CUT["S4"], CUT["S5"], lambda t: arrowE(t, -0.53, t_left, False)); move(arR["g"], CUT["S4"], CUT["S5"], lambda t: arrowE(t, 0.53, t_right, True))
face(carL["parts"], [(0.0, "open"), (t_left, "happy")], [(0.0, "smile"), (t_left, "grin")])
face(carR["parts"], [(0.0, "open"), (t_right, "happy")], [(0.0, "smile"), (t_right, "grin")])

# ================= set F: the old car with a moustache gets its arrow (S5)
XF = X["F"]
carF = make_car("carF", BROWN, -1, True)
for sx in (-1, 1):                                                    # moustache
    for i in range(7):
        u = i / 6; child(sph((sx * (0.03 + 0.26 * u), -0.535, 0.585 - 0.07 * math.sin(u * 2.6) + 0.05 * u * u), 0.055 - 0.032 * u, CHROME, (1.25, 0.5, 0.9), 12, 8), carF["g"])
sun = cyl((XF + 0.75, 2.6, 2.0), 0.55, 0.02, SUN, 48, (D2R(90), 0, 0))
for i in range(4): box((XF + 0.75, 2.55, 1.72 + i * 0.13), (1.3, 0.02, 0.035), mat_("bar%d" % i, (0.0, 0.50, 0.56), 0.8, 0.0, 0.6))
t_drop = max(t_nineteen, CUT["S5"] + 0.45)
q1 = text3d("?", 0.55, WTXT, (XF - 0.62, -0.5, 1.45)); q2 = text3d("?", 0.55, WTXT, (XF + 0.62, -0.5, 1.45))
for i, q in enumerate((q1, q2)):
    for f in range(max(1, fr(CUT["S5"])), fr(CUT["S6"]) + 1):
        t = (f - 1) / FPS; k = 1.0 if t < t_drop else 0.001
        q.location = (XF + (-0.62 if i == 0 else 0.62), -0.5, 1.42 + 0.10 * math.sin(t * 9 + i * 2.5)); q.scale = (k,) * 3; q.keyframe_insert("location", frame=f); q.keyframe_insert("scale", frame=f)
arF = big_arrow("arF", ARR, True)
def arF_fn(t):
    u = max(0.0, min(1.0, (t - (t_drop - 0.22)) / 0.22)); z_ = 3.4 - (3.4 - 1.42) * u * u
    k = squashk(t, t_drop, 0.22)
    s_ = 0.001 if t < t_drop - 0.22 else 0.62
    return ((XF, -0.1, z_ - k * 0.3), (0, 0, 0), (s_ * (1 + k), s_, s_ * (1 - k)))
move(arF["g"], CUT["S5"], CUT["S6"], arF_fn)
face(arF["parts"], [(0.0, "smug")], [(0.0, "grin")])
open_cap(carF, t_drop + 0.25)
def carF_fn(t):
    k = squashk(t, t_drop, 0.22)
    return ((XF, 0, 0.012 * abs(math.sin(t * 9))), (0, 0, 0), (1 + k * 0.6, 1, 1 - k))
move(carF["g"], CUT["S5"], CUT["S6"], carF_fn)
face(carF["parts"], [(0.0, "sad"), (t_drop, "x"), (t_drop + 0.35, "happy")], [(0.0, "flat"), (t_drop, "open"), (t_drop + 0.35, "grin")])
stars_at((XF, -0.6, 1.30), [t_drop], 0.55, "stF")

# ================= set G: the hose picture is a trickster (S6, S6b)
XG = X["G"]
keep = SKIN_H; SKIN_H = LEATHER
ic = group("icG", (XG + 0.10, 0.0, 0.95))
child(box((0, 0, 0), (0.80, 0.22, 1.24), LEATHER, (0, 0, 0), 0.10), ic)
child(box((0, -0.12, 0.20), (0.62, 0.03, 0.60), WHITEP, (0, 0, 0), 0.05), ic)
child(box((0, 0, -0.69), (1.04, 0.30, 0.16), LEATHER, (0, 0, 0), 0.05), ic)
fgG, partsG = make_face(ic, "icG_f", -0.20, 0.95); fgG.location = (0, -0.20, 0.22); eyeballs(partsG, 0.95)
SKIN_H = keep
hoseG = make_hose("hG", 90, 0.062)
cyl((XG, 0.62, 1.05), 1.04, 0.06, CHROME, 80, (D2R(90), 0, 0)); cyl((XG, 0.56, 1.05), 0.96, 0.06, DIAL, 80, (D2R(90), 0, 0))
def ic_fn(t):
    k = squashk(t, t_can + 0.05, 0.16)
    return ((XG + 0.10, 0.0, 0.95 + 0.025 * math.sin(t * 8.0)), (0, D2R(3) * math.sin(t * 6.0), 0), (1 + k * 0.6, 1, 1 - k))
move(ic, CUT["S6"], CUT["S7"], ic_fn)
for f in range(max(1, fr(CUT["S6"])), fr(CUT["S7"]) + 1):
    t = (f - 1) / FPS; w = math.sin(t * 9.0) * (1.0 if t < t_can else 0.25)
    set_hose(hoseG, f, (XG + 0.48, -0.05, 0.55), (XG + 1.02 + 0.10 * w, -0.2, 0.40), (XG + 0.98 - 0.12 * w, -0.2, 1.70 + 0.08 * w), (XG + 0.46, -0.10, 1.62))
child(box((XG + 0.46, -0.12, 1.62), (0.17, 0.14, 0.14), NOZ, (0, 0, 0), 0.03), group("nozGg"))
arG = big_arrow("arG", ARR, True)
move(arG["g"], CUT["S6"], CUT["S7"], lambda t: ((XG - 0.53 - 0.06 * abs(math.sin(t * 8.0)), -0.35, 0.98), (0, 0, 0), (0.56, 0.56, 0.56)))
face(arG["parts"], [(0.0, "mad"), (t_can, "happy")], [(0.0, "flat"), (t_can, "grin")])
face(partsG, [(0.0, "smug"), (t_can + 0.05, "x")], [(0.0, "grin"), (t_can + 0.05, "ouch")])
cross = group("cross", (XG + 0.84, -0.60, 1.05))
for sg in (-1, 1): child(box((0, 0, 0), (0.74, 0.05, 0.13), REDG, (0, D2R(45 * sg), 0), 0.03), cross)
pop_in(cross, t_can + 0.05, 1.5)
stars_at((XG + 0.62, -0.55, 1.10), [t_can + 0.05], 0.55, "stG")

# ================= set H: he trusted that hose. twice (S7)
XH = X["H"]
carH = make_car("carH", BLUE, -1)
pumpH = make_pump("pumpH"); pumpH["g"].location = (XH + 0.92, 0.85, 0.0)
wrap = group("wrap", (XH - 0.12, 0, 0))
def ring(z_, rx, ry, tx, ty, seed):
    n = 92
    for i in range(n):
        a = 2 * math.pi * i / n
        child(sph((rx * math.cos(a), 0.10 + ry * math.sin(a), z_ + tx * math.cos(a) + ty * math.sin(a)), 0.048, HOSE, (1, 1, 1), 10, 6), wrap)
ring(0.40, 0.73, 0.70, 0.14, 0.03, 1); ring(0.47, 0.71, 0.71, -0.16, 0.0, 2); ring(1.17, 0.52, 0.45, 0.07, 0.02, 3)
nz = make_nozzle("nozH"); nz.location = (XH - 0.02, -0.30, 1.38); nz.rotation_euler = (0, D2R(-70), 0); child(nz, group("nzh"))
def carH_fn(t):
    w = math.sin(t * 13.0) * math.exp(-max(0, t - CUT["S7"]) * 1.2); k = squashk(t, t_twice, 0.18)
    return ((XH - 0.12, 0, 0), (0, D2R(4) * w, 0), (1 + k * 0.6, 1, 1 - k))
move(carH["g"], CUT["S7"], CUT["S8"], carH_fn); move(wrap, CUT["S7"], CUT["S8"], carH_fn)
for f in range(max(1, fr(CUT["S7"])), fr(CUT["S8"]) + 1):
    t = (f - 1) / FPS; w = math.sin(t * 13.0) * math.exp(-max(0, t - CUT["S7"]) * 1.2)
    nz.location = (XH - 0.12 + 0.06 * w, -0.30, 1.40 + 0.02 * abs(w)); nz.rotation_euler = (0, D2R(-70) + D2R(10) * w, 0); nz.keyframe_insert("location", frame=f); nz.keyframe_insert("rotation_euler", frame=f)
face(carH["parts"], [(0.0, "x"), (t_twice - 0.05, "sad")], [(0.0, "ouch"), (t_twice - 0.05, "frown")])
face(pumpH["parts"], [(0.0, "smug")], [(0.0, "flat")])
stars_at((XH - 0.12, -0.75, 1.45), [t_twice], 0.42, "stH")

# ================= set I: so trust the arrow (S8)
XI = X["I"]
carI = make_car("carI", BLUE, -1); carI["g"].location = (XI, 0, 0); open_cap(carI, CUT["S8"] - 0.4)
arI = big_arrow("arI", ARR, True)
def arI_fn(t):
    u = seg(t, CUT["S8"], CUT["S8"] + 0.30)
    return ((XI - 0.02 - 0.08 * abs(math.sin(t * 9.0)), -0.10, 1.62 + 0.55 * (1 - u) + 0.03 * math.sin(t * 11)), (0, 0, 0), (0.66, 0.66, 0.66))
move(arI["g"], CUT["S8"], CUT["S8b"], arI_fn)
move(carI["g"], CUT["S8"], CUT["S8b"], lambda t: ((XI, 0, 0.09 * abs(math.sin((t - CUT["S8"]) * 8.0))), (0, 0, 0), (1, 1, 1)))
face(carI["parts"], [(0.0, "happy")], [(0.0, "grin")])
face(arI["parts"], [(0.0, "happy")], [(0.0, "grin")])

# ------------------------------------------------ cameras
def C(x0, p0, p1, a0, a1, lens=35):
    return (lambda t, u: (tuple(lerp((x0 + p0[0], p0[1], p0[2]), (x0 + p1[0], p1[1], p1[2]), u)), tuple(lerp((x0 + a0[0], a0[1], a0[2]), (x0 + a1[0], a1[1], a1[2]), u))), lens)
A0P = (-0.05, -3.62, 1.68); A0A = (-0.05, 0.0, 0.51)
P1 = tuple(A0A[i] + (A0P[i] - A0A[i]) * 1.035 for i in range(3))        # cancels the assembler's 1.035 drift zoom: last frame = frame 0
SH = {
 "S1":  C(XA, A0P, (A0P[0], A0P[1] + 0.22, A0P[2] - 0.05), A0A, A0A),
 "S1b": C(XA, (-0.60, -3.35, 1.60), (-0.42, -3.10, 1.45), (-0.24, 0.0, 0.70), (-0.22, 0.0, 0.70)),
 "S2":  C(XB, (0.10, -3.55, 1.02), (-0.14, -2.95, 0.90), (0.0, 0.1, 0.80), (-0.16, 0.1, 0.70)),
 "S2b": C(XC, (-0.38, -3.65, 1.74), (-0.26, -3.30, 1.56), (0.02, 0.0, 0.68), (-0.04, 0.0, 0.68)),
 "S3":  C(XD, (-0.05, -5.85, 2.25), (0.25, -5.55, 2.10), (0.0, 0.1, 1.05), (0.18, 0.0, 1.00)),
 "S3b": C(XD, (0.66, -3.85, 1.65), (0.72, -3.55, 1.52), (0.74, 0.0, 0.70), (0.76, 0.0, 0.70)),
 "S4":  C(XE, (0.0, -4.15, 1.55), (0.0, -3.85, 1.48), (0.0, 0.0, 0.55), (0.0, 0.0, 0.56)),
 "S4b": C(XE, (-0.30, -3.95, 1.85), (0.25, -3.80, 1.75), (-0.03, 0.0, 0.62), (0.03, 0.0, 0.62)),
 "S5":  C(XF, (0.35, -3.95, 1.50), (0.10, -3.65, 1.40), (0.0, 0.0, 0.74), (0.0, 0.0, 0.76)),
 "S6":  C(XG, (0.0, -4.30, 1.20), (0.0, -3.95, 1.15), (0.02, 0.0, 0.72), (0.02, 0.0, 0.74)),
 "S6b": C(XG, (0.40, -3.95, 1.25), (0.25, -3.75, 1.22), (0.08, 0.0, 0.76), (0.06, 0.0, 0.76)),
 "S7":  C(XH, (-0.45, -3.90, 1.80), (-0.15, -3.45, 1.55), (-0.02, 0.0, 0.66), (-0.08, 0.0, 0.68)),
 "S8":  C(XI, (0.30, -3.85, 1.35), (0.05, -3.60, 1.30), (0.0, 0.0, 0.80), (0.0, 0.0, 0.82)),
 "S8b": C(XA, (-0.30, -4.10, 2.0), P1, A0A, A0A),
}
def cam_shot(name):
    fn, ln = SH[name]; a, b = SHOT[name]; cd = bpy.data.cameras.new(name); cd.lens = ln
    cam = bpy.data.objects.new(name, cd); link(cam); aim = empty(name + "_aim")
    c = cam.constraints.new("TRACK_TO"); c.target = aim; c.track_axis, c.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"
    for f in range(a, b + 1):
        t = (f - 1) / FPS; u = ease((f - a) / max(b - a, 1)); p, ai = fn(t, u); cam.location = Vector(p); cam.keyframe_insert("location", frame=f); aim.location = Vector(ai); aim.keyframe_insert("location", frame=f)
    m = s.timeline_markers.new(name, frame=a); m.camera = cam
    if s.camera is None: s.camera = cam
    return cam
CAMS = {n: cam_shot(n) for n in ORDER}
# ------------------------------------------------ plates (camera space)
PD = 0.9
def plate(shot, lines, t0, t1, y_frac, mats, max_w=0.74, line_h=0.052, pop=True):
    cam = CAMS[shot]; lens = SH[shot][1]; hh = PD * 18.0 / lens; hw = PD * 10.125 / lens
    a, b = SHOT[shot]; f0 = max(a, fr(t0)); f1 = min(b, fr(t1))
    if f1 <= f0: return
    g = empty("pl_%s_%d" % (shot, f0)); g.parent = cam; g.location = (0, (0.5 - y_frac) * 2 * hh, -PD)
    lh = line_h * 2 * hh; objs = []
    for i, txt in enumerate(lines):
        cu = bpy.data.curves.new("q", "FONT"); cu.body = txt; cu.size = lh; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.offset = lh * 0.018
        ob = bpy.data.objects.new("q", cu); link(ob); cu.materials.append(mats[i]); objs.append(ob)
    bpy.context.view_layer.update(); widest = max(o.dimensions.x for o in objs)
    k = min(1.0, max_w * 2 * hw / max(widest, 1e-6)); step = lh * 1.12 * k
    for i, ob in enumerate(objs):
        ob.data.size = lh * k; ob.data.offset = lh * k * 0.018; ob.parent = g; ob.location = (0, step * ((len(lines) - 1) / 2 - i), 0.001)
    bw = min(widest * k + 0.09 * hw * 2, 0.90 * 2 * hw); bh = step * len(lines) + lh * 0.45 * k
    bg = box((0, 0, -0.004), (bw, bh, 0.002), PLATE); bg.parent = g
    md = bg.modifiers.new("bev", "BEVEL"); md.width = bh * 0.22; md.segments = 4
    keys = [(1, 0.001), (max(1, f0 - 1), 0.001)] + ([(f0, 0.6), (f0 + 3, 1.12), (f0 + 6, 1.0)] if pop and f0 > 1 else [(f0, 1.0)]) + [(f1, 1.0), (f1 + 1, 0.001)]
    seen = {}
    for f, v in keys: seen[f] = v
    for f in sorted(seen): g.scale = (seen[f],) * 3; g.keyframe_insert("scale", frame=f)
Q = ["WHAT DOES THE ARROW ON", "THE FUEL GAUGE MEAN?"]
for _sh in ("S1", "S8b"): plate(_sh, Q, 0.0, END_T, 0.150, [WTXT, YTXT], 0.84, 0.050, pop=False)
plate("S1b", Q, 0.0, CUT["S1b"] + 0.72, 0.150, [WTXT, YTXT], 0.84, 0.050, pop=False)
plate("S1b", ["TOO SHORT!"], CUT["S1b"] + 0.78, END_T, 0.150, [RTXT], 0.68, 0.064)
plate("S2", ["THIS ARROW"], CUT["S2"] + 0.05, END_T, 0.150, [YTXT], 0.70, 0.066)
plate("S2b", ["GAS CAP SIDE!"], t_open, END_T, 0.150, [GTXT], 0.80, 0.066)
plate("S3", ["SWING AROUND"], CUT["S3"] + 0.15, END_T, 0.130, [WTXT], 0.76, 0.056)
plate("S3b", ["CLICK!"], t_in, END_T, 0.135, [GTXT], 0.62, 0.080)
plate("S4", ["MOST NEW CARS"], CUT["S4"] + 0.2, END_T, 0.215, [WTXT], 0.80, 0.058)
plate("S4b", ["LEFT OR RIGHT"], CUT["S4b"], END_T, 0.215, [YTXT], 0.80, 0.058)
plate("S5", ["ABOUT 1990"], t_drop, END_T, 0.165, [YTXT], 0.74, 0.064)
plate("S6", ["THE HOSE?"], CUT["S6"] + 0.2, END_T, 0.150, [WTXT], 0.70, 0.066)
plate("S6b", ["NOT A CLUE"], t_can + 0.05, END_T, 0.160, [RTXT], 0.74, 0.066)
plate("S7", ["TWICE."], t_twice, END_T, 0.160, [RTXT], 0.62, 0.080)
plate("S8", ["TRUST THE ARROW"], CUT["S8"] + 0.1, END_T, 0.150, [GTXT], 0.82, 0.056)
s.frame_start, s.frame_end = 1, N
print("BUILD_DONE", round(time.time() - _T0, 1), "objects", len(bpy.data.objects), flush=True)
if mode == "stills":
    os.makedirs(out, exist_ok=True)
    for f in (int(x) for x in sys.argv[6:]):
        _a = time.time(); s.frame_set(f); s.render.filepath = f"{out}/s_{f:04d}.png"; bpy.ops.render.render(write_still=True); print("STILL", f, round(time.time() - _a, 1), flush=True)
else:
    a = int(sys.argv[6]) if len(sys.argv) > 6 else 1; b = int(sys.argv[7]) if len(sys.argv) > 7 else N
    os.makedirs(out, exist_ok=True); s.render.use_overwrite = False; z.render(out, start=a, end=b, step=1, prefix="f_")

