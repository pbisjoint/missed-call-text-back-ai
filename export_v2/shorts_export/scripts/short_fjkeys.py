"""Short (ShoeBilly 12:30 ET slot, 2026-12-31): why do F and J keys have bumps? Everyday Object Secrets #9. Bet SB-1.
Heroes = faced keycaps (procedural objects); the hands are the ready-made CC0 'cartoon-hand' glove (mint.gg), only rotated, mirrored and scaled.
usage: short_fjkeys.py plan | stills <out> <w> <h> <spp> <frames..> | anim <out> <w> <h> <spp> [a b]"""
import sys, os, json, math, re, random, time
_T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
FPS = 30; VO = os.environ.get("VO_DIR", "fjkeys_vo")
T = {t["id"]: t for t in json.load(open(f"{VO}/timings.json"))}; WD = json.load(open(f"{VO}/words.json"))
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
def fr(t): return int(round(t * FPS)) + 1
def W_(line, c, dflt=0.3):
    a = T[line]["start"] - 0.05
    for x in WD:
        if norm(x["w"]) == c and a - 1e-6 <= x["s"] <= T[line]["end"] + 0.3: return x["s"]
    print("word fallback", line, c); return T[line]["start"] + dflt
END_T = T["end"]["end"] + 0.60; N = fr(END_T)
L0 = lambda i: T[i]["start"] - 0.08
t_eyes = W_("hook", "with", 1.9); t_bump = W_("b1", "bump", 1.3); t_hello = W_("b2", "hello", 1.2); t_this = W_("b2", "this", 2.2)
t_index = W_("b3", "your", 1.3); t_land = W_("b3", "land", 2.2); t_row = W_("b4", "line", 1.3); t_these = W_("end", "these", 0.9)
RAW = [("S1", 0.0), ("S1b", min(t_eyes - 0.15, 2.0)), ("S2", L0("b1")), ("S2b", t_bump - 0.12), ("S3", L0("b2")), ("S3b", t_hello - 0.12),
       ("S4", L0("b3")), ("S4b", t_index - 0.10), ("S4c", t_land + 0.55), ("S5", L0("b4")), ("S5b", t_row - 0.08),
       ("S6", L0("b5")), ("S7", L0("b6")), ("S8", L0("end")), ("S8b", t_these - 0.10)]
CUTS = []; _prev = -1.0
for n, t in RAW:
    t = t if _prev < 0 else max(t, _prev + 0.75); CUTS.append((n, t)); _prev = t
CUT = dict(CUTS); ORDER = [n for n, _ in CUTS]; SHOT = {}
for i, n in enumerate(ORDER):
    SHOT[n] = (fr(CUT[n]), (fr(CUT[ORDER[i + 1]]) - 1) if i + 1 < len(ORDER) else N)
T_HIT = CUT["S2b"] + 0.20
if sys.argv[1] == "plan":
    print("N", N, "dur", round(END_T, 2)); [print(n, a, b, round((b - a + 1) / FPS, 2), "s", "start_s", round((a - 1) / FPS, 2)) for n, (a, b) in SHOT.items()]
    os.makedirs("out", exist_ok=True)
    json.dump({"order": ORDER, "shots": {n: list(SHOT[n]) for n in ORDER}, "glows": [T_HIT, CUT["S4c"] + 0.1, CUT["S8"] + 0.35],
               "nums": [0.02, T_HIT, T["b2"]["end"] - 0.04, T["b3"]["end"] - 0.02],
               "zoom": [[T_HIT, 0.16, 1.07], [T["b2"]["end"] - 0.02, 0.16, 1.07], [T["b3"]["end"], 0.12, 1.05]], "shake": [],
               "whip": [n for n in ORDER[1:] if n not in ("S2b", "S3b", "S4b", "S5b", "S8b")],
               "boom": END_T - 0.12, "cuts": [SHOT[n][0] for n in ORDER], "demo": [round(CUT["S2"] + 0.05, 2), 2.4]}, open("out/sfjkeys_meta.json", "w")); sys.exit()
import zshorts as z, bpy, bmesh
from mathutils import Vector, Matrix
mode, out = sys.argv[1], sys.argv[2]; W_PX, H_PX, SPP = (int(x) for x in sys.argv[3:6])
s = z.reset(W_PX, H_PX, fps=FPS, samples=SPP); z.look(s, mblur=False)
s.cycles.denoising_quality = "FAST"; s.cycles.denoising_input_passes = "RGB"; s.render.use_persistent_data = True
s.cycles.caustics_reflective = False; s.cycles.caustics_refractive = False; s.cycles.glossy_bounces = 3; s.cycles.max_bounces = 4
try: z.sky(z.ph_hdri("studio_small_03"), float(os.environ.get("SKY_K", 0.75)))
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
SKIN_H = pbr("skinh", (1.0, 0.13, 0.015), 0.32, 0.0, 0.10)
LABEL = SKIN_H
EYEW = pbr("eyew", (1.0, 1.0, 1.0), 0.2, 0.0, 0.6)
INK = pbr("ink", (0.008, 0.006, 0.012), 0.35)
CHEEK = pbr("cheek", (1.0, 0.04, 0.10), 0.5, 0.0, 0.25)
TONGUE = pbr("tongue", (0.95, 0.10, 0.14), 0.4, 0.0, 0.25)
WHITE_E = emat((1, 1, 1), 1.2, "whiteE")
PLATE = emat((0.012, 0.012, 0.02), 1.0, "plate")
YTXT = emat((1.0, 0.72, 0.0), 1.6, "ytxt"); WTXT = emat((1, 1, 1), 1.35, "wtxt"); RTXT = emat((1.0, 0.04, 0.02), 1.5, "rtxt"); GTXT = emat((0.15, 1.0, 0.3), 1.3, "gtxt")
ARROW = emat((1.0, 0.92, 0.05), 1.5, "arrow")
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
# ------------------------------------------------ keys
KEYF = pbr("keyF", (1.0, 0.13, 0.015), 0.32, 0.0, 0.10); KEYJ = pbr("keyJ", (0.0, 0.55, 0.50), 0.32, 0.0, 0.10)
KEYW = pbr("keyW", (0.82, 0.80, 0.74), 0.38, 0.0, 0.05); BASE = pbr("kbase", (0.018, 0.022, 0.050), 0.35, 0.5, 0.02)
LEG = pbr("legend", (0.012, 0.012, 0.03), 0.5); BUMP = pbr("bumpm", (1.0, 0.78, 0.03), 0.25, 0.0, 0.85)
BEZ = pbr("bezel", (0.025, 0.028, 0.045), 0.25, 0.6, 0.02); METAL = pbr("metal", (0.7, 0.72, 0.8), 0.3, 1.0, 0.04)
for _m in (KEYF, KEYJ, KEYW): noise_bump(_m, 45.0, 0.12)
noise_bump(BASE, 90.0, 0.35)
def key_unit(ch, mat, face_=False, bump=False, loc=(0, 0, 0), sc=1.0):
    """a keycap 1.0 wide facing -y; returns dict(g, cap, parts, bump)"""
    global SKIN_H
    g = empty("key_" + ch, loc); g.scale = (sc,) * 3; cap = empty("cap_" + ch); child(cap, g)
    child(box((0, 0.10, 0), (1.04, 0.30, 1.04), mat, (0, 0, 0), 0.10), cap)
    child(box((0, -0.09, 0.02), (0.90, 0.24, 0.90), mat, (0, 0, 0), 0.11), cap)
    k = {"g": g, "cap": cap, "parts": None, "bump": None}
    if face_:
        text3d(ch, 0.24, LEG, (-0.29, -0.222, 0.32), cap)
        SKIN_H = mat; fg, k["parts"] = make_face(cap, "f_" + ch + str(len(bpy.data.objects)), -0.215, 0.80); fg.location = (0.0, -0.215, 0.05)
    else:
        text3d(ch, 0.46, LEG, (0, -0.222, 0.04 if bump else 0.0), cap)
    if bump:
        bz = -0.345 if face_ else -0.29
        b = empty("bump_" + ch, (0, -0.215, bz)); child(b, cap)
        child(box((0, -0.02, 0), (0.36, 0.085, 0.085), BUMP, (0, 0, 0), 0.040), b); k["bump"] = b
    return k
def keyboard(x0, faces=True, glow_only=False, z0=0.0):
    """home row letters centred on x0: F at x0-0.78, J at x0+0.78; pitch 0.52"""
    K = {}
    rows = (("QWERTYUIOP", 0.53, -0.13), ("ASDFGHJKL;", 0.0, 0.0), ("ZXCVBNM,./", -0.53, 0.26))
    for letters, zz, off in rows:
        for i, ch in enumerate(letters):
            x = x0 + (i - 4.5) * 0.52 + off
            mat = KEYF if ch == "F" else KEYJ if ch == "J" else KEYW
            fj = ch in "FJ"
            K[ch] = key_unit(ch, mat, fj and faces, fj, (x, 0, z0 + zz), 0.48)
    box((x0 + 0.06, 0.22, z0), (5.55, 0.12, 1.75), BASE, (0, 0, 0), 0.10)
    box((x0, 0.0, z0 - 0.98), (2.3, 0.22, 0.30), KEYW, (0, 0, 0), 0.07)   # space bar
    return K
def press(k, t, depth=0.20, hold=0.16):
    """the cap goes in (+y) at time t (cap coords are key units)"""
    f = fr(t)
    for ff, d in ((f - 2, 0.0), (f, depth), (f + int(hold * FPS), depth), (f + int(hold * FPS) + 3, 0.0)):
        if ff >= 1: key(k["cap"], ff, (0, d, 0))
def throb(k, t0, t1, amp=0.35, speed=9.0):
    for f in range(max(1, fr(t0)), min(N, fr(t1)) + 1):
        v = 1.0 + amp * max(0.0, math.sin(((f - 1) / FPS - t0) * speed)); k["bump"].scale = (v, v, v); k["bump"].keyframe_insert("scale", frame=f)
# ------------------------------------------------ the glove (ready-made model)
def _glove_mesh(mirror):
    old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(HERE, "..", "assets", "cartoon-hand.glb"))
    new = [o for o in bpy.data.objects if o not in old]; ob = [q for q in new if q.type == "MESH"][0]; bpy.context.view_layer.update()
    me = ob.data.copy(); me.transform(ob.matrix_world)
    n = len(me.vertices); v = [me.vertices[i].co.copy() for i in range(n)]
    lo = [min(c[i] for c in v) for i in range(3)]; hi = [max(c[i] for c in v) for i in range(3)]; k = 1.0 / (hi[2] - lo[2])
    M = Matrix.Scale(k, 4) @ Matrix.Translation((-(lo[0] + hi[0]) / 2, -(lo[1] + hi[1]) / 2, -lo[2])); me.transform(M)
    me.transform(Matrix.Rotation(math.pi, 4, "Z"))                      # back of the hand to the camera
    if mirror:
        me.transform(Matrix.Scale(-1, 4, (1, 0, 0))); me.flip_normals()
    if "custom_normal" in me.attributes: me.attributes.remove(me.attributes["custom_normal"])
    for p in me.polygons: p.use_smooth = True
    for q in new: bpy.data.objects.remove(q)
    return me
GM = {"R": _glove_mesh(False), "L": _glove_mesh(True)}
TIP = {"R": Vector((-0.15, -0.07, 0.93)), "L": Vector((0.15, -0.07, 0.93))}
def glove(side, H):
    o = bpy.data.objects.new("glove" + side, GM[side]); link(o); o.scale = (H,) * 3; return {"o": o, "side": side, "H": H}
def glove_at(G, tip, pitch=-24.0, roll=0.0):
    """origin so that the index fingertip sits at `tip`"""
    rot = Matrix.Rotation(D2R(roll), 3, "Y") @ Matrix.Rotation(D2R(pitch), 3, "X")
    return tuple(Vector(tip) - rot @ (TIP[G["side"]] * G["H"])), (D2R(pitch), D2R(roll), 0)
def move_glove(G, t0, t1, pts, pitch=-24.0, roll=0.0):
    """pts = [(time, (x, y, z) of the fingertip)]"""
    for f in range(max(1, fr(t0)), min(N, fr(t1)) + 1):
        t = (f - 1) / FPS; tip = track(t, [(a, list(b)) for a, b in pts]); loc, rot = glove_at(G, tip, pitch, roll); key(G["o"], f, loc, rot)
    vis_window(G["o"], t0, t1)
# ------------------------------------------------ monitor
SCR = {n: pbr("scr_" + n, c, 0.3, 0.0, 0.55) for n, c in (("blue", (0.01, 0.10, 0.28)), ("red", (0.45, 0.0, 0.01)), ("green", (0.0, 0.25, 0.04)), ("dark", (0.02, 0.05, 0.10)))}
def monitor(x0, z0, color, w=2.3, h=0.95, y=0.25):
    box((x0, y + 0.10, z0), (w + 0.20, 0.16, h + 0.20), BEZ, (0, 0, 0), 0.07)
    box((x0, y, z0), (w, 0.06, h), SCR[color], (0, 0, 0), 0.015)
    box((x0, y + 0.12, z0 - h / 2 - 0.20), (0.22, 0.10, 0.24), METAL, (0, 0, 0), 0.03)
    return (x0, y - 0.045, z0)
def typed(word, at, t0, step, size=0.46, mat=None, t1=None, pitch=None):
    """letters appear one by one"""
    pitch = pitch or size * 0.72; x0 = at[0] - pitch * (len(word) - 1) / 2; objs = []
    for i, ch in enumerate(word):
        o = text3d(ch, size, mat or WTXT, (x0 + i * pitch, at[1], at[2])); objs.append(o); vis_window(o, t0 + i * step, t1 or END_T + 1)
    return objs
def sleep_mask(x0, z0, sc=1.0):
    g = empty("mask", (x0, -0.35, z0)); g.scale = (sc,) * 3
    MK = pbr("mask", (0.14, 0.02, 0.42), 0.55, 0.0, 0.12); noise_bump(MK, 70.0, 0.4)
    for sx in (-1, 1):
        child(sph((sx * 0.30, 0, 0), 0.30, MK, (1.25, 0.25, 0.82), 32, 16), g)
        for i in range(9):
            a = D2R(215 + i * 13.75); child(sph((sx * 0.30 + 0.17 * math.cos(a), -0.085, 0.09 + 0.17 * math.sin(a)), 0.026, BUMP), g)
    child(box((0, -0.01, 0.06), (0.20, 0.08, 0.10), MK, (0, 0, 0), 0.04), g)
    for sx in (-1, 1): child(box((sx * 0.78, 0.04, 0.08), (0.34, 0.04, 0.055), BUMP, (0, D2R(-14 * sx), 0), 0.02), g)
    return g
def stage(x0, top, bottom):
    gradient(x0, bottom, top, 2.8)
X = {n: 40.0 * i for i, n in enumerate(("A", "B", "C", "D", "E", "F", "G", "H", "I", "J", "K", "L", "M"))}
def lights(x0, k=1.0):
    lamp((x0 - 1.7, -2.5, 2.6), 80 * k, (1.0, 0.93, 0.82), 2.0, (D2R(52), 0, D2R(-35))); lamp((x0 + 2.0, -2.0, 0.8), 45 * k, (0.80, 0.9, 1.0), 2.0, (D2R(82), 0, D2R(48)))
    lamp((x0 + 0.2, -0.9, 2.4), 25 * k, (1.0, 0.85, 0.7), 1.2, (D2R(30), 0, 0))
for n, x0 in X.items(): lights(x0, {"J": 0.04}.get(n, 1.0))

# ======== set A: frame 0 and the loop. The F key, a glove fingertip about to hit its bump.
F0 = os.environ.get("F0", "a")
XA = X["A"]; stage(XA, (0.02, 0.01, 0.30), (0.0, 0.42, 0.90))
fa = key_unit("F", KEYF, True, True, (XA, 0, 0.95), 1.04)
ga = glove("L", 1.75)
TOUCH_A = (XA + 0.03, -0.36, 0.95 - 0.45)
SMASH_A = (XA + 0.10, -0.42, 0.76)       # frame 0 and last frame: the fingertip is jammed into the key's face
def tip_a(t):
    mix = lambda a, b, u: [a[i] + (b[i] - a[i]) * u for i in range(3)]
    under = (TOUCH_A[0] + 0.05, TOUCH_A[1] - 0.10, TOUCH_A[2] - 0.16)
    if t <= CUT["S1b"]:   # jammed into the face, slides down, then pokes the bump from below
        if t < 0.45: return mix(SMASH_A, under, seg(t, 0.14, 0.40))
        return mix(under, TOUCH_A, track(t, [(0.45, 0.0), (0.66, 1.0), (1.05, 0.2), (1.45, 1.0)]))
    d = END_T - t         # end: from the bump, swing back up into the face on the very last frame
    if d > 0.50: return mix(under, TOUCH_A, seg(t, CUT["S8b"] + 0.25, CUT["S8b"] + 0.55))
    if d > 0.22: return mix(under, TOUCH_A, seg(d, 0.22, 0.50))
    return mix(SMASH_A, under, seg(d, 0.03, 0.22))
for f in list(range(1, fr(CUT["S1b"]) + 1)) + list(range(fr(CUT["S8b"]), N + 1)):
    loc, rot = glove_at(ga, tip_a((f - 1) / FPS), -20, 10); key(ga["o"], f, loc, rot)
press(fa, 0.66, 0.14, 0.2); press(fa, 1.45, 0.14, 0.2)
for f in range(1, N + 1):   # squash of the whole key while the finger is in its face
    t = (f - 1) / FPS; u = 1.0 - seg(t, 0.14, 0.38) if t < 1.0 else 1.0 - seg(END_T - t, 0.03, 0.16)
    if t < CUT["S1b"] or t >= CUT["S8b"]:
        fa["g"].scale = (1.04 * (1 + 0.18 * u), 1.04 * (1 + 0.03 * u), 1.04 * (1 - 0.13 * u)); fa["g"].keyframe_insert("scale", frame=f)
face(fa["parts"], [(0.0, "x"), (0.30, "open"), (0.66, "strain"), (1.05, "open"), (1.45, "happy"), (CUT["S8b"], "happy"), (END_T - 0.20, "x")],
     [(0.0, "ouch"), (0.30, "open"), (0.66, "ouch"), (1.05, "open"), (1.45, "grin"), (CUT["S8b"], "grin"), (END_T - 0.20, "ouch")])
stars = sparkle(TOUCH_A[0], -0.52, TOUCH_A[2] + 0.12, 12, 0.56, 0.17, ARROW, "starA")
seen = {1: 0.9, fr(0.20): 1.15, fr(0.40): 0.001, fr(0.66) - 1: 0.001, fr(0.66): 1.0, fr(0.95): 0.001, N - 3: 0.001, N - 2: 0.9, N: 0.9}
for f in sorted(seen): stars.scale = (seen[f],) * 3; stars.keyframe_insert("scale", frame=max(1, f))
for i, (dx, dz) in enumerate(((-0.72, 1.62), (0.74, 1.50))):   # motion ticks: the key is jumping
    sp = sparkle(XA + dx, -0.3, dz, 6, 0.10, 0.11, WHITE_E, "ta%d" % i); vis_window(sp, 0.0, END_T + 1)

# ======== set B: eyes shut. Both gloves come up to the keyboard in the night.
XB = X["B"]; stage(XB, (0.015, 0.0, 0.10), (0.38, 0.03, 0.70))
kb = keyboard(XB)
mon = monitor(XB, 1.52, "dark", 1.9, 0.62)
mk = sleep_mask(XB, 1.52, 1.0); 
animate(mk, lambda t: ((XB, -0.35, 1.52 + 1.4 * (1 - ease((t - CUT["S1b"]) / 0.35)) + 0.03 * math.sin(t * 6)), (0, D2R(3) * math.sin(t * 4), 0)), CUT["S1b"], CUT["S2"])
for i, (dx, dz, sz) in enumerate(((0.98, 1.92, 0.22), (1.18, 2.18, 0.30))):
    zz = text3d("z", sz, WTXT, (XB + dx, -0.3, dz)); vis_window(zz, CUT["S1b"] + 0.30 + i * 0.22, CUT["S2"])
gbl, gbr = glove("L", 1.15), glove("R", 1.15)
for G, ch in ((gbl, "F"), (gbr, "J")):
    kx = kb[ch]["g"].location.x
    move_glove(G, CUT["S1b"], CUT["S2"], [(CUT["S1b"], (kx + (-0.25 if ch == "F" else 0.25), -0.34, -0.62)), (CUT["S1b"] + 0.50, (kx, -0.24, -0.19))])
    press(kb[ch], CUT["S1b"] + 0.62, 0.22, 0.2)
    face(kb[ch]["parts"], [(0.0, "happy")], [(0.0, "smile"), (CUT["S1b"] + 0.62, "grin")])

# ======== set C: the finger feels around (S2)
XC = X["C"]; stage(XC, (0.0, 0.03, 0.14), (0.0, 0.72, 0.55))
kc = keyboard(XC)
gc = glove("L", 1.25)
fx = lambda ch: kc[ch]["g"].location.x
dur = CUT["S2b"] - CUT["S2"]
path = [(CUT["S2"], (fx("S"), -0.26, -0.24)), (CUT["S2"] + dur * 0.30, (fx("D"), -0.24, -0.16)), (CUT["S2"] + dur * 0.62, (fx("G") + 0.04, -0.24, -0.16)),
        (CUT["S2b"], (fx("F") + 0.06, -0.34, -0.26))]
move_glove(gc, CUT["S2"], CUT["S2b"], path)
for ch, k_ in (("S", 0.02), ("D", 0.30), ("G", 0.62)): press(kc[ch], CUT["S2"] + dur * k_, 0.28, 0.08)
throb(kc["F"], CUT["S2"], CUT["S2b"], 0.55, 11.0); throb(kc["J"], CUT["S2"], CUT["S2b"], 0.3, 7.0)
face(kc["F"]["parts"], [(0.0, "open"), (CUT["S2"] + dur * 0.7, "strain")], [(0.0, "flat"), (CUT["S2"] + dur * 0.7, "open")])
face(kc["J"]["parts"], [(0.0, "open")], [(0.0, "smile")])

# ======== set D: BUMP! close on F (S2b)
XD = X["D"]; stage(XD, (0.12, 0.0, 0.16), (1.0, 0.36, 0.0))
fd = key_unit("F", KEYF, True, True, (XD, 0, 0.90), 1.0)
for dx, ch in ((-1.10, "D"), (1.10, "G")): key_unit(ch, KEYW, False, False, (XD + dx, 0.08, 0.90), 1.0)
box((XD, 0.32, 0.90), (3.6, 0.1, 1.5), BASE, (0, 0, 0), 0.08)
gd = glove("L", 1.75)
move_glove(gd, CUT["S2b"], CUT["S3"], [(CUT["S2b"], (XD + 0.55, -0.55, 0.05)), (T_HIT, (XD + 0.02, -0.35, 0.46)), (CUT["S3"], (XD + 0.02, -0.33, 0.48))], -20, 10)
press(fd, T_HIT, 0.16, 0.5); throb(fd, CUT["S2b"], CUT["S3"], 0.35, 12.0)
face(fd["parts"], [(0.0, "strain"), (T_HIT + 0.04, "happy")], [(0.0, "open"), (T_HIT + 0.04, "grin")])
burst(sparkle(XD, -0.50, 0.55, 12, 0.55, 0.22, ARROW, "starD"), T_HIT, 0.6)

# ======== set E: one key over (S3)
XE = X["E"]; stage(XE, (0.10, 0.0, 0.02), (0.85, 0.04, 0.10))
ke = keyboard(XE); me_ = monitor(XE, 1.52, "dark", 2.2, 0.72)
gel, ger = glove("L", 1.15), glove("R", 1.15)
for G, a_, b_ in ((gel, "F", "G"), (ger, "J", "K")):
    xa, xb = ke[a_]["g"].location.x, ke[b_]["g"].location.x
    move_glove(G, CUT["S3"], CUT["S3b"], [(CUT["S3"], (xa, -0.40, -0.45)), (CUT["S3"] + 0.22, (xa, -0.36, -0.40)), (CUT["S3"] + 0.55, (xb, -0.24, -0.15))])
    press(ke[b_], CUT["S3"] + 0.62, 0.25, 0.3)
face(ke["F"]["parts"], [(0.0, "happy"), (CUT["S3"] + 0.40, "sad")], [(0.0, "smile"), (CUT["S3"] + 0.40, "frown")])
face(ke["J"]["parts"], [(0.0, "open"), (CUT["S3"] + 0.45, "strain")], [(0.0, "smile"), (CUT["S3"] + 0.45, "open")])
ar = empty("arrowE", (XE, -0.55, 0.92))
child(box((-0.12, 0, 0), (0.66, 0.06, 0.15), ARROW), ar); child(slab("arh", [(0.18, -0.19), (0.50, 0.0), (0.18, 0.19)], -0.03, 0.03, ARROW, (0, 0, 0), 0.0), ar)
animate(ar, lambda t: ((XE + 0.16 * abs(math.sin((t - CUT["S3"]) * 8)), -0.55, 0.92), (0, 0, 0)), CUT["S3"], CUT["S3b"])
typed("HELLO?", me_, CUT["S3"] + 0.1, 0.07, 0.36, WTXT, CUT["S3b"] + 0.2)

# ======== set F: jr;;p (S3b) the gag
XF = X["F"]; stage(XF, (0.06, 0.0, 0.02), (0.60, 0.0, 0.04))
mf = monitor(XF, 1.38, "red", 2.0, 1.05)
typed("JR;;P", mf, CUT["S3b"] + 0.05, 0.13, 0.55, WTXT, None, 0.36)
ff_ = key_unit("F", KEYF, True, True, (XF, 0, 0.17), 0.86)
face(ff_["parts"], [(0.0, "open"), (CUT["S3b"] + 0.35, "x")], [(0.0, "open"), (CUT["S3b"] + 0.35, "ouch")])
animate(ff_["g"], lambda t: ((XF + 0.03 * math.sin((t - CUT["S3b"]) * 34) * (1 if t - CUT["S3b"] > 0.35 else 0), 0, 0.17 - 0.08 * seg(t, CUT["S3b"] + 0.5, CUT["S4"])), (0, D2R(-9) * seg(t, CUT["S3b"] + 0.35, CUT["S3b"] + 0.7), 0)), CUT["S3b"], CUT["S4"])
for sx in (-1, 1): burst(sparkle(XF + sx * 0.62, -0.5, 0.45, 7, 0.14, 0.11, WHITE_E, "sw%d" % sx), CUT["S3b"] + 0.35, 0.5)

# ======== set G: both fingers find both bumps (S4)
XG = X["G"]; stage(XG, (0.0, 0.05, 0.03), (0.06, 0.66, 0.12))
kg = keyboard(XG)
ggl, ggr = glove("L", 1.15), glove("R", 1.15)
t_snap = CUT["S4"] + 0.50
for G, a_, b_ in ((ggl, "G", "F"), (ggr, "K", "J")):
    xa, xb = kg[a_]["g"].location.x, kg[b_]["g"].location.x
    move_glove(G, CUT["S4"], CUT["S4b"], [(CUT["S4"], (xa, -0.26, -0.18)), (CUT["S4"] + 0.20, (xa, -0.45, -0.34)), (t_snap, (xb, -0.24, -0.24))])
    press(kg[b_], t_snap, 0.24, 0.35)
    face(kg[b_]["parts"], [(0.0, "open"), (t_snap, "happy")], [(0.0, "open"), (t_snap, "grin")])
    burst(sparkle(xb, -0.45, -0.14, 10, 0.34, 0.14, ARROW, "sg" + b_), t_snap, 0.45)
    throb(kg[b_], CUT["S4"], CUT["S4b"], 0.45, 10.0)

# ======== set H: the other index finger on J (S4b)
XH = X["H"]; stage(XH, (0.02, 0.0, 0.20), (0.90, 0.10, 0.55))
jh = key_unit("J", KEYJ, True, True, (XH, 0, 0.90), 1.0)
for dx, ch in ((-1.10, "H"), (1.10, "K")): key_unit(ch, KEYW, False, False, (XH + dx, 0.08, 0.90), 1.0)
box((XH, 0.32, 0.90), (3.6, 0.1, 1.5), BASE, (0, 0, 0), 0.08)
gh = glove("R", 1.75)
t_tap = CUT["S4b"] + 0.42
move_glove(gh, CUT["S4b"], CUT["S4c"], [(CUT["S4b"], (XH - 0.45, -0.65, -0.15)), (t_tap, (XH - 0.02, -0.35, 0.46)), (CUT["S4c"], (XH - 0.02, -0.33, 0.48))], -20, -10)
press(jh, t_tap, 0.16, 0.4); throb(jh, CUT["S4b"], CUT["S4c"], 0.35, 11.0)
face(jh["parts"], [(0.0, "open"), (t_tap, "happy")], [(0.0, "open"), (t_tap, "grin")])
burst(sparkle(XH, -0.50, 0.55, 10, 0.55, 0.18, WHITE_E, "starH"), t_tap, 0.45)

# ======== set I: the after. HELLO (S4c)
XI = X["I"]; stage(XI, (0.0, 0.03, 0.16), (0.0, 0.45, 0.80))
mi = monitor(XI, 1.38, "green", 2.0, 1.05)
typed("HELLO", mi, CUT["S4c"] + 0.02, 0.09, 0.55, WTXT, None, 0.37)
fi_, ji_ = key_unit("F", KEYF, True, True, (XI - 0.52, 0, 0.14), 0.74), key_unit("J", KEYJ, True, True, (XI + 0.52, 0, 0.14), 0.74)
for k_, ph in ((fi_, 0.0), (ji_, 1.6)):
    face(k_["parts"], [(0.0, "happy")], [(0.0, "grin")])
    x_, z_ = k_["g"].location.x, k_["g"].location.z
    animate(k_["g"], lambda t, x_=x_, z_=z_, ph=ph: ((x_, 0, z_ + 0.13 * abs(math.sin((t - CUT["S4c"]) * 8 + ph))), (0, D2R(5) * math.sin((t - CUT["S4c"]) * 8 + ph), 0)), CUT["S4c"], CUT["S5"])

# ======== set J is the dark room, set K..: home row (S5, S5b)
XK = X["K"]; stage(XK, (0.10, 0.03, 0.0), (1.0, 0.55, 0.0))
home = {}
for i, ch in enumerate("ASDFJKL;"):
    x = XK + (i - 3.5) * 0.54 + (0.14 if i > 3 else -0.14)
    fj = ch in "FJ"; home[ch] = key_unit(ch, KEYF if ch == "F" else KEYJ if ch == "J" else KEYW, fj, fj, (x, 0, 0.60), 0.50)
box((XK, 0.24, 0.60), (5.2, 0.1, 0.80), BASE, (0, 0, 0), 0.08)
for ch in "FJ": face(home[ch]["parts"], [(0.0, "open"), (CUT["S5b"] + 0.3, "happy")], [(0.0, "smile"), (CUT["S5b"] + 0.3, "grin")])
gkl, gkr = glove("L", 2.45), glove("R", 2.45)
for G, ch in ((gkl, "F"), (gkr, "J")):
    kx = home[ch]["g"].location.x
    move_glove(G, CUT["S5"], CUT["S6"], [(CUT["S5"], (kx + (-0.3 if ch == "F" else 0.3), -0.50, -0.30)), (CUT["S5"] + 0.40, (kx, -0.30, 0.38))])
    press(home[ch], CUT["S5"] + 0.45, 0.22, 0.2)
t_w = CUT["S5"] + 0.50; step_w = max(0.10, (CUT["S6"] - t_w - 0.35) / 8)
for i, ch in enumerate(("A", "S", "D", "F", "J", "K", "L", ";")):   # they light up and hop one after another, in step with the pan
    t0_ = t_w + i * step_w
    lit = box((home[ch]["g"].location.x, -0.03, 0.60 + 0.39), (0.40, 0.05, 0.09), BUMP, (0, 0, 0), 0.03); pop_in(lit, t0_, 1.7)
    press(home[ch], t0_, 0.24, 0.12)
    g_ = home[ch]["g"]; x_ = g_.location.x
    for f, dz in ((fr(t0_) - 1, 0.0), (fr(t0_) + 3, 0.16), (fr(t0_) + 7, 0.0)): key(g_, f, (x_, 0, 0.60 + dz))

# ======== set L: type without looking (S6)
XL = X["L"]; stage(XL, (0.05, 0.0, 0.14), (0.45, 0.10, 0.90))
kl = keyboard(XL); ml = monitor(XL, 1.52, "blue", 2.2, 0.66)
typed("NO PEEKING", ml, CUT["S6"] + 0.10, 0.11, 0.34, GTXT, None, 0.212)
gll, glr = glove("L", 1.15), glove("R", 1.15)
def taps(G, seq, t0, step):
    pts = []
    for i, ch in enumerate(seq):
        k_ = kl[ch]["g"]; t_ = t0 + i * step
        pts += [(t_, (k_.location.x, -0.24, k_.location.z - 0.16)), (t_ + step * 0.5, (k_.location.x, -0.42, k_.location.z - 0.30))]
        press(kl[ch], t_, 0.30, 0.05)
    move_glove(G, CUT["S6"], CUT["S7"], pts)
n_tap = max(4, int((CUT["S7"] - CUT["S6"]) / 0.26))
taps(gll, ("FRDFVTFRDFVT" * 2)[:n_tap], CUT["S6"] + 0.02, 0.26); taps(glr, ("JIKMJOJLUJNJ" * 2)[:n_tap], CUT["S6"] + 0.15, 0.26)
for ch in "FJ": face(kl[ch]["parts"], [(0.0, "happy")], [(0.0, "grin")])

# ======== set J: lights out (S7). Only the bumps and the eyes are left.
XJ = X["J"]; stage(XJ, (0.001, 0.001, 0.008), (0.006, 0.010, 0.050))
DK = pbr("keyFd", (0.10, 0.012, 0.002), 0.6, 0.0, 0.10); DJ = pbr("keyJd", (0.0, 0.055, 0.052), 0.6, 0.0, 0.10)
fj7, jj7 = key_unit("F", DK, True, True, (XJ - 0.50, 0, 0.75), 0.84), key_unit("J", DJ, True, True, (XJ + 0.50, 0, 0.75), 0.84)
for k_, ch in ((fj7, "F"), (jj7, "J")):
    face(k_["parts"], [(0.0, "open"), (CUT["S7"] + 0.55, "happy")], [(0.0, "open"), (CUT["S7"] + 0.55, "grin")]); throb(k_, CUT["S7"], CUT["S8"], 0.45, 12.0)
g7l, g7r = glove("L", 1.25), glove("R", 1.25)
for G in (g7l, g7r):
    G["o"].data = G["o"].data.copy(); G["o"].data.materials.clear(); G["o"].data.materials.append(pbr("glovedk", (0.035, 0.055, 0.12), 0.7, 0.0, 0.25))
for G, k_, sx in ((g7l, fj7, -1), (g7r, jj7, 1)):
    x_ = k_["g"].location.x
    move_glove(G, CUT["S7"], CUT["S8"], [(CUT["S7"], (x_ + sx * 0.4, -0.55, -0.35)), (CUT["S7"] + 0.55, (x_, -0.29, 0.38))], -20, -sx * 10)
    press(k_, CUT["S7"] + 0.58, 0.18, 0.3)
    burst(sparkle(x_, -0.50, 0.45, 9, 0.38, 0.14, ARROW, "s7" + str(sx)), CUT["S7"] + 0.58, 0.4)

# ======== set M: two proud bumps (S8)
XM = X["M"]; stage(XM, (0.0, 0.04, 0.10), (0.0, 0.60, 0.70))
fm, jm = key_unit("F", KEYF, True, True, (XM - 0.56, 0, 0.80), 0.96), key_unit("J", KEYJ, True, True, (XM + 0.56, 0, 0.80), 0.96)
for k_, ph, sx in ((fm, 0.0, -1), (jm, 0.35, 1)):
    face(k_["parts"], [(0.0, "open"), (CUT["S8"] + 0.3 + ph, "happy")], [(0.0, "smile"), (CUT["S8"] + 0.3 + ph, "grin")])
    x_ = k_["g"].location.x
    animate(k_["g"], lambda t, x_=x_, ph=ph, sx=sx: ((x_, 0, 0.80 + 0.22 * abs(math.sin((t - CUT["S8"] - ph) * 6.5))), (0, D2R(8 * sx) * math.sin((t - CUT["S8"]) * 6.5), 0)), CUT["S8"], CUT["S8b"])
    throb(k_, CUT["S8"], CUT["S8b"], 0.45, 10.0)
for i, (dx, dz) in enumerate(((-1.05, 1.55), (0.0, 1.75), (1.05, 1.45), (-0.9, 0.05), (0.95, 0.10))): pop_in(sparkle(XM + dx, -0.4, dz, 8, 0.12, 0.10, WHITE_E, "sm%d" % i), CUT["S8"] + 0.15 + i * 0.13, 1.5)
# ------------------------------------------------ cameras
def C(x0, p0, p1, a0, a1, lens=35):
    return (lambda t, u: (tuple(lerp((x0 + p0[0], p0[1], p0[2]), (x0 + p1[0], p1[1], p1[2]), u)), tuple(lerp((x0 + a0[0], a0[1], a0[2]), (x0 + a1[0], a1[1], a1[2]), u))), lens)
A0P = (0.0, -2.75, 0.78); A0A = (0.0, 0.0, 0.62)
P1 = tuple(A0A[i] + (A0P[i] - A0A[i]) * 1.035 for i in range(3))        # cancels the assembler's 1.035 drift zoom
SH = {
 "S1":  C(XA, A0P, (0.0, -2.55, 0.78), A0A, A0A),
 "S1b": C(XB, (0.0, -5.4, 0.55), (0.0, -4.8, 0.55), (0.0, 0, 0.35), (0.0, 0, 0.35)),
 "S2":  C(XC, (-1.00, -3.50, 0.50), (-0.80, -3.10, 0.45), (-0.95, 0, -0.04), (-0.78, 0, 0.0)),
 "S2b": C(XD, (0.10, -3.00, 0.80), (0.0, -2.70, 0.80), (0.0, 0, 0.68), (0.0, 0, 0.70)),
 "S3":  C(XE, (-0.10, -5.2, 0.55), (0.15, -4.8, 0.55), (0.0, 0, 0.35), (0.05, 0, 0.35)),
 "S3b": C(XF, (0.0, -4.4, 0.55), (0.0, -3.9, 0.55), (0.0, 0, 0.10), (0.0, 0, 0.14)),
 "S4":  C(XG, (0.10, -4.4, 0.40), (0.0, -3.9, 0.35), (0.0, 0, -0.08), (0.0, 0, -0.06)),
 "S4b": C(XH, (-0.10, -3.00, 0.80), (0.0, -2.70, 0.80), (0.0, 0, 0.68), (0.0, 0, 0.70)),
 "S4c": C(XI, (0.0, -4.4, 0.55), (0.0, -4.0, 0.55), (0.0, 0, 0.10), (0.0, 0, 0.14)),
 "S5":  C(XK, (-1.05, -4.6, 0.75), (-1.15, -4.2, 0.75), (-1.18, 0, 0.30), (-1.20, 0, 0.32)),
 "S5b": C(XK, (-1.00, -4.3, 0.85), (1.00, -4.3, 0.85), (-1.12, 0, 0.32), (1.12, 0, 0.32)),
 "S6":  C(XL, (0.45, -5.2, 0.20), (0.10, -4.7, 0.35), (0.0, 0, 0.35), (0.0, 0, 0.35)),
 "S7":  C(XJ, (0.0, -3.9, 0.70), (0.0, -3.5, 0.70), (0.0, 0, 0.45), (0.0, 0, 0.48)),
 "S8":  C(XM, (-0.25, -4.1, 0.70), (0.0, -3.7, 0.75), (0.0, 0, 0.55), (0.0, 0, 0.60)),
 "S8b": C(XA, (0.25, -3.3, 0.95), P1, A0A, A0A),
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
Q = ["WHY DO F AND J KEYS", "HAVE BUMPS?"]
for _sh in ("S1", "S8b"): plate(_sh, Q, 0.0, END_T, 0.118, [WTXT, YTXT], 0.82, 0.052, pop=False)
plate("S1b", ["EYES SHUT"], CUT["S1b"] + 0.15, END_T, 0.135, [YTXT], 0.66, 0.066)
plate("S2", ["FEELING..."], CUT["S2"] + 0.15, END_T, 0.150, [WTXT], 0.66, 0.062)
plate("S2b", ["BUMP!"], T_HIT, END_T, 0.150, [YTXT], 0.66, 0.085)
plate("S3", ["ONE KEY OVER"], CUT["S3"] + 0.25, END_T, 0.135, [RTXT], 0.74, 0.058)
plate("S4", ["TWO BUMPS"], CUT["S4"] + 0.45, END_T, 0.150, [GTXT], 0.66, 0.064)
plate("S4b", ["INDEX FINGERS"], CUT["S4b"] + 0.20, END_T, 0.150, [WTXT], 0.74, 0.056)
plate("S5", ["HOME ROW"], CUT["S5"] + 0.3, END_T, 0.180, [YTXT], 0.70, 0.066)
plate("S5b", ["HOME ROW"], 0.0, END_T, 0.180, [YTXT], 0.70, 0.066, pop=False)
plate("S7", ["LIGHTS OUT"], CUT["S7"] + 0.1, END_T, 0.150, [WTXT], 0.70, 0.064)
plate("S8", ["TINY HEROES"], CUT["S8"] + 0.3, END_T, 0.150, [YTXT], 0.70, 0.062)
s.frame_start, s.frame_end = 1, N
print("BUILD_DONE", round(time.time() - _T0, 1), "objects", len(bpy.data.objects), flush=True)
if mode == "stills":
    os.makedirs(out, exist_ok=True)
    for f in (int(x) for x in sys.argv[6:]):
        _a = time.time(); s.frame_set(f); s.render.filepath = f"{out}/s_{f:04d}.png"; bpy.ops.render.render(write_still=True); print("STILL", f, round(time.time() - _a, 1), flush=True)
else:
    a = int(sys.argv[6]) if len(sys.argv) > 6 else 1; b = int(sys.argv[7]) if len(sys.argv) > 7 else N
    os.makedirs(out, exist_ok=True); s.render.use_overwrite = False; z.render(out, start=a, end=b, step=1, prefix="f_")
