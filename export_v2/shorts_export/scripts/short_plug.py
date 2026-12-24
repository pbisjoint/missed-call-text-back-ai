"""Short (ShoeBilly 12:30 ET slot, 2026-12-24): why is one side of a plug bigger? Everyday Object Secrets #5. Bet SB-1.
Fully procedural. Hero = a plug with a face. usage: short_plug.py plan | stills <out> <w> <h> <spp> <frames..> | anim ..."""
import sys, os, json, math, re, random, time
_T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
FPS = 30; VO = os.environ.get("VO_DIR", "plug_vo")

T = {t["id"]: t for t in json.load(open(f"{VO}/timings.json"))}; WD = json.load(open(f"{VO}/words.json"))
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
def fr(t): return int(round(t * FPS)) + 1
def W_(line, c, dflt=0.3):
    a = T[line]["start"] - 0.05
    for x in WD:
        if norm(x["w"]) == c and a - 1e-6 <= x["s"] <= T[line]["end"] + 0.3: return x["s"]
    print("word fallback", line, c); return T[line]["start"] + dflt
END_T = T["end"]["end"] + 1.55; N = fr(END_T)
t_not = W_("hook", "not", 1.2)
t_click_w = W_("b1", "click", 1.0)
t_switch = W_("b3", "switch", 2.4)
t_off = W_("b4", "off", 1.6); t_live = W_("b4", "live", 2.6)
t_file = W_("b5", "file", 0.7); t_down = W_("b5", "down", 1.6)
t_so = W_("end", "so", 1.2)
RAW = [("S1", 0.0), ("S1b", max(t_not - 0.30, 1.35)), ("S2", T["b1"]["start"] - 0.08), ("S2b", t_click_w - 0.35),
       ("S3", T["b2"]["start"] - 0.08), ("S4", T["b3"]["start"] - 0.08), ("S4b", t_switch - 0.75),
       ("S5", T["b4"]["start"] - 0.08), ("S5b", t_off - 0.30), ("S6", T["b5"]["start"] - 0.08),
       ("S7", T["end"]["start"] - 0.08), ("S7b", t_so - 0.15)]
CUTS = []; _prev = -1.0
for n, t in RAW:
    t = t if _prev < 0 else max(t, _prev + 0.75); CUTS.append((n, t)); _prev = t
CUT = dict(CUTS); ORDER = [n for n, _ in CUTS]; SHOT = {}
for i, n in enumerate(ORDER):
    SHOT[n] = (fr(CUT[n]), (fr(CUT[ORDER[i + 1]]) - 1) if i + 1 < len(ORDER) else N)
if sys.argv[1] == "plan":
    print("N", N, "dur", round(END_T, 2)); [print(n, a, b, round((b - a + 1) / FPS, 2), "s", "start_s", round((a - 1) / FPS, 2)) for n, (a, b) in SHOT.items()]
    os.makedirs("out", exist_ok=True)
    json.dump({"order": ORDER, "shots": {n: list(SHOT[n]) for n in ORDER}, "glows": [t_click_w, t_switch + 0.1, t_live],
               "nums": [0.05, t_click_w, t_switch + 0.1, t_live],
               "zoom": [[t_click_w + 0.02, 0.16, 1.07], [t_live, 0.16, 1.08], [t_down, 0.16, 1.07]], "shake": [], "whip": [n for n in ORDER[1:] if n not in ("S2b", "S4b", "S5b")],
               "boom": T["end"]["end"] - 0.15, "cuts": [SHOT[n][0] for n in ORDER], "demo": [round(t_click_w - 1.2, 2), 2.4]}, open("out/splug_meta.json", "w")); sys.exit()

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
# ------------------------------------------------ materials
def pbr(name, col, rough=0.4, metal=0.0, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    b.inputs["Emission Color"].default_value = (*col, 1); b.inputs["Emission Strength"].default_value = emit; return m
def emat(col, strength=1.0, name="e"):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (*col, 1); em.inputs["Strength"].default_value = strength
    o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(em.outputs[0], o.inputs[0]); return m
STITCH = pbr("stitch", (1.0, 0.42, 0.02), 0.5, 0.0, 0.55)
COPPER = pbr("copper", (0.95, 0.42, 0.18), 0.22, 1.0, 0.08)
GOLD = pbr("gold", (1.0, 0.66, 0.10), 0.22, 1.0, 0.10)
SILVER = pbr("silver", (0.82, 0.84, 0.90), 0.25, 1.0, 0.05)
DIAL = pbr("dial", (1.0, 0.93, 0.76), 0.35, 0.0, 0.30)
EYEW = pbr("eyew", (1.0, 1.0, 1.0), 0.2, 0.0, 0.55)
INK = pbr("ink", (0.008, 0.006, 0.012), 0.35)
CHEEK = pbr("cheek", (1.0, 0.18, 0.20), 0.5, 0.0, 0.25)
TONGUE = pbr("tongue", (0.95, 0.10, 0.14), 0.4, 0.0, 0.25)
BROWN = pbr("brown", (0.20, 0.07, 0.015), 0.65)
BAND = pbr("band", (0.75, 0.05, 0.03), 0.5, 0.0, 0.2)
YELLOWH = pbr("yellowh", (1.0, 0.72, 0.02), 0.3, 0.0, 0.25)
CACT = pbr("cactus", (0.03, 0.42, 0.10), 0.7, 0.0, 0.12)
SAND = pbr("sand", (1.0, 0.34, 0.015), 0.9, 0.0, 0.10)
WOOD = pbr("wood", (0.55, 0.20, 0.04), 0.55, 0.0, 0.06)
WEED = pbr("weed", (0.60, 0.36, 0.10), 0.8, 0.0, 0.2)
WHITE_E = emat((1, 1, 1), 1.2, "whiteE")
PLATE = emat((0.012, 0.012, 0.02), 1.0, "plate")
YTXT = emat((1.0, 0.72, 0.0), 1.6, "ytxt"); WTXT = emat((1, 1, 1), 1.35, "wtxt"); RTXT = emat((1.0, 0.04, 0.02), 1.5, "rtxt"); GTXT = emat((0.15, 1.0, 0.3), 1.3, "gtxt")
# ------------------------------------------------ geometry helpers
def link(o): s.collection.objects.link(o); return o
def empty(name, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None); link(e); e.location = loc; return e
def child(o, p): o.parent = p; return o          # children are authored in the parent's LOCAL coordinates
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
def stitches(path, y, parent=None, dash=0.055, gap=0.030, thick=0.016, mat=STITCH):
    """dashed stitching along a polyline of (x, z) points; returns the dash objects in path order"""
    objs = []; acc = 0.0
    for (x0, z0), (x1, z1) in zip(path, path[1:]):
        L = math.hypot(x1 - x0, z1 - z0); ang = math.atan2(z1 - z0, x1 - x0)
        while acc + dash <= L:
            u = (acc + dash / 2) / L; o = box((x0 + (x1 - x0) * u, y, z0 + (z1 - z0) * u), (dash, 0.008, thick), mat, (0, -ang, 0))
            if parent: child(o, parent)
            objs.append(o); acc += dash + gap
        acc = max(0.0, acc - L)
    return objs
def bez(p0, p1, p2, n=24):
    return [(((1 - t) ** 2) * p0[0] + 2 * (1 - t) * t * p1[0] + t * t * p2[0], ((1 - t) ** 2) * p0[1] + 2 * (1 - t) * t * p1[1] + t * t * p2[1]) for t in (i / n for i in range(n + 1))]
def key_scale(o, pts):
    base = o.scale.copy()
    for f, k in pts: o.scale = (base[0] * k, base[1] * k, base[2] * k); o.keyframe_insert("scale", frame=f)
    o.scale = base
def key(ob, f, loc=None, rot=None):
    if loc is not None: ob.location = loc; ob.keyframe_insert("location", frame=f)
    if rot is not None: ob.rotation_euler = rot; ob.keyframe_insert("rotation_euler", frame=f)
def hide_show(o, t_hide=None, t_show=None):
    if t_show is not None:
        f = fr(t_show); key_scale(o, [(1, 0.001), (f - 1, 0.001), (f, 1.0)])
    if t_hide is not None:
        f = fr(t_hide); key_scale(o, [(1, 1.0), (f - 1, 1.0), (f, 0.001)])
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
ALU = pbr("alu", (0.78, 0.80, 0.86), 0.26, 1.0, 0.03)
ALU_D = pbr("aluD", (0.50, 0.53, 0.62), 0.34, 1.0, 0.03)
IRON = pbr("iron", (0.045, 0.05, 0.07), 0.42, 0.8)
CONC = pbr("conc", (0.55, 0.50, 0.42), 0.85, 0.0, 0.06)
WATER = pbr("water", (0.0, 0.25, 0.95), 0.12, 0.0, 0.35)
FOAM = pbr("foam", (0.85, 0.95, 1.0), 0.4, 0.0, 0.6)
SODA = pbr("soda", (1.0, 0.27, 0.0), 0.25, 0.0, 0.30)
GLOWG = emat((1.0, 0.62, 0.0), 2.2, "glowg")
ARROW = emat((1.0, 0.92, 0.05), 1.5, "arrow")
SICK = pbr("sick", (0.20, 0.85, 0.10), 0.5, 0.0, 0.35)
def noise_bump(m, scale=60.0, strength=0.15):
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]; tc = nt.nodes.new("ShaderNodeTexCoord")
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = scale
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = strength; bp.inputs["Distance"].default_value = 0.02
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"]); nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"]); return m
noise_bump(CONC, 25.0, 0.6); noise_bump(IRON, 45.0, 0.4)
ARROW_UNUSED = None
R = 0.5
# ------------------------------------------------ face (authored facing -y on a cylinder of radius rad)
def make_face(parent, name, zc=0.86, rad=R, k=1.0):
    g = empty(name, (0, 0, zc)); child(g, parent); parts = {"eyes": {}, "mouth": {}}
    def Y(x, off): return -math.sqrt(max(rad * rad - x * x, 0.01)) - off if rad < 5 else -off
    for n in ("open", "happy", "x", "smug"): parts["eyes"][n] = empty(name + "_e" + n); child(parts["eyes"][n], g)
    for n in ("smile", "open", "ouch", "grin", "sick"): parts["mouth"][n] = empty(name + "_m" + n); child(parts["mouth"][n], g)
    E, Mo = parts["eyes"], parts["mouth"]
    for sx in (-1, 1):
        ex = sx * 0.165 * k; ey = Y(ex, 0.0)
        for st in ("open", "smug"):
            child(sph((ex, ey, 0.06), 0.135 * k, EYEW, (1, 0.45, 1.12)), E[st])
            child(sph((ex - sx * 0.018 * k, ey - 0.062 * k, 0.045 if st == "open" else 0.02), 0.072 * k, INK, (1, 0.45, 1.1)), E[st])
            child(sph((ex - sx * 0.018 * k + 0.028 * k, ey - 0.098 * k, 0.085 if st == "open" else 0.05), 0.022 * k, EYEW), E[st])
        child(box((ex, ey - 0.085 * k, 0.135 * k), (0.29 * k, 0.04, 0.10 * k), LABEL, (0, D2R(-7 * sx), 0), 0.02), E["smug"])
        child(box((ex, ey - 0.108 * k, 0.082 * k), (0.29 * k, 0.012, 0.028 * k), INK, (0, D2R(-7 * sx), 0)), E["smug"])
        for i in range(9):
            a = D2R(15 + i * 18.75); child(sph((ex - 0.105 * k * math.cos(a), ey - 0.02, 0.02 + 0.09 * k * math.sin(a)), 0.028 * k, INK), E["happy"])
        for sg in (-1, 1): child(box((ex, ey - 0.02, 0.06), (0.22 * k, 0.016, 0.048 * k), INK, (0, D2R(40 * sg), 0)), E["x"])
        child(box((ex * 1.05, Y(ex, 0.03), 0.265 * k), (0.17 * k, 0.02, 0.042 * k), INK, (0, D2R(17 * sx), 0), 0.01), g)
        child(sph((sx * 0.30 * k, Y(sx * 0.30 * k, -0.005), -0.10 * k), 0.062 * k, CHEEK, (1, 0.3, 0.7)), g)
    for i in range(13):
        a = D2R(203 + i * 11.2); x = 0.15 * k * math.cos(a); child(sph((x, Y(x, 0.005), -0.09 * k + 0.12 * k * math.sin(a)), 0.028 * k, INK), Mo["smile"])
    child(sph((0, Y(0, -0.012), -0.19 * k), 0.125 * k, INK, (1.0, 0.3, 0.92)), Mo["open"]); child(sph((0, Y(0, 0.02), -0.25 * k), 0.066 * k, TONGUE, (1.15, 0.3, 0.55)), Mo["open"])
    child(sph((0, Y(0, -0.012), -0.17 * k), 0.15 * k, INK, (1.15, 0.28, 0.62)), Mo["grin"]); child(box((0, Y(0, 0.035), -0.12 * k), (0.25 * k, 0.015, 0.05 * k), EYEW, (0, 0, 0), 0.008), Mo["grin"])
    for i in range(6):
        x = (-0.15 + i * 0.06) * k; child(box((x, Y(x, 0.012), -0.18 * k + (0.024 if i % 2 else -0.024) * k), (0.085 * k, 0.015, 0.034 * k), INK, (0, D2R(-38 if i % 2 == 0 else 38), 0)), Mo["ouch"])
    for i in range(17):
        x = (-0.17 + i * 0.021) * k; child(sph((x, Y(x, 0.008), -0.18 * k + 0.033 * k * math.sin(i * 1.15)), 0.025 * k, INK), Mo["sick"])
    for sx in (-1, 1): child(sph((sx * 0.29 * k, Y(sx * 0.29 * k, 0.0), -0.09 * k), 0.085 * k, SICK, (1, 0.3, 0.75)), Mo["sick"])
    return g, parts
def face(parts, eyes, mouth): face_track(parts, "eyes", eyes); face_track(parts, "mouth", mouth)
def animate(o, fn, t0=0.0, t1=None):
    """fn(t) -> (loc, rot)"""
    a = max(1, fr(t0)); b = N if t1 is None else min(N, fr(t1))
    for f in range(a, b + 1):
        loc, rot = fn((f - 1) / FPS); key(o, f, loc, rot)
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
rng = random.Random(5); R = 0.5
# ------------------------------------------------ materials for this short
BODY = pbr("plugbody", (0.85, 0.015, 0.01), 0.28, 0.0, 0.16)
BODY_D = pbr("plugbodyd", (0.42, 0.0, 0.0), 0.35, 0.0, 0.12)
LABEL = BODY_D                                          # eyelids of the face use this
BRASS = pbr("brass", (1.0, 0.62, 0.12), 0.24, 1.0, 0.10)
BRASS_D = pbr("brassd", (0.10, 0.05, 0.0), 0.5, 0.3, 0.0)
PLASTIC = noise_bump(pbr("plastic", (0.92, 0.88, 0.76), 0.35, 0.0, 0.10), 40.0, 0.12)
PLASTIC_D = pbr("plasticd", (0.62, 0.56, 0.44), 0.45, 0.0, 0.06)
SLOTD = pbr("slotdark", (0.015, 0.012, 0.02), 0.7)
CORD = pbr("cord", (0.03, 0.03, 0.05), 0.4, 0.0, 0.05)
CORD_R = pbr("cordr", (0.16, 0.16, 0.22), 0.4, 0.0, 0.08)
STEEL = noise_bump(pbr("steel", (0.55, 0.58, 0.66), 0.35, 1.0, 0.04), 90.0, 0.5)
WOOD = noise_bump(pbr("wood", (0.55, 0.20, 0.04), 0.55, 0.0, 0.06), 12.0, 0.3)
RED_E = emat((1.0, 0.03, 0.01), 2.4, "rede"); RED_S = emat((1.0, 0.12, 0.02), 1.1, "reds")
WIRE_OFF = pbr("wireoff", (0.30, 0.33, 0.45), 0.35, 0.6, 0.05)
BULB_ON = pbr("bulbon", (1.0, 0.55, 0.0), 0.25, 0.0, 2.1)
BULB_OFF = pbr("bulboff", (0.42, 0.55, 0.72), 0.12, 0.1, 0.12)
BULB_LIVE = pbr("bulblive", (0.95, 0.20, 0.14), 0.15, 0.0, 0.65)
def rbox(c, sz, mat, bev=0.05, rot=(0, 0, 0), parent=None):
    o = box(c, sz, mat, rot, bev)
    if parent: child(o, parent)
    return o
def tube(pts, rad, mat, y=0.0, parent=None):
    out = []
    for (x0, z0), (x1, z1) in zip(pts, pts[1:]):
        o = cyl(((x0 + x1) / 2, y, (z0 + z1) / 2), rad, math.hypot(x1 - x0, z1 - z0) + rad * 0.5, mat, 16, (0, math.atan2(x1 - x0, z1 - z0), 0))
        if parent: child(o, parent)
        out.append(o)
    return out
# ------------------------------------------------ the plug (local z=0 at the blade tips, faces -y)
XN = 0.30                      # slot / blade centres at -XN (narrow) and +XN (wide)
def blade(parent, name, w):
    g = empty(name); child(g, parent)
    child(box((0, 0, 0.23), (w, 0.07, 0.46), BRASS, (0, 0, 0), 0.028), g)
    child(cyl((0, -0.037, 0.115), min(w * 0.22, 0.045), 0.006, BRASS_D, 20, (D2R(90), 0, 0)), g)
    return g
def make_plug(name, x0=0.0):
    root = empty(name, (x0, 0, 0))
    spin = empty(name + "_spin"); child(spin, root)
    nb = blade(spin, name + "_n", 0.13); wb = blade(spin, name + "_w", 0.36)
    nb.location = (-XN, 0, 0); wb.location = (XN, 0, 0)
    rbox((0, 0, 0.77), (1.06, 0.46, 0.68), BODY, 0.17, parent=spin)
    rbox((0, 0, 0.455), (0.98, 0.40, 0.07), BODY_D, 0.025, parent=spin)
    for i in range(3):
        for sx in (-1, 1): rbox((sx * 0.515, 0, 0.62 + i * 0.15), (0.05, 0.34, 0.055), BODY_D, 0.02, parent=spin)
    rbox((0, 0, 1.15), (0.34, 0.30, 0.12), BODY_D, 0.05, parent=spin)
    for i in range(3): child(cyl((0, 0, 1.235 + i * 0.065), 0.105 - i * 0.012, 0.045, CORD_R, 24), spin)
    pts = [(0.0, 1.40), (0.03, 1.62), (0.12, 1.84), (0.30, 2.06), (0.55, 2.24), (0.86, 2.36), (1.3, 2.44), (2.0, 2.5)]
    tube(pts, 0.066, CORD, 0.0, spin)
    for x, z_ in pts[:-1]: child(sph((x, 0, z_), 0.066, CORD), spin)
    fg, fp = make_face(spin, name + "_face", 0.80, 9.0, 1.06); fg.location = (0, -0.235, 0.80)
    return root, spin, nb, wb, fp
def swap_keys(nb, wb, keys):
    """keys = [(time, flipped)]  flipped True = wide blade on the LEFT (wrong way)"""
    for t, fl in keys:
        f = max(1, fr(t))
        for o, x in ((nb, XN if fl else -XN), (wb, -XN if fl else XN)):
            o.location = (x, 0, 0); o.keyframe_insert("location", frame=f)
# ------------------------------------------------ the socket, cut open so the slots are visible (top at z=0.55)
def make_socket(x0):
    g = empty("sock%d" % int(x0), (x0, 0, 0))
    rbox((0, 0.02, 0.055), (1.72, 0.50, 0.11), PLASTIC, 0.035, parent=g)
    for a, b in ((-0.86, -0.385), (-0.215, 0.10), (0.50, 0.86)):
        rbox(((a + b) / 2, 0.02, 0.33), (b - a, 0.50, 0.44), PLASTIC, 0.035, parent=g)
    for a, b in ((-0.385, -0.215), (0.10, 0.50)):
        rbox(((a + b) / 2, 0.21, 0.33), (b - a + 0.02, 0.08, 0.46), SLOTD, 0.0, parent=g)
        rbox((a + 0.014, 0.0, 0.25), (0.022, 0.30, 0.20), BRASS, 0.006, parent=g)
        rbox((b - 0.014, 0.0, 0.25), (0.022, 0.30, 0.20), BRASS, 0.006, parent=g)
    for sx in (-0.70, 0.70):
        child(cyl((sx, -0.24, 0.33), 0.055, 0.02, PLASTIC_D, 24, (D2R(90), 0, 0)), g)
        rbox((sx, -0.253, 0.33), (0.085, 0.008, 0.018), SLOTD, 0.0, parent=g)
    return g
def speed_lines(x0, spots, mat=None):
    g = empty("spd%d" % len(bpy.data.objects), (x0, -0.3, 0.0))
    for x, z_, ln, ang in spots: child(box((x, 0, z_), (0.035, 0.01, ln), mat or WHITE_E, (0, D2R(ang), 0)), g)
    return g
# ------------------------------------------------ sets
XA, XB, XC, XD, XE, XF, XG, XH, XI = [40.0 * i for i in range(9)]
for x0 in (XA, XB, XC, XD, XE, XF, XG, XH, XI):
    lamp((x0 - 1.7, -2.4, 3.0), 75, (1.0, 0.93, 0.82), 2.0, (D2R(50), 0, D2R(-35))); lamp((x0 + 1.9, -1.8, 1.6), 40, (0.80, 0.9, 1.0), 2.0, (D2R(75), 0, D2R(48)))
    lamp((x0 + 0.3, 1.6, 3.0), 60, (1.0, 0.85, 0.7), 1.4, (D2R(-45), 0, 0))
gradient(XA, (0.0, 0.66, 0.74), (0.0, 0.10, 0.42)); checker_floor(XA, (1.0, 0.56, 0.0), (1.0, 0.80, 0.22))
gradient(XB, (0.0, 0.55, 1.0), (0.01, 0.02, 0.40)); checker_floor(XB, (1.0, 0.56, 0.0), (1.0, 0.80, 0.22))
gradient(XC, (1.0, 0.60, 0.0), (0.90, 0.16, 0.0)); checker_floor(XC, (0.0, 0.34, 0.45), (0.05, 0.62, 0.70))
gradient(XD, (0.45, 0.82, 0.02), (0.0, 0.30, 0.08)); checker_floor(XD, (0.36, 0.05, 0.50), (0.68, 0.20, 0.75))
gradient(XE, (0.04, 0.10, 0.55), (0.005, 0.01, 0.12))
gradient(XF, (0.36, 0.02, 0.55), (0.04, 0.0, 0.18))
gradient(XG, (0.95, 0.02, 0.35), (0.30, 0.0, 0.28)); checker_floor(XG, (0.0, 0.40, 0.34), (0.45, 0.90, 0.72))
gradient(XH, (0.62, 0.05, 0.92), (0.10, 0.0, 0.42)); checker_floor(XH, (1.0, 0.56, 0.0), (1.0, 0.80, 0.22))
def floor_drop(x0):
    for o in [o for o in bpy.data.objects if o.name.startswith("o") and abs(o.location.x - x0) < 0.01 and abs(o.location.z + 0.10) < 0.01]: pass
def sparkle(x, y, z_, n, rad, length, mat=None, name="sp"):
    g = empty(name, (x, y, z_))
    for i in range(n):
        a = 2 * math.pi * i / n; child(box((rad * math.cos(a), 0, rad * math.sin(a)), (length, 0.01, 0.036), mat or WHITE_E, (0, -a, 0)), g)
    return g
def text3d(body, size, mat, loc, parent=None):
    cu = bpy.data.curves.new("t", "FONT"); cu.body = body; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.offset = size * 0.02; cu.extrude = 0.008
    o = bpy.data.objects.new("t", cu); link(o); cu.materials.append(mat); o.location = loc; o.rotation_euler = (D2R(90), 0, 0)
    if parent: child(o, parent)
    return o
def arrow(name, mat=ARROW, s_=1.0):
    g = empty(name); child(box((0, 0, 0.14 * s_), (0.07 * s_, 0.05, 0.22 * s_), mat), g)
    child(slab(name + "h", [(-0.11 * s_, 0.04 * s_), (0.0, -0.11 * s_), (0.11 * s_, 0.04 * s_)], -0.03, 0.03, mat, (0, 0, 0), 0.0), g); return g
def burst(g, t, dur=0.35):
    f = fr(t)
    keys = {1: 0.001, max(1, f - 1): 0.001, f: 0.55, f + 3: 1.15, f + int(dur * FPS): 1.3, f + int(dur * FPS) + 1: 0.001}
    if f <= 1: keys = {1: 1.0, 1 + int(dur * FPS): 1.25, 2 + int(dur * FPS): 0.001}
    for k in sorted(keys): g.scale = (keys[k],) * 3; g.keyframe_insert("scale", frame=k)
# ================ set A: frame 0 = the flipped plug slamming into the socket and bouncing (S1, S1b); set I = the same, for the loop
PER = 0.66
TILT = D2R(15)
PIVX = -XN                      # the wide blade catches on the rim above the narrow slot
def wrong_pose(u, amp=1.0, x0=0.0):
    """u = time since an impact. plug root location and rotation: tilted, narrow blade dipping into the wide slot"""
    h = 0.17 * amp * abs(math.sin(math.pi * u / PER))
    ry = TILT * (1.0 - 0.35 * min(h / 0.17, 1.0))
    wob = D2R(3.5) * math.exp(-((u % PER) * 9.0)) * math.sin((u % PER) * 46.0)
    a = ry + wob
    # keep the contact point (PIVX, z=0) on the rim at z=0.565
    px = PIVX - (PIVX * math.cos(a)); pz = 0.565 + h + PIVX * math.sin(a)
    return (x0 + px, 0.0, pz), (0, a, 0)
def squash_keys(spin, times):
    for t in times:
        f = fr(t)
        for df, sc in ((-1, (1, 1, 1)), (0, (1.10, 1.0, 0.90)), (4, (0.97, 1.0, 1.04)), (7, (1, 1, 1))):
            if f + df < 1: continue
            spin.scale = sc; spin.keyframe_insert("scale", frame=f + df)
    spin.scale = (1, 1, 1)
F0 = os.environ.get("F0", "c")
def build_wrong(x0, name, seq_fn, t0, t1):
    root, spin, nb, wb, fp = make_plug(name, x0); nb.location = (XN, 0, 0); wb.location = (-XN, 0, 0)
    make_socket(x0); animate(root, seq_fn, t0, t1); return root, spin, fp
def pose_a(t):
    u = t % PER
    if F0 == "b" and t < PER: u = t + PER * 0.5                     # frame 0 = high in the air, about to slam
    return wrong_pose(u, 1.0, XA)
rootA, spinA, fpA = build_wrong(XA, "A", pose_a, 0.0, CUT["S2"])
squash_keys(spinA, [0.0, PER, 2 * PER, 3 * PER, 4 * PER])
face(fpA, [(0.0, "x"), (0.36, "open"), (PER, "x"), (PER + 0.34, "open"), (2 * PER, "x"), (2 * PER + 0.30, "open"), (CUT["S1b"] + 0.55, "x"), (CUT["S1b"] + 0.95, "open")], [(0.0, "ouch"), (0.36, "open"), (PER, "ouch"), (PER + 0.34, "open"), (2 * PER, "ouch"), (CUT["S1b"] + 0.95, "sick")])
def impact(x0, name):
    g = empty(name, (x0 - XN, -0.34, 0.60))
    for i in range(7):
        a = D2R(5 + i * 28.3); child(box((0.30 * math.cos(a), 0, 0.30 * math.sin(a)), (0.15, 0.01, 0.034), ARROW, (0, -a, 0)), g)
    return g
def contact_star(x0, t, name):
    g = impact(x0, name); burst(g, t, 0.30); return g
for i, tk in enumerate([0.0, PER, 2 * PER, 3 * PER, 4 * PER]):
    if tk < CUT["S2"] - 0.1: contact_star(XA, tk, "st%d" % i)
spA = speed_lines(XA, [(-0.86, 1.62, 0.34, 0), (-0.74, 1.95, 0.24, 0), (0.86, 1.72, 0.30, 0), (0.74, 1.40, 0.22, 0)])
for k in range(int(CUT["S2"] / PER) + 1):
    for o in [spA]:
        a, b = fr(k * PER + 0.30), fr(k * PER + PER)
        o.scale = (1, 1, 1); o.keyframe_insert("scale", frame=max(1, a)); o.keyframe_insert("scale", frame=max(1, b))
        o.scale = (0.001,) * 3; o.keyframe_insert("scale", frame=max(1, a - 1)); o.keyframe_insert("scale", frame=b + 1); o.scale = (1, 1, 1)
_bd = gradient(XA, (0.72, 0.04, 0.90), (0.12, 0.0, 0.40)); _bd.location = (XA, 3.1, 1.0); vis_window(_bd, CUT["S1b"], CUT["S2"] - 0.02)
# ================ set B: the turn (S2) and CLICK (S2b)
rootB, spinB, nbB, wbB, fpB = make_plug("B", XB); sockB = make_socket(XB)
t_click = t_click_w
t_turn0 = CUT["S2"] + 0.15; t_turn1 = t_turn0 + 0.55; t_mid = (t_turn0 + t_turn1) / 2
swap_keys(nbB, wbB, [(0.0, True), (t_mid - 1.0 / FPS, True), (t_mid, False), (END_T, False)])
def pose_b(t):
    if t < t_turn0:
        return wrong_pose((t - CUT["S2"]) * 0.6, 0.35, XB)
    if t < t_turn1:
        u = ease((t - t_turn0) / (t_turn1 - t_turn0))
        p, r = wrong_pose(0.0, 1.0, XB)
        return (XB + (p[0] - XB) * (1 - u), 0, lerp([p[2]], [0.86], u)[0] + 0.18 * math.sin(u * math.pi)), (0, r[1] * (1 - u), 0)
    if t < t_click - 0.12: return (XB, 0, 0.86 + 0.03 * math.sin((t - t_turn1) * 9)), (0, 0, 0)
    u = min(1.0, (t - (t_click - 0.12)) / 0.12)
    z_ = 0.86 - (0.86 - 0.115) * u * u
    after = max(0.0, t - t_click)
    return (XB, 0, z_ + 0.035 * math.exp(-after * 9) * abs(math.sin(after * 30))), (0, 0, 0)
def dance(t):
    """after the click the whole pair does a happy hop dance: (height, tilt)"""
    u = t - (t_click + 0.50)
    if u <= 0: return 0.0, 0.0
    return 0.20 * abs(math.sin(math.pi * u / 0.38)), D2R(7) * math.sin(math.pi * u / 0.38)
def pose_bd(t):
    (x, y, z_), (rx, ry, rz) = pose_b(t); h, a = dance(t)
    return (x + z_ * math.sin(a), y, z_ * math.cos(a) + h), (rx, ry + a, rz)
animate(rootB, pose_bd, CUT["S2"], CUT["S3"])
animate(sockB, lambda t: ((XB, 0.0, dance(t)[0]), (0, dance(t)[1], 0)), CUT["S2"], CUT["S3"])
for f in range(fr(t_turn0), fr(t_turn1) + 1):
    u = ease((f - fr(t_turn0)) / max(1, fr(t_turn1) - fr(t_turn0)))
    k = math.cos(u * 2 * math.pi)                      # a fast turn around: squeeze through the side-on view, blades swap in the middle
    spinB.scale = (max(0.16, abs(k)), 1, 1); spinB.keyframe_insert("scale", frame=f)
spinB.scale = (1, 1, 1)
face(fpB, [(0.0, "open"), (t_click, "happy"), (t_click + 0.75, "smug")], [(0.0, "ouch"), (t_turn1, "open"), (t_click, "grin")])
swirl = empty("swirl", (XB, -0.1, 1.45))
for i in range(22):
    a = D2R(i * 12.5); child(sph((0.88 * math.cos(a), 0.0, 0.22 * math.sin(a)), 0.016 + i * 0.0018, WHITE_E, (1, 1, 1), 10, 6), swirl)
vis_window(swirl, t_turn0, t_turn1)
popB = sparkle(XB, -0.40, 0.75, 14, 0.74, 0.22, ARROW, "popB"); burst(popB, t_click, 0.45)
ringB = torus((XB, -0.05, 0.03), 1.05, 0.040, GLOWG); burst(ringB, t_click + 0.03, 0.8)
for i, (sx, zz) in enumerate(((-0.86, 1.50), (0.88, 1.20), (0.80, 1.80))): pop_in(sparkle(XB + sx, -0.3, zz, 8, 0.11, 0.10, WHITE_E, "bs%d" % i), t_click + 0.2 + i * 0.14, 1.5)
# ================ set C: only one way (S3) - lifted out, a yellow frame marks the fat blade and the fat slot
rootC, spinC, nbC, wbC, fpC = make_plug("C", XC); make_socket(XC)
t_fat = W_("b2", "fat", 0.3); t_slot = W_("b2", "slot", 1.3)
animate(rootC, lambda t: ((XC, 0, 0.115 + 0.66 * ease((t - CUT["S3"]) / 0.35) - 0.66 * ease((t - t_slot + 0.05) / 0.28)), (0, 0, 0)), CUT["S3"], CUT["S4"])
face(fpC, [(0.0, "smug"), (t_slot + 0.2, "happy")], [(0.0, "grin")])
def frame_box(name, cx, cz, w, h, mat, t0, th=0.035, y=-0.30):
    g = empty(name, (cx, y, cz))
    for dx, dz, sx, sz in ((0, h / 2, w, th), (0, -h / 2, w, th), (-w / 2, 0, th, h), (w / 2, 0, th, h)): child(box((dx, 0, dz), (sx, 0.01, sz), mat), g)
    pop_in(g, t0, 1.25); return g
lift = lambda t: 0.115 + 0.66 * ease((t - CUT["S3"]) / 0.35) - 0.66 * ease((t - t_slot + 0.05) / 0.28)
tagF = empty("tagF"); child(box((0, 0.01, 0), (0.50, 0.01, 0.24), PLATE, (0, 0, 0), 0.0), tagF); text3d("FAT", 0.21, YTXT, (0, -0.005, 0), tagF)
ar = arrow("arF", ARROW, 1.3); child(ar, tagF); ar.location = (-0.40, 0, -0.17); ar.rotation_euler = (0, D2R(50), 0)
animate(tagF, lambda t: ((XC + 0.72, -0.30, lift(t) + 0.55 + 0.04 * math.sin(t * 9)), (0, 0, 0)), CUT["S3"], CUT["S4"])
glow = box((XC + XN, 0.158, 0.33), (0.40, 0.01, 0.44), emat((0.1, 1.0, 0.25), 1.6, "slotg"), (0, 0, 0), 0.0); vis_window(glow, t_fat, CUT["S4"])
ck = empty("ck", (XC - 0.50, -0.35, 1.42)); tube([(-0.20, 0.02), (-0.05, -0.14), (0.25, 0.21)], 0.055, GTXT, 0.0, ck); pop_in(ck, t_slot + 0.28, 1.4)
clk = sparkle(XC, -0.4, 0.62, 12, 0.72, 0.20, ARROW, "clkC"); burst(clk, t_slot + 0.23, 0.35)
# ================ sets E (S4, S4b) and F (S5, S5b): the wiring cut open. plug -> two wires -> switch (left) -> lamp with a face
def wiring(x0, flipped, name):
    """returns (lamp parts, plug face, switch lever)"""
    root, spin, nb, wb, fp = make_plug(name, x0); root.scale = (0.56,) * 3; root.location = (x0, 0, 0.24)
    for o in list(spin.children):
        if o.type == "MESH" and o.data.materials and o.data.materials[0] == CORD: o.hide_render = True
    if flipped: nb.location = (XN, 0, 0); wb.location = (-XN, 0, 0)
    left = [(x0 - 0.16, 0.92), (x0 - 0.30, 1.00), (x0 - 0.66, 1.03), (x0 - 0.66, 1.07)]
    left_up = [(x0 - 0.66, 1.27), (x0 - 0.66, 1.33), (x0 - 0.45, 1.38), (x0 - 0.20, 1.38)]
    right = [(x0 + 0.16, 0.92), (x0 + 0.30, 1.00), (x0 + 0.66, 1.03), (x0 + 0.66, 1.33), (x0 + 0.45, 1.38), (x0 + 0.20, 1.38)]
    for p in (left, left_up, right):
        tube(p, 0.040, WIRE_OFF, 0.04)
        for x, z_ in p: sph((x, 0.04, z_), 0.040, WIRE_OFF)
    for z_ in (1.07, 1.27):
        sph((x0 - 0.66, -0.01, z_), 0.085, BRASS)
    lever = empty(name + "_lever", (x0 - 0.66, -0.07, 1.07))
    child(box((0, 0, 0.12), (0.095, 0.06, 0.27), STEEL, (0, 0, 0), 0.025), lever)
    child(sph((0, 0, 0.27), 0.08, BODY), lever)
    # lamp
    rbox((x0, 0, 1.36), (0.46, 0.34, 0.14), STEEL, 0.04)
    for i in range(3): torus((x0, 0, 1.42 + i * 0.055), 0.165, 0.028, STEEL)
    bulbs = {}
    for k, mat in (("on", BULB_ON), ("off", BULB_OFF), ("live", BULB_LIVE)):
        g = empty(name + "_b" + k, (x0, 0, 1.91))
        child(sph((0, 0, 0), 0.40, mat, (1, 0.8, 1), 40, 24), g); child(cyl((0, 0, -0.33), 0.19, 0.20, mat, 32), g)
        bulbs[k] = g
    fg, lf = make_face(empty(name + "_lf", (x0, 0, 0)), name + "_lface", 1.92, 9.0, 0.90); fg.location = (0, -0.325, 1.92)
    return bulbs, lf, fp, lever
def show_only(bulbs, keys):
    for k, g in bulbs.items():
        last = None
        for t, st in keys:
            f = max(1, fr(t)); v = 1.0 if st == k else 0.001
            if last is not None and f - 1 >= 1: g.scale = (last,) * 3; g.keyframe_insert("scale", frame=f - 1)
            g.scale = (v,) * 3; g.keyframe_insert("scale", frame=f); last = v
def lever_keys(lever, keys):
    for t, ang in keys: lever.rotation_euler = (0, D2R(ang), 0); lever.keyframe_insert("rotation_euler", frame=max(1, fr(t)))
def flow(x0, pts, t_start, t_full, t_end, mat=RED_E, rad=0.058):
    """red 'hot' glow that travels along pts from t_start to t_full, visible until t_end, with beads running along it"""
    segs = list(zip(pts, pts[1:])); total = sum(math.hypot(b[0] - a[0], b[1] - a[1]) for a, b in segs); acc = 0.0
    for a, b in segs:
        L = math.hypot(b[0] - a[0], b[1] - a[1]); n = max(1, int(L / 0.07))
        for i in range(n):
            p = (a[0] + (b[0] - a[0]) * i / n, a[1] + (b[1] - a[1]) * i / n); q = (a[0] + (b[0] - a[0]) * (i + 1) / n, a[1] + (b[1] - a[1]) * (i + 1) / n)
            ts = t_start + (t_full - t_start) * (acc + L * i / n) / total
            for o in tube([p, q], rad, mat, -0.02): vis_window(o, ts, t_end)
        acc += L
    def along(d):
        for a, b in segs:
            L = math.hypot(b[0] - a[0], b[1] - a[1])
            if d <= L: return a[0] + (b[0] - a[0]) * d / L, a[1] + (b[1] - a[1]) * d / L
            d -= L
        return pts[-1]
    for k in range(5):
        bead = sph((pts[0][0], -0.10, pts[0][1]), 0.045, WHITE_E, (1, 1, 1), 10, 6)
        for f in range(max(1, fr(t_full)), min(N, fr(t_end)) + 1):
            t = (f - 1) / FPS; d = (((t - t_full) * 0.9 + k / 5.0) % 1.0) * total; x, z_ = along(d); key(bead, f, (x, -0.10, z_))
        vis_window(bead, t_full, t_end)
def hot_tag(x, z_, t, t_end, name):
    g = empty(name, (x, -0.32, z_)); child(box((0, 0.01, 0), (0.40, 0.01, 0.20), PLATE, (0, 0, 0), 0.0), g); text3d("HOT", 0.17, RTXT, (0, -0.005, 0), g)
    vis_window(g, t, t_end); return g
# S4 / S4b
bE, lfE, pfE, levE = wiring(XE, False, "E")
tguard = t_switch
halo = sparkle(XE, 0.1, 1.91, 14, 0.62, 0.20, GLOWG, "halo"); vis_window(halo, CUT["S4"] + 1.2, tguard - 0.02)
L_UP_E = [(XE - 0.16, 0.92), (XE - 0.30, 1.00), (XE - 0.66, 1.03), (XE - 0.66, 1.07)]
L_TOP_E = [(XE - 0.66, 1.07), (XE - 0.66, 1.33), (XE - 0.45, 1.38), (XE - 0.20, 1.38)]
flow(XE, L_UP_E, CUT["S4"] + 0.05, CUT["S4"] + 0.75, CUT["S5"] - 0.02)
flow(XE, L_TOP_E, CUT["S4"] + 0.75, CUT["S4"] + 1.25, tguard - 0.02)
lever_keys(levE, [(0.0, 0), (tguard - 0.14, 0), (tguard + 0.02, -58), (tguard + 0.12, -48)])
show_only(bE, [(0.0, "off"), (CUT["S4"] + 1.2, "on"), (tguard, "off")])
face(lfE, [(0.0, "open"), (CUT["S4"] + 1.25, "happy"), (tguard, "open"), (tguard + 0.5, "happy")], [(0.0, "smile"), (CUT["S4"] + 1.25, "grin"), (tguard, "open"), (tguard + 0.5, "smile")])
face(pfE, [(0.0, "open"), (tguard, "smug")], [(0.0, "open"), (tguard, "grin")])
hot_tag(XE - 0.66, 0.84, CUT["S4"] + 0.25, CUT["S5"], "hotE")
g_guard = frame_box("guard", XE - 0.66, 1.16, 0.46, 0.48, GTXT, tguard + 0.08, 0.035, -0.30)
# S5 / S5b : flipped, the hot side runs straight up the other wire into the lamp
bF, lfF, pfF, levF = wiring(XF, True, "F")
toff = t_off; tlive = t_live
R_F = [(XF + 0.16, 0.92), (XF + 0.30, 1.00), (XF + 0.66, 1.03), (XF + 0.66, 1.33), (XF + 0.45, 1.38), (XF + 0.20, 1.38)]
LB_F = [(XF - 0.20, 1.38), (XF - 0.45, 1.38), (XF - 0.66, 1.33), (XF - 0.66, 1.27)]
lever_keys(levF, [(0.0, 0), (toff - 0.14, 0), (toff + 0.02, -58), (toff + 0.12, -48)])
flow(XF, R_F, CUT["S5"] + 0.05, CUT["S5"] + 0.65, CUT["S6"])
flow(XF, LB_F, tlive - 0.25, tlive, CUT["S6"])
show_only(bF, [(0.0, "on"), (toff, "off"), (tlive, "live")])
face(lfF, [(0.0, "happy"), (toff, "happy"), (tlive, "x"), (tlive + 0.8, "open")], [(0.0, "grin"), (toff, "smile"), (tlive, "ouch"), (tlive + 0.8, "open")])
face(pfF, [(0.0, "open")], [(0.0, "open"), (tlive, "ouch")])
hot_tag(XF + 0.66, 0.84, CUT["S5"] + 0.2, CUT["S6"], "hotF")
for i, (sx, zz) in enumerate(((-0.55, 2.16), (0.56, 2.20), (-0.60, 1.66), (0.60, 1.68))):
    z_ = sparkle(XF + sx, -0.2, zz, 6, 0.11, 0.11, ARROW, "zap%d" % i)
    for f in range(1, N + 1):
        t = (f - 1) / FPS; on = tlive <= t < CUT["S6"]
        k = (1.25 if (f // 3 + i) % 2 else 0.6) if on else 0.001
        z_.scale = (k,) * 3; z_.keyframe_insert("scale", frame=f)
# ================ set G: the gag - a file comes for the fat blade (S6)
rootG, spinG, nbG, wbG, fpG = make_plug("G", XG)
tfile = t_file; tdown = t_down
fil = empty("file")
child(box((0.36, 0, 0), (0.72, 0.09, 0.14), STEEL, (0, 0, 0), 0.02), fil)
for i in range(13): child(box((0.05 + i * 0.052, -0.048, 0), (0.014, 0.012, 0.15), IRON, (0, D2R(35), 0)), fil)
child(box((0.93, 0, 0), (0.44, 0.15, 0.20), WOOD, (0, 0, 0), 0.07), fil); child(box((0.72, 0, 0), (0.06, 0.17, 0.17), BRASS, (0, 0, 0), 0.02), fil)
def pose_g(t):
    jump = 0.0 if t < tdown else 0.26 * math.sin(min((t - tdown) / 0.4, 1.0) * math.pi)
    sh = 0.018 * math.sin(t * 40) if CUT["S6"] + 0.35 < t < tdown else 0.0
    return (XG + sh, 0, 0.46 + jump), (0, D2R(-7) * ease((t - CUT["S6"]) / 0.4) * (1 - ease((t - tdown) / 0.2)), 0)
animate(rootG, pose_g, CUT["S6"], CUT["S7"])
def file_pose(t):
    if t < tdown:
        u = ease((t - CUT["S6"]) / 0.45); saw = 0.10 * math.sin((t - CUT["S6"]) * 16) if u >= 1 else 0.0
        return (XG + 1.6 + (0.46 - 1.6) * u + saw, -0.12, 0.66), (0, D2R(-4), 0)
    u = t - tdown
    return (XG + 0.46 + 2.6 * u, -0.12 - 0.4 * u, 0.66 + 2.4 * u - 3.0 * u * u), (0, D2R(-4) - u * 13.0, 0)
fil.scale = (1.0, 1.4, 1.5)
animate(fil, file_pose, CUT["S6"], CUT["S7"])
face(fpG, [(0.0, "open"), (CUT["S6"] + 0.55, "x"), (tdown - 0.25, "open"), (tdown, "smug")], [(0.0, "ouch"), (CUT["S6"] + 0.55, "ouch"), (tdown - 0.25, "open"), (tdown, "grin")])
for i in range(18):
    o = sph((XG + XN + 0.1, -0.2, 0.62), 0.022, ARROW, (1, 1, 1), 8, 5); vx, vz, ph = rng.uniform(-0.6, 0.9), rng.uniform(0.2, 1.2), rng.uniform(0, 0.35)
    for f in range(max(1, fr(CUT["S6"] + 0.45)), min(N, fr(tdown)) + 1):
        t = (f - 1) / FPS; u = ((t + ph) % 0.35); key(o, f, (XG + XN + 0.12 + vx * u, -0.22, 0.64 + vz * u - 2.5 * u * u))
    vis_window(o, CUT["S6"] + 0.45, tdown)
kick = sparkle(XG + 0.45, -0.4, 0.70, 12, 0.34, 0.2, WHITE_E, "kick"); burst(kick, tdown, 0.35)
# ================ set H: he stays stubborn (S7): proud hops, then set I = the slam of frame 0 (loop)
rootH, spinH, nbH, wbH, fpH = make_plug("H", XH); make_socket(XH)
animate(rootH, lambda t: ((XH, 0, 0.86 + 0.14 * abs(math.sin((t - CUT["S7"]) * 5.0))), (0, D2R(7) * math.sin((t - CUT["S7"]) * 5.0), 0)), CUT["S7"], CUT["S7b"])
face(fpH, [(0.0, "smug")], [(0.0, "grin")])
ringH = torus((XH, -0.05, 0.60), 0.80, 0.030, GLOWG, (D2R(90), 0, 0)); ringH.location = (XH, 0.5, 1.45); pop_in(ringH, CUT["S7"] + 0.1, 1.25)
for i, (sx, zz) in enumerate(((-0.88, 1.75), (0.90, 1.50), (0.82, 2.05))): pop_in(sparkle(XH + sx, -0.3, zz, 8, 0.12, 0.11, WHITE_E, "hs%d" % i), CUT["S7"] + 0.15 + i * 0.16, 1.5)
def pose_i(t):
    d = (END_T - t)                                    # mirrored in time so the last frame equals frame 0
    u = d % PER
    if F0 == "b" and d < PER: u = d + PER * 0.5
    return wrong_pose(u, 1.0, XI)
rootI, spinI, nbI, wbI, fpI = make_plug("I", XI); nbI.location = (XN, 0, 0); wbI.location = (-XN, 0, 0); make_socket(XI)
gradient(XI, (0.0, 0.66, 0.74), (0.0, 0.10, 0.42)); checker_floor(XI, (1.0, 0.56, 0.0), (1.0, 0.80, 0.22))
animate(rootI, pose_i, CUT["S7b"], END_T)
squash_keys(spinI, [END_T - k * PER for k in range(0, 3) if END_T - k * PER > CUT["S7b"] + 0.1])
face(fpI, [(0.0, "x" if F0 == "c" else "open")], [(0.0, "ouch")])
for k in range(0, 3):
    tk = END_T - k * PER
    if tk - 0.05 > CUT["S7b"]:
        g = impact(XI, "ist%d" % k)
        f = fr(tk) if k else N
        keys = {1: 0.001, f - 1: 0.001, f: 1.0, min(N, f + 9): 1.25 if k else 1.0}
        if k: keys[f + 10] = 0.001
        for kk in sorted(keys): g.scale = (keys[kk],) * 3; g.keyframe_insert("scale", frame=kk)
# ------------------------------------------------ cameras
def C(x0, p0, p1, a0, a1):
    return lambda t, u: (tuple(lerp((x0 + p0[0], p0[1], p0[2]), (x0 + p1[0], p1[1], p1[2]), u)), tuple(lerp((x0 + a0[0], a0[1], a0[2]), (x0 + a1[0], a1[1], a1[2]), u)))
A0P = {"a": (0.0, -4.10, 1.35), "b": (0.0, -4.30, 1.20), "c": (-0.55, -3.38, 1.07)}[F0]
A0A = {"a": (0.0, 0, 0.74), "b": (0.0, 0, 0.82), "c": (-0.12, 0, 0.73)}[F0]
camA = C(XA, A0P, (A0P[0], A0P[1] + 0.20, A0P[2]), A0A, A0A)
camAb = C(XA, (-0.95, -3.62, 1.45), (-0.70, -3.42, 1.35), (0.02, 0, 0.88), (0.02, 0, 0.86))
camB = C(XB, (0.0, -4.45, 1.30), (0.0, -4.20, 1.25), (0.0, 0, 0.86), (0.0, 0, 0.80))
camBb = C(XB, (0.35, -3.60, 1.00), (0.10, -3.20, 0.95), (0.0, 0, 0.66), (0.0, 0, 0.66))
camC = C(XC, (-0.35, -3.90, 1.25), (-0.12, -3.50, 1.12), (0.08, 0, 0.82), (0.08, 0, 0.74))
camE = C(XE, (0.0, -4.10, 1.35), (0.0, -3.90, 1.30), (-0.03, 0, 1.08), (-0.03, 0, 1.09))
camEb = C(XE, (-0.48, -3.80, 1.35), (-0.34, -3.55, 1.30), (-0.17, 0, 1.15), (-0.17, 0, 1.15))
camF = C(XF, (0.0, -4.10, 1.35), (0.0, -3.90, 1.30), (0.03, 0, 1.08), (0.03, 0, 1.09))
camFb = C(XF, (0.26, -4.00, 1.55), (0.12, -3.70, 1.55), (0.02, 0, 1.17), (0.02, 0, 1.19))
camG = C(XG, (0.25, -4.05, 1.20), (0.12, -3.70, 1.15), (0.14, 0, 0.92), (0.10, 0, 0.92))
camH = C(XH, (-0.30, -4.40, 0.75), (-0.10, -4.00, 0.75), (0.0, 0, 1.28), (0.0, 0, 1.30))
P1 = tuple(A0A[i] + (A0P[i] - A0A[i]) * 1.035 for i in range(3))        # cancels the assembler's 1.035 drift zoom: last frame = frame 0
camZ = C(XI, (0.45, -4.7, 1.90), P1, A0A, A0A)
SH = {n: (f_, 35) for n, f_ in (("S1", camA), ("S1b", camAb), ("S2", camB), ("S2b", camBb), ("S3", camC), ("S4", camE), ("S4b", camEb), ("S5", camF), ("S5b", camFb), ("S6", camG), ("S7", camH), ("S7b", camZ))}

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
# ------------------------------------------------ plates (camera space: always on screen, never behind the hero)
PD = 0.9                                                                  # distance in front of the lens
def plate(shot, lines, t0, t1, y_frac, mats, max_w=0.74, line_h=0.052, pop=True):
    """lines = list of strings; y_frac = screen height of the block centre measured from the top"""
    cam = CAMS[shot]; lens = SH[shot][1]; hh = PD * 18.0 / lens; hw = PD * 10.125 / lens
    a, b = SHOT[shot]; f0 = max(a, fr(t0)); f1 = min(b, fr(t1))
    if f1 <= f0: return
    g = empty("pl_%s_%d" % (shot, f0)); g.parent = cam; g.location = (0, (0.5 - y_frac) * 2 * hh, -PD)
    lh = line_h * 2 * hh; objs = []; widest = 0.0
    for i, txt in enumerate(lines):
        cu = bpy.data.curves.new("q", "FONT"); cu.body = txt; cu.size = lh; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.offset = lh * 0.018
        ob = bpy.data.objects.new("q", cu); link(ob); cu.materials.append(mats[i]); objs.append(ob)
    bpy.context.view_layer.update(); widest = max(o.dimensions.x for o in objs)
    k = min(1.0, max_w * 2 * hw / max(widest, 1e-6)); step = lh * 1.12 * k
    for i, ob in enumerate(objs):
        ob.data.size = lh * k; ob.data.offset = lh * k * 0.018; ob.parent = g; ob.location = (0, step * ((len(lines) - 1) / 2 - i), 0.001)
    bw = min(widest * k + 0.09 * hw * 2, 0.90 * 2 * hw); bh = step * len(lines) + lh * 0.45 * k
    bg = box((0, 0, -0.004), (bw, bh, 0.002), PLATE, (0, 0, 0), 0.0); bg.parent = g
    md = bg.modifiers.new("bev", "BEVEL"); md.width = bh * 0.22; md.segments = 4; md.affect = "VERTICES" if False else "EDGES"
    keys = [(1, 0.001), (max(1, f0 - 1), 0.001)] + ([(f0, 0.6), (f0 + 3, 1.12), (f0 + 6, 1.0)] if pop and f0 > 1 else [(f0, 1.0)]) + [(f1, 1.0), (f1 + 1, 0.001)]
    seen = {}
    for f, v in keys: seen[f] = v
    for f in sorted(seen): g.scale = (seen[f],) * 3; g.keyframe_insert("scale", frame=f)
Q = ["WHY IS ONE SIDE OF", "A PLUG BIGGER?"]
for _sh in ("S1", "S7b"): plate(_sh, Q, 0.0, END_T, 0.125, [WTXT, YTXT], 0.82, 0.046, pop=False)
plate("S1b", ["WRONG WAY!"], 0.0, END_T, 0.135, [RTXT], 0.78, 0.062)
plate("S2", ["TURN HIM..."], 0.0, END_T, 0.135, [WTXT], 0.66, 0.062)
plate("S2b", ["CLICK!"], t_click_w, END_T, 0.14, [GTXT], 0.55, 0.075)
plate("S3", ["ONLY ONE WAY"], CUT["S3"] + 0.1, END_T, 0.135, [YTXT], 0.80, 0.060)
plate("S4", ["SKINNY = HOT"], CUT["S4"] + 0.3, END_T, 0.125, [RTXT], 0.76, 0.058)
plate("S4b", ["SWITCH BLOCKS IT"], t_switch + 0.1, END_T, 0.135, [GTXT], 0.82, 0.056)
plate("S5", ["BACKWARDS?"], CUT["S5"] + 0.1, END_T, 0.125, [YTXT], 0.70, 0.060)
plate("S5b", ["OFF..."], 0.0, t_live - 0.04, 0.135, [WTXT], 0.55, 0.070, pop=False)
plate("S5b", ["STILL LIVE!"], t_live, END_T, 0.135, [RTXT], 0.78, 0.070)
plate("S6", ["NEVER FILE IT!"], CUT["S6"] + 0.45, END_T, 0.135, [RTXT], 0.80, 0.062)

s.frame_start, s.frame_end = 1, N
print("BUILD_DONE", round(time.time() - _T0, 1), "objects", len(bpy.data.objects), flush=True)
if mode == "stills":
    os.makedirs(out, exist_ok=True)
    for f in (int(x) for x in sys.argv[6:]):
        _a = time.time(); s.frame_set(f); s.render.filepath = f"{out}/s_{f:04d}.png"; bpy.ops.render.render(write_still=True); print("STILL", f, round(time.time() - _a, 1), flush=True)
else:
    a = int(sys.argv[6]) if len(sys.argv) > 6 else 1; b = int(sys.argv[7]) if len(sys.argv) > 7 else N
    os.makedirs(out, exist_ok=True); s.render.use_overwrite = False; z.render(out, start=a, end=b, step=1, prefix="f_")

