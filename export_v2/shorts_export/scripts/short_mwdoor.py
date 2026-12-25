"""Short (ShoeBilly 12:30 ET slot, 2026-12-25): why do microwave doors have holes? Everyday Object Secrets #6. Bet SB-1.
Fully procedural. Hero = a fat microwave wave with a face who cannot fit through the screen. usage: short_mwdoor.py plan | stills <out> <w> <h> <spp> <frames..> | anim ..."""
import sys, os, json, math, re, random, time
_T0 = time.time()
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
FPS = 30; VO = os.environ.get("VO_DIR", "mwdoor_vo")
T = {t["id"]: t for t in json.load(open(f"{VO}/timings.json"))}; WD = json.load(open(f"{VO}/words.json"))
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
def fr(t): return int(round(t * FPS)) + 1
def W_(line, c, dflt=0.3):
    a = T[line]["start"] - 0.05
    for x in WD:
        if norm(x["w"]) == c and a - 1e-6 <= x["s"] <= T[line]["end"] + 0.3: return x["s"]
    print("word fallback", line, c); return T[line]["start"] + dflt
END_T = T["end"]["end"] + 0.80; N = fr(END_T)
t_are = W_("hook", "are", 1.7); t_but = T["b1"]["start"]; t_squeeze = W_("b1", "squeeze", 2.0)
t_bonk_w = W_("b2", "bonk", 2.2); t_slips = W_("b3", "slips", 1.4); t_shows = W_("b3", "shows", 2.6)
t_nice = W_("b4", "nice", 1.8); t_body = W_("b5", "bodyguard", 1.4); t_and = W_("end", "and", 1.3)
RAW = [("S1", 0.0), ("S1b", max(t_are - 0.08, 1.5)), ("S2", min(max(t_but - 0.30, 2.8), 3.7)), ("S2b", min(max(t_squeeze - 0.75, 4.3), 4.7)),
       ("S3", T["b2"]["start"] - 0.08), ("S3b", t_bonk_w - 0.15), ("S4", T["b3"]["start"] - 0.08), ("S4b", t_slips - 0.10),
       ("S5", T["b4"]["start"] - 0.08), ("S5b", t_nice - 0.22), ("S6", T["b5"]["start"] - 0.08),
       ("S7", T["end"]["start"] - 0.08), ("S7b", t_and - 0.08)]
CUTS = []; _prev = -1.0
for n, t in RAW:
    t = t if _prev < 0 else max(t, _prev + 0.75); CUTS.append((n, t)); _prev = t
CUT = dict(CUTS); ORDER = [n for n, _ in CUTS]; SHOT = {}
for i, n in enumerate(ORDER):
    SHOT[n] = (fr(CUT[n]), (fr(CUT[ORDER[i + 1]]) - 1) if i + 1 < len(ORDER) else N)
if sys.argv[1] == "plan":
    print("N", N, "dur", round(END_T, 2)); [print(n, a, b, round((b - a + 1) / FPS, 2), "s", "start_s", round((a - 1) / FPS, 2)) for n, (a, b) in SHOT.items()]
    tb = CUT["S2b"] + 0.06; tb2 = CUT["S5b"] + 0.12
    os.makedirs("out", exist_ok=True)
    json.dump({"order": ORDER, "shots": {n: list(SHOT[n]) for n in ORDER}, "glows": [CUT["S4"] + 0.35, CUT["S6"] + 0.4],
               "nums": [0.02, tb, CUT["S3"] + 0.3, tb2],
               "zoom": [[tb, 0.16, 1.06], [CUT["S3"] + 0.3, 0.16, 1.07], [tb2, 0.16, 1.07]], "shake": [], "whip": [n for n in ORDER[1:] if n not in ("S2b", "S5b", "S7b")],
               "boom": END_T - 0.12, "cuts": [SHOT[n][0] for n in ORDER], "demo": [round(CUT["S2"] + 0.1, 2), 2.4]}, open("out/smwdoor_meta.json", "w")); sys.exit()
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
# ------------------------------------------------ the perforated screen (real holes, x-z plane, front at y=0)
def mesh_panel(name, w, h, nx, nz, hr, mat=MESHM, depth=0.035):
    bm = bmesh.new(); cw, ch = w / nx, h / nz; n = 24
    for i in range(nx):
        for j in range(nz):
            cx, cz = -w / 2 + cw * (i + 0.5), -h / 2 + ch * (j + 0.5)
            inner, outer = [], []
            for q in range(n):
                a = 2 * math.pi * (q + 0.5) / n; ca, sa = math.cos(a), math.sin(a)
                k = min((cw / 2) / max(abs(ca), 1e-9), (ch / 2) / max(abs(sa), 1e-9))
                inner.append(bm.verts.new((cx + hr * ca, 0.0, cz + hr * sa))); outer.append(bm.verts.new((cx + k * ca, 0.0, cz + k * sa)))
            for q in range(n):
                r = (q + 1) % n; bm.faces.new((inner[q], outer[q], outer[r], inner[r]))
            # square corners
            for sx in (-1, 1):
                for sz in (-1, 1):
                    cv = bm.verts.new((cx + sx * cw / 2, 0.0, cz + sz * ch / 2))
                    ang = math.atan2(sz * ch / 2, sx * cw / 2) % (2 * math.pi); q = int(ang / (2 * math.pi) * n - 0.5) % n
                    bm.faces.new((outer[q], cv, outer[(q + 1) % n]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(mat)
    o = bpy.data.objects.new(name, me); link(o); md = o.modifiers.new("so", "SOLIDIFY"); md.thickness = depth; md.offset = 0.0; return o
def frame_bars(parent, w, h, t, d, mat, y=0.0, bev=0.04):
    for sz in (-1, 1): child(box((0, y, sz * (h / 2 + t / 2)), (w + 2 * t, d, t), mat, (0, 0, 0), bev), parent)
    for sx in (-1, 1): child(box((sx * (w / 2 + t / 2), y, 0), (t, d, h), mat, (0, 0, 0), bev), parent)
# ------------------------------------------------ the hero: a fat microwave wave with a face
def make_wave(name, L=2.0, amp=0.20, rad=0.17, waves=1.5, head=0.42):
    """local: body from x=-L/2 (tail) to x=+L/2 (head), faces -y. Two shape keys make it undulate."""
    g = empty(name); nseg, nr = 56, 16
    xs = [-L / 2 + (L - 0.15) * i / nseg for i in range(nseg + 1)]
    k = 2 * math.pi * waves / L
    def env(x): return max(0.0, min(1.0, (L / 2 - 0.10 - x) / (0.45)))
    def radius(x):
        u = (x + L / 2) / L; return rad * (0.45 + 0.55 * min(1.0, u * 2.2))
    def centre(x, a, b): return env(x) * amp * (a * math.sin(k * x) + b * math.cos(k * x))
    def coords(a, b):          # rings stay in the y-z plane, so the shape is exactly linear in (a, b): no distortion when blended
        out = []
        for x in xs:
            r = radius(x) * 1.10; cz = centre(x, a, b)
            for j in range(nr):
                th = 2 * math.pi * j / nr
                out.append((x, r * math.sin(th), cz + r * 1.08 * math.cos(th)))
        return out
    bm = bmesh.new(); base = coords(0.0, 0.0); vs = [bm.verts.new(p) for p in base]
    for i in range(nseg):
        for j in range(nr):
            f = bm.faces.new((vs[i * nr + j], vs[(i + 1) * nr + j], vs[(i + 1) * nr + (j + 1) % nr], vs[i * nr + (j + 1) % nr])); f.smooth = True
    bm.faces.new([vs[j] for j in range(nr)])
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces[:]); me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(SKIN)
    body = bpy.data.objects.new(name + "_b", me); link(body); child(body, g)
    body.shape_key_add(name="Basis")
    keys = []
    for nm, ab in (("s", (1.0, 0.0)), ("c", (0.0, 1.0))):
        kb = body.shape_key_add(name=nm); kb.slider_min = -2.0; kb.slider_max = 2.0
        for i, p in enumerate(coords(*ab)): kb.data[i].co = p
        keys.append(kb)
    tailtip = sph((-L / 2, 0, 0), rad * 0.45, SKIN); child(tailtip, g)
    hd = empty(name + "_head", (L / 2, 0, 0)); child(hd, g)
    child(sph((0, 0, 0), head, SKIN_H, (1.0, 0.82, 1.0), 40, 24), hd)
    fg, parts = make_face(hd, name + "_face", -head * 0.86, head / 0.42)
    return {"g": g, "head": hd, "body": body, "keys": keys, "parts": parts, "L": L, "amp": amp, "k": k, "tail": tailtip}
def wiggle(wv, t0, t1, speed=9.0, strength=1.0):
    for f in range(max(1, fr(t0)), min(N, fr(t1)) + 1):
        ph = (f - 1) / FPS * speed; a, b = math.cos(ph) * strength, math.sin(ph) * strength
        wv["body"].data.shape_keys.key_blocks["s"].value = a; wv["body"].data.shape_keys.key_blocks["s"].keyframe_insert("value", frame=f)
        wv["body"].data.shape_keys.key_blocks["c"].value = b; wv["body"].data.shape_keys.key_blocks["c"].keyframe_insert("value", frame=f)
        x = -wv["L"] / 2; wv["tail"].location = (x, 0, wv["amp"] * (a * math.sin(wv["k"] * x) + b * math.cos(wv["k"] * x))); wv["tail"].keyframe_insert("location", frame=f)
def squash(wv, pts):
    """pts = [(time, (sx, sz))] keyed on the head"""
    for f in range(1, N + 1):
        t = (f - 1) / FPS; v = track(t, pts); wv["head"].scale = (v[0], 1.0, v[1]); wv["head"].keyframe_insert("scale", frame=f)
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
# ------------------------------------------------ props
rng = random.Random(7)
def text3d(body, size, mat, loc, parent=None):
    cu = bpy.data.curves.new("t", "FONT"); cu.body = body; cu.size = size; cu.align_x = "CENTER"; cu.align_y = "CENTER"; cu.offset = size * 0.02; cu.extrude = 0.008
    o = bpy.data.objects.new("t", cu); link(o); cu.materials.append(mat); o.location = loc; o.rotation_euler = (D2R(90), 0, 0)
    if parent: child(o, parent)
    return o
def popcorn_bag(name, face_=True):
    """local: base z=0, about 0.55 wide, 0.75 tall"""
    g = empty(name)
    for i in range(5): child(box((-0.22 + i * 0.11, 0, 0.26), (0.112, 0.26, 0.52), RED if i % 2 == 0 else PAPER, (0, 0, 0), 0.012), g)
    puffs = []
    for i in range(30):
        x, y, z_ = rng.uniform(-0.23, 0.23), rng.uniform(-0.10, 0.10), 0.53 + rng.uniform(0, 0.17)
        o = sph((x, y, z_), rng.uniform(0.055, 0.085), CORN if i % 4 else PAPER, (1, 1, 1), 10, 6); child(o, g); puffs.append(o)
    parts = None
    if face_:
        fg, parts = make_face(g, name + "_face", -0.16, 0.62); fg.location = (0, -0.16, 0.29)
    return g, parts
def popping(name, x, y, z_, t0, t1, n=14, spread=0.55, up=0.8):
    for i in range(n):
        o = sph((x, y, z_), rng.uniform(0.04, 0.065), CORN, (1, 1, 1), 10, 6); vx = rng.uniform(-1, 1) * spread; vz = rng.uniform(0.5, 1.0) * up; ph = rng.uniform(0, 0.6)
        for f in range(max(1, fr(t0)), min(N, fr(t1)) + 1):
            u = (((f - 1) / FPS + ph) % 0.6) / 0.6
            o.location = (x + vx * u, y, z_ + vz * u * 2.2 - u * u * 1.7 * up); o.keyframe_insert("location", frame=f)
        vis_window(o, t0, t1)
def light_guy(name, r=0.11):
    g = empty(name); child(sph((0, 0, 0), r, LIGHT, (1, 1, 1), 24, 14), g)
    for sx in (-1, 1): child(sph((sx * r * 0.36, -r * 0.96, r * 0.15), r * 0.17, INK, (1, 0.5, 1.3)), g)
    for i in range(7):
        a = D2R(210 + i * 20); child(sph((r * 0.42 * math.cos(a), -r * 0.95, r * 0.05 + r * 0.42 * math.sin(a)), r * 0.075, INK), g)
    for i in range(8):
        a = 2 * math.pi * i / 8; child(box((r * 1.55 * math.cos(a), 0.02, r * 1.55 * math.sin(a)), (r * 0.55, 0.012, r * 0.17), LIGHT, (0, -a, 0)), g)
    return g
def arrow(name, mat=ARROW, s_=1.0):
    g = empty(name); child(box((0, 0, 0.14 * s_), (0.07 * s_, 0.05, 0.22 * s_), mat), g)
    child(slab(name + "h", [(-0.11 * s_, 0.04 * s_), (0.0, -0.11 * s_), (0.11 * s_, 0.04 * s_)], -0.03, 0.03, mat, (0, 0, 0), 0.0), g); return g
def place(o, t0, t1, fn):
    animate(o, fn, t0, t1)
def vis_tree(g, t0, t1):
    vis_window(g, t0, t1)
# ------------------------------------------------ sets
def stage(x0, top, bottom, floor1=None, floor2=None):
    gradient(x0, bottom, top)
    if floor1: checker_floor(x0, floor1, floor2)
X = {n: 40.0 * i for i, n in enumerate(("A", "M", "B", "C", "I", "D", "E", "O", "F", "G"))}
for x0 in X.values():
    lamp((x0 - 1.7, -2.3, 2.9), 75, (1.0, 0.93, 0.82), 2.0, (D2R(50), 0, D2R(-35))); lamp((x0 + 1.9, -1.7, 1.5), 40, (0.80, 0.9, 1.0), 2.0, (D2R(75), 0, D2R(48)))
    lamp((x0 + 0.3, 1.6, 3.0), 65, (1.0, 0.85, 0.7), 1.4, (D2R(-45), 0, 0))
stage(X["A"], (0.02, 0.01, 0.30), (0.0, 0.50, 0.85), (1.0, 0.55, 0.0), (1.0, 0.82, 0.25))
stage(X["M"], (0.08, 0.0, 0.32), (0.70, 0.05, 0.75), (0.0, 0.33, 0.40), (0.25, 0.80, 0.75))
stage(X["B"], (0.0, 0.10, 0.05), (0.20, 0.85, 0.10), (0.35, 0.02, 0.45), (0.65, 0.18, 0.80))
stage(X["C"], (0.0, 0.015, 0.16), (0.0, 0.16, 0.70))
stage(X["I"], (0.55, 0.20, 0.0), (1.0, 0.62, 0.10))
stage(X["D"], (0.14, 0.0, 0.05), (0.95, 0.04, 0.22))
stage(X["E"], (0.0, 0.08, 0.14), (0.0, 0.75, 0.62), (0.75, 0.10, 0.02), (1.0, 0.45, 0.10))
stage(X["O"], (0.02, 0.02, 0.22), (0.20, 0.25, 0.95), (0.0, 0.30, 0.12), (0.30, 0.75, 0.20))
stage(X["F"], (0.20, 0.0, 0.02), (1.0, 0.30, 0.0), (0.10, 0.02, 0.30), (0.30, 0.10, 0.62))
stage(X["G"], (0.0, 0.0, 0.05), (0.06, 0.10, 0.40), (0.04, 0.10, 0.20), (0.10, 0.22, 0.36))

# ======== set A: frame 0 and the final loop. The wave slams into the door screen.
F0 = os.environ.get("F0", "a")
XA = X["A"]
wa = make_wave("wa", 1.9, 0.22, 0.17, 1.5, 0.46)
# screen wall seen at an angle on the right
wall = empty("wallA", (XA + 0.62, 0.12, 0.98))
if F0 == "a":
    wall.rotation_euler = (0, 0, D2R(-58))
    child(mesh_panel("mA", 1.56, 1.90, 8, 10, 0.074), wall); frame_bars(wall, 1.56, 1.90, 0.12, 0.14, STEEL)
    HIT = (XA + 0.29, -0.05, 1.02)
elif F0 == "b":      # face squashed flat behind the screen, seen from the front
    wall.location = (XA, -0.55, 1.02)
    child(mesh_panel("mA", 1.80, 1.80, 8, 8, 0.098), wall); frame_bars(wall, 1.80, 1.80, 0.14, 0.14, BODY)
    HIT = (XA + 0.05, -0.02, 1.02)
else:                # no screen wall: huge face smashed on glass with cracks of light
    wall.location = (XA, -0.62, 1.02)
    child(mesh_panel("mA", 2.20, 2.40, 7, 8, 0.140, MESHM, 0.02), wall)
    HIT = (XA, 0.0, 1.05)
def hit_u(t):
    """0 = squashed on the screen, 1 = bounced back"""
    if t < CUT["S1b"]:
        return track(t, [(0.0, 0.0), (0.22, 0.02), (0.55, 0.85), (0.95, 1.0), (1.20, 0.0), (1.40, 0.45)])
    d = END_T - t                       # end: wind up, then slam at the very last frame
    return track(d, [(0.0, 0.0), (0.14, 0.55), (0.40, 1.0), (0.9, 0.8)])
def pose_a(t):
    u = hit_u(t); hx, hy, hz = HIT
    if F0 == "a": hp = (hx - 0.55 * u, hy, hz + 0.10 * math.sin(u * math.pi))
    else: hp = (hx - 0.20 * u, hy + 0.40 * u, hz + 0.05 * math.sin(u * math.pi))
    tilt = D2R(-10) * (1 - u)
    return (hp[0] - wa["L"] / 2 * math.cos(tilt) if F0 == "a" else hp[0] - wa["L"] / 2, hp[1], hp[2] - (wa["L"] / 2 * math.sin(-tilt) if F0 == "a" else 0)), (0, tilt if F0 == "a" else 0, 0)
animate(wa["g"], pose_a)
wiggle(wa, 0.0, END_T, 11.0)
def sq_a(t):
    u = hit_u(t); k = max(0.0, 1.0 - u * 5.0)
    if F0 == "a": return (1.0 - 0.30 * k, 1.0 + 0.22 * k)
    return (1.0 + 0.16 * k, 1.0 - 0.10 * k)
for f in range(1, N + 1):
    v = sq_a((f - 1) / FPS); wa["head"].scale = (v[0], 1.0, v[1]); wa["head"].keyframe_insert("scale", frame=f)
face(wa["parts"], [(0.0, "x"), (0.45, "open"), (0.85, "mad"), (1.20, "x"), (CUT["S7b"], "mad"), (END_T - 0.10, "x")],
     [(0.0, "ouch"), (0.45, "open"), (0.85, "grin"), (1.20, "ouch"), (CUT["S7b"], "grin"), (END_T - 0.10, "ouch")])
# impact stars: on at frame 0, again at the second slam and on the last frame
stars = sparkle(HIT[0] + (0.34 if F0 == "a" else 0.0), -0.62, HIT[2] + 0.02, 10, 0.60 if F0 != "a" else 0.50, 0.17, ARROW, "starA")
seen = {1: 1.0, fr(0.30): 1.25, fr(0.36): 0.001, fr(1.20) - 1: 0.001, fr(1.20): 1.2, fr(1.50): 0.001, N - 3: 0.001, N - 2: 0.9, N: 1.0}
for f in sorted(seen): stars.scale = (seen[f],) * 3; stars.keyframe_insert("scale", frame=max(1, f))
# little light dots already sneaking out through the screen
for i, (dz, ph) in enumerate(((0.44, 0.0), (-0.50, 0.45), (0.14, 0.8))):
    lg = light_guy("lgA%d" % i, 0.075)
    for f in range(1, N + 1):
        t = (f - 1) / FPS; u = ((t * 0.55 + ph) if t < CUT["S2"] else ((t - END_T) * 0.55 + ph)) % 1.0
        lg.location = (XA + 0.45 + 0.85 * u, -0.70, HIT[2] + dz + 0.10 * math.sin(u * 7)); lg.keyframe_insert("location", frame=f)

# ======== set M: the whole microwave, prisoner inside (S1b)
XM = X["M"]
def microwave(x0, z0, name):
    """window 1.44 x 1.10 centred at (x0-0.18, z0); returns window centre"""
    wx = x0 - 0.18
    # shell: back, sides, top, bottom; open front window
    box((wx, 0.62, z0), (1.60, 0.06, 1.26), CAV_D)
    box((wx, 0.14, z0 - 0.62), (1.60, 0.96, 0.14), CAV, (0, 0, 0), 0.02); box((wx, 0.14, z0 + 0.62), (1.60, 0.96, 0.14), BODY, (0, 0, 0), 0.06)
    box((wx - 0.80, 0.14, z0), (0.14, 0.96, 1.38), BODY, (0, 0, 0), 0.06); box((wx + 0.98, 0.14, z0), (0.50, 0.96, 1.38), BODY, (0, 0, 0), 0.06)
    for sx, sz, px, pz in ((1.44, 0.07, 0, 0.55), (1.44, 0.07, 0, -0.55), (0.07, 1.10, -0.72, 0), (0.07, 1.10, 0.72, 0)):
        box((wx + px, -0.37, z0 + pz), (sx, 0.05, sz), STEEL, (0, 0, 0), 0.015)
    box((wx + 1.02, -0.36, z0 + 0.40), (0.30, 0.04, 0.17), SHADE, (0, 0, 0), 0.02); text3d("0:42", 0.105, GTXT, (wx + 1.02, -0.39, z0 + 0.40))
    for r in range(3):
        for c in range(2): cyl((wx + 0.95 + c * 0.14, -0.36, z0 + 0.13 - r * 0.15), 0.046, 0.04, STEEL, 20, (D2R(90), 0, 0))
    cyl((wx + 1.02, -0.37, z0 - 0.40), 0.10, 0.06, GOLD, 32, (D2R(90), 0, 0))
    for sx in (-0.6, 0.9): box((wx + sx, 0.1, z0 - 0.75), (0.22, 0.5, 0.14), BODY_D, (0, 0, 0), 0.04)
    cyl((wx, 0.1, z0 - 0.535), 0.52, 0.025, GLASS_P, 48)
    return wx
wxM = microwave(XM, 1.02, "mw1")
SEEM = pbr("seeM", (0.030, 0.035, 0.050), 0.32, 0.85, 0.02); SEEM.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.55
mp_ = mesh_panel("mM", 1.44, 1.10, 6, 5, 0.107, SEEM, 0.0); mp_.location = (wxM, -0.34, 1.02)
wm = make_wave("wm", 1.10, 0.14, 0.12, 1.5, 0.44)
def pose_m(t):
    u = t - CUT["S1b"]; press = 0.5 - 0.5 * math.cos(u * 6.0)
    return (wxM - 0.05 - wm["L"] / 2 + 0.16 * math.sin(u * 3.3), -0.02 - 0.06 * press, 1.12 + 0.10 * math.sin(u * 5.1)), (0, D2R(5) * math.sin(u * 4), 0)
animate(wm["g"], pose_m, CUT["S1b"], CUT["S2"]); wiggle(wm, CUT["S1b"], CUT["S2"], 12.0)
face(wm["parts"], [(0.0, "sad"), (CUT["S1b"] + 0.75, "mad")], [(0.0, "frown"), (CUT["S1b"] + 0.75, "open")])
bagM, bpM = popcorn_bag("bagM", False); bagM.location = (wxM + 0.40, 0.05, 0.50); bagM.scale = (0.62,) * 3
popping("popM", wxM + 0.40, -0.02, 0.92, CUT["S1b"], CUT["S2"], 10, 0.18, 0.28)

# ======== set B: wind-up, charge, BONK (S2, S2b). Screen on the right, seen at an angle.
XB_ = X["B"]
wallB = empty("wallB", (XB_ + 0.70, 0.15, 1.02)); wallB.rotation_euler = (0, 0, D2R(-52))
child(mesh_panel("mB", 1.60, 2.00, 7, 9, 0.084), wallB); frame_bars(wallB, 1.60, 2.00, 0.12, 0.14, STEEL)
wb = make_wave("wb", 1.8, 0.21, 0.165, 1.5, 0.43)
t_charge = CUT["S2b"] - 0.22; t_bonk = CUT["S2b"] + 0.06
t0b = CUT["S2"]; T_END = CUT["S2b"]
kk = ease((T_END - t0b) / (t_charge - t0b))
TRY = [(t0b, -0.05), (t0b + 0.45, 0.42), (t0b + 0.95, 0.47), (t0b + 1.13, -0.22), (T_END, -0.05 - 0.45 * kk)]
def head_b(t):
    if t < T_END:
        wob = 0.025 * math.sin(t * 55) if t0b + 0.45 < t < t0b + 0.95 else 0.0
        return (XB_ + track(t, TRY) + wob, -0.05, 1.02 + wob * 0.5), D2R(6) * kk * seg(t, t0b + 1.0, T_END)
    if t < t_charge:
        k = seg(t, CUT["S2"], t_charge); return (XB_ - 0.05 - 0.45 * k, -0.05, 1.02 + 0.05 * math.sin(t * 14) * k), D2R(6) * k
    if t < t_bonk:
        k = (t - t_charge) / (t_bonk - t_charge); return (XB_ - 0.50 + 0.89 * k * k, -0.05, 1.02), D2R(-6) * k
    u = t - t_bonk; back = ease(u / 0.45)
    return (XB_ + 0.39 - 0.89 * back, -0.05, 1.02 + 0.28 * math.sin(min(u / 0.6, 1) * math.pi) - 0.12 * seg(u, 0.4, 1.0)), D2R(26) * math.sin(min(u / 1.2, 1) * math.pi)
def pose_b(t):
    hp, ti = head_b(t); h = wb["L"] / 2
    return (hp[0] - h * math.cos(ti), hp[1], hp[2] + h * math.sin(ti)), (0, ti, 0)
animate(wb["g"], pose_b, CUT["S2"], CUT["S3"]); wiggle(wb, CUT["S2"], CUT["S3"], 16.0)
OLDSQ = [(0.0, (1.0, 1.0)), (t_charge, (0.94, 1.06)), (t_bonk - 0.05, (1.15, 0.90)), (t_bonk, (0.58, 1.40)), (t_bonk + 0.10, (0.62, 1.34)), (t_bonk + 0.32, (1.08, 0.94)), (t_bonk + 0.5, (1.0, 1.0))]
NEWSQ = [(t0b, (1.0, 1.0)), (t0b + 0.45, (1.0, 0.95)), (t0b + 0.65, (0.72, 1.24)), (t0b + 0.95, (0.66, 1.30)), (t0b + 1.13, (1.16, 0.86)), (T_END, tuple(track(T_END, OLDSQ)))]
for f in range(1, N + 1):
    t = (f - 1) / FPS; v = track(t, NEWSQ if t0b <= t < T_END else OLDSQ); wb["head"].scale = (v[0], 1.0, v[1]); wb["head"].keyframe_insert("scale", frame=f)
face(wb["parts"], [(0.0, "mad"), (t0b + 0.55, "strain"), (t0b + 1.0, "mad"), (t_bonk, "x")], [(0.0, "grin"), (t0b + 0.55, "grin"), (t0b + 1.0, "open"), (T_END, "grin"), (t_bonk, "ouch")])
DROP = pbr("drop", (0.1, 0.6, 1.0), 0.1, 0.0, 0.8)
for i, (sx, sz, ph) in enumerate(((-0.55, 0.45, 0.0), (-0.75, 0.10, 0.11), (-0.45, 0.62, 0.22))):
    d_ = sph((XB_, -0.55, 1.02), 0.05, DROP, (0.8, 0.8, 1.4))
    for f in range(max(1, fr(t0b + 0.5)), fr(t0b + 1.0) + 1):
        u = (((f - 1) / FPS - t0b - 0.5 + ph) % 0.3) / 0.3; d_.location = (XB_ + 0.10 + sx * u, -0.6, 1.25 + sz * u - 0.3 * u * u); d_.keyframe_insert("location", frame=f)
    vis_window(d_, t0b + 0.5, t0b + 1.0)
starB = sparkle(XB_ + 0.52, -0.62, 1.05, 12, 0.56, 0.20, ARROW, "starB"); burst(starB, t_bonk, 0.45)
# the one hole he is aiming at
ring = torus((XB_ + 0.70 - 0.06, 0.15 - 0.05, 1.02), 0.15, 0.028, ARROW, (D2R(90), 0, D2R(-52))); vis_window(ring, CUT["S2"] + 0.12, t_charge)
for f in range(max(1, fr(CUT["S2"] + 0.12)), fr(t_charge)): k = 1.0 + 0.22 * abs(math.sin(f * 0.35)); ring.scale = (k, k, k); ring.keyframe_insert("scale", frame=f)
dizzy = empty("dizzy", (XB_ - 0.45, -0.45, 1.75))
for i in range(5):
    a = 2 * math.pi * i / 5; child(sparkle(0.34 * math.cos(a), 0.0, 0.10 * math.sin(a), 6, 0.05, 0.055, ARROW, "dz%d" % i), dizzy)
vis_window(dizzy, t_bonk + 0.45, CUT["S3"])
for f in range(max(1, fr(t_bonk)), min(N, fr(CUT["S3"])) + 1):
    dizzy.rotation_euler = (0, f * 0.10, 0); dizzy.keyframe_insert("rotation_euler", frame=f)

# ======== set C: clean diagram stage: how long he is, against one hole (S3)
XC = X["C"]
wc = make_wave("wc", 1.55, 0.22, 0.135, 1.0, 0.31)
animate(wc["g"], lambda t: ((XC - 0.10, 0.0, 1.62 + 0.05 * math.sin(t * 5)), (0, 0, 0)), CUT["S3"], CUT["S3b"]); wiggle(wc, CUT["S3"], CUT["S3b"], 8.0)
face(wc["parts"], [(0.0, "smug"), (CUT["S3"] + 1.0, "open")], [(0.0, "grin"), (CUT["S3"] + 1.0, "flat")])
# ruler spanning the whole wave
x0r, x1r = XC - 0.10 - 0.775, XC - 0.10 + 0.775
ruler = empty("ruler", ((x0r + x1r) / 2, 0.0, 1.00))
child(box((0, 0, 0), (x1r - x0r, 0.04, 0.17), GOLD, (0, 0, 0), 0.02), ruler)
for i in range(25): child(box((-(x1r - x0r) / 2 + 0.05 + i * (x1r - x0r - 0.1) / 24, -0.03, 0.035 if i % 4 else 0.02), (0.012, 0.01, 0.06 if i % 4 else 0.11), INK), ruler)
for sx in (-1, 1): child(box((sx * (x1r - x0r) / 2, 0, 0.30), (0.035, 0.03, 0.66), WHITE_E), ruler)
key_scale(ruler, [(1, 0.001), (fr(CUT["S3"] + 0.25) - 1, 0.001), (fr(CUT["S3"] + 0.25) + 3, 1.10), (fr(CUT["S3"] + 0.25) + 6, 1.0)])
# one real-size hole beside it
hp_ = empty("holeC", (XC - 0.20, 0.0, 0.47)); child(mesh_panel("mC", 0.50, 0.50, 1, 1, 0.11), hp_); frame_bars(hp_, 0.50, 0.50, 0.05, 0.08, STEEL, 0.0, 0.015)
text3d("HOLE", 0.17, WTXT, (XC + 0.42, -0.05, 0.47))
child(torus((0, -0.05, 0), 0.12, 0.018, ARROW, (D2R(90), 0, 0)), hp_); pop_in(hp_, CUT["S3"] + 0.75, 1.3)

# ======== set I: inside the box, he ricochets (S3b)
XI = X["I"]
TEAL = pbr("teal", (0.0, 0.55, 0.50), 0.4, 0.2, 0.22); TEAL_D = pbr("teald", (0.0, 0.16, 0.20), 0.45, 0.2, 0.08)
box((XI, 0.75, 1.0), (3.4, 0.08, 4.4), TEAL); box((XI, 0.1, 0.0), (3.4, 1.4, 0.16), TEAL_D)
for sx in (-1.12, 1.12): box((XI + sx, 0.1, 1.2), (0.16, 1.4, 4.0), TEAL_D, (0, 0, 0), 0.03)
for i in range(7):
    for j in range(8): cyl((XI - 0.66 + i * 0.22, 0.70, 0.55 + j * 0.22), 0.035, 0.02, TEAL_D, 12, (D2R(90), 0, 0))
wi = make_wave("wi", 1.15, 0.17, 0.14, 1.5, 0.42)
BOUNCE = [(0.0, (-0.42, 0.85)), (0.34, (0.55, 1.45)), (0.68, (-0.45, 1.80)), (1.02, (0.50, 0.90)), (1.36, (-0.40, 0.60)), (1.70, (0.30, 1.30)), (2.4, (-0.3, 1.1))]
def pose_i(t):
    u = t - CUT["S3b"]
    for (a, p), (b, q) in zip(BOUNCE, BOUNCE[1:]):
        if u <= b:
            k = (u - a) / (b - a); x = p[0] + (q[0] - p[0]) * k; z_ = p[1] + (q[1] - p[1]) * k
            ang = math.atan2(q[1] - p[1], q[0] - p[0]); sgn = 1 if q[0] > p[0] else -1
            ti = -math.atan2(q[1] - p[1], abs(q[0] - p[0])) * 0.55
            rz = 0.0 if sgn > 0 else math.pi
            h = wi["L"] / 2
            return (XI + x - sgn * h * math.cos(ti), -0.1, z_ + h * math.sin(ti)), (0, ti, rz)
    return (XI, -0.1, 1.0), (0, 0, 0)
animate(wi["g"], pose_i, CUT["S3b"], CUT["S4"]); wiggle(wi, CUT["S3b"], CUT["S4"], 18.0)
# the face must stay toward the camera when he flies left: turn the head back
for f in range(max(1, fr(CUT["S3b"])), min(N, fr(CUT["S4"])) + 1):
    r = pose_i((f - 1) / FPS)[1]; wi["head"].rotation_euler = (0, 0, -r[2]); wi["head"].keyframe_insert("rotation_euler", frame=f)
face(wi["parts"], [(0.0, "x"), (CUT["S3b"] + 0.68, "sad"), (CUT["S3b"] + 1.15, "x")], [(0.0, "open"), (CUT["S3b"] + 0.68, "frown"), (CUT["S3b"] + 1.15, "ouch")])
for i, (a, p) in enumerate(BOUNCE[1:6]):
    b_ = sparkle(XI + p[0] + (0.30 if p[0] > 0 else -0.30), -0.5, p[1], 9, 0.22, 0.12, WHITE_E, "bi%d" % i); burst(b_, CUT["S3b"] + a, 0.2)

# ======== set D: light is tiny, it slips through; the wave is stuck behind (S4)
XD_ = X["D"]
wallD = empty("wallD", (XD_, -0.30, 1.0)); child(mesh_panel("mD", 2.3, 2.5, 5, 6, 0.200), wallD)
wd = make_wave("wd", 1.4, 0.18, 0.15, 1.5, 0.46)
animate(wd["g"], lambda t: ((XD_ - 0.02 - 0.70, 0.02, 1.20 + 0.04 * math.sin(t * 6)), (0, D2R(5), 0)), CUT["S4"], CUT["S4b"]); wiggle(wd, CUT["S4"], CUT["S4b"], 6.0)
face(wd["parts"], [(0.0, "open"), (CUT["S4"] + 0.55, "sad")], [(0.0, "open"), (CUT["S4"] + 0.55, "frown")])
CW, CH_ = 2.3 / 5, 2.5 / 6
def hole_xz(i, j): return XD_ - 2.3 / 2 + CW * (i + 0.5), 1.0 - 2.5 / 2 + CH_ * (j + 0.5)
for n_, (i, j, t0_) in enumerate(((0, 2, 0.00), (3, 1, 0.22), (1, 1, 0.44), (4, 3, 0.66), (1, 4, 0.88))):
    lg = light_guy("lgD%d" % n_, 0.115); hx2, hz2 = hole_xz(i, j)
    def pl(t, hx2=hx2, hz2=hz2, t0_=t0_):
        u = (t - CUT["S4"] - t0_) / 0.85
        y = 0.55 - 1.55 * max(0.0, min(u, 1.0))
        wob = 0.05 * math.sin(u * 9) * (0 if 0.2 < u < 0.7 else 1)
        return (hx2 + wob, y, hz2 - 0.45 * max(0.0, u - 0.62)), (0, 0, 0)
    animate(lg, pl, CUT["S4"], CUT["S4b"])

# ======== set O: from outside you see the popcorn (S4b)
XO = X["O"]
wxO = microwave(XO, 1.02, "mw2")
SEE = pbr("seethru", (0.030, 0.035, 0.050), 0.32, 0.85, 0.02); SEE.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 0.62
mpo = mesh_panel("mO", 1.44, 1.10, 5, 4, 0.133, SEE, 0.0); mpo.location = (wxO, -0.34, 1.02)
bagO, bpO = popcorn_bag("bagO", True); bagO.scale = (1.20,) * 3
animate(bagO, lambda t: ((wxO + 0.10, -0.02, 0.44 + 0.07 * abs(math.sin((t - CUT["S4b"]) * 9))), (0, D2R(6) * math.sin((t - CUT["S4b"]) * 7), 0)), CUT["S4b"], CUT["S5"])
face(bpO, [(0.0, "open"), (CUT["S4b"] + 0.9, "happy")], [(0.0, "open"), (CUT["S4b"] + 0.9, "grin")])
popping("popO", wxO + 0.10, 0.12, 1.14, CUT["S4b"], CUT["S5"], 18, 0.55, 0.40)
wo = make_wave("wo", 0.66, 0.09, 0.085, 1.5, 0.27)
animate(wo["g"], lambda t: ((wxO - 0.42 - wo["L"] / 2, 0.20, 1.36 + 0.02 * math.sin(t * 5)), (0, 0, 0)), CUT["S4b"], CUT["S5"]); wiggle(wo, CUT["S4b"], CUT["S5"], 5.0)
face(wo["parts"], [(0.0, "sad")], [(0.0, "frown")])
for i in range(7):
    lg = light_guy("lgO%d" % i, 0.052); ang = D2R(-60 + i * 50); ph = i / 7.0
    def plo(t, ang=ang, ph=ph):
        u = ((t - CUT["S4b"]) * 0.9 + ph) % 1.0
        return (wxO + math.cos(ang) * (0.25 + 0.95 * u), -0.45 - 1.1 * u, 1.02 + math.sin(ang) * (0.2 + 0.80 * u)), (0, 0, 0)
    animate(lg, plo, CUT["S4b"], CUT["S5"])

# ======== set E: dressed up as light (S5, S5b)
XE_ = X["E"]
wallE = empty("wallE", (XE_ + 0.70, 0.15, 1.02)); wallE.rotation_euler = (0, 0, D2R(-52))
child(mesh_panel("mE", 1.60, 2.00, 7, 9, 0.084), wallE); frame_bars(wallE, 1.60, 2.00, 0.12, 0.14, STEEL)
we = make_wave("we", 1.6, 0.19, 0.145, 1.5, 0.39)
costume = empty("costume"); child(costume, we["head"])
for i in range(12):
    a = 2 * math.pi * i / 12; o = slab("ray%d" % i, [(-0.09, 0.0), (0.09, 0.0), (0.0, 0.28)], -0.02, 0.02, LIGHT, (0, 0, 0), 0.0); child(o, costume)
    o.location = (0.43 * math.sin(a), 0.05, 0.43 * math.cos(a)); o.rotation_euler = (0, a, 0)
shades = empty("shades", (0, -0.46, 0.09)); child(shades, we["head"])
for sx in (-1, 1): child(box((sx * 0.165, 0, 0), (0.27, 0.035, 0.17), SHADE, (0, 0, 0), 0.05), shades); child(box((sx * 0.20, -0.025, 0.035), (0.09, 0.008, 0.022), WHITE_E, (0, D2R(35), 0)), shades)
child(box((0, 0, 0.04), (0.09, 0.03, 0.03), SHADE), shades)
t_try = CUT["S5b"] - 0.04
def head_e(t):
    if t < t_try:
        k = seg(t, CUT["S5"], t_try); step = abs(math.sin((t - CUT["S5"]) * 8.5))
        return (XE_ - 0.62 + 0.50 * k, -0.05, 1.00 + 0.09 * step), D2R(5) * math.sin((t - CUT["S5"]) * 8.5)
    u = t - t_try
    if u < 0.16: return (XE_ - 0.12 + 0.51 * (u / 0.16), -0.05, 1.02), 0.0
    v = u - 0.16; return (XE_ + 0.39 - 0.79 * ease(v / 0.45), -0.05, 1.02 + 0.22 * math.sin(min(v / 0.6, 1) * math.pi)), D2R(22) * math.sin(min(v / 1.0, 1) * math.pi)
def pose_e(t):
    hp, ti = head_e(t); h = we["L"] / 2
    return (hp[0] - h * math.cos(ti), hp[1], hp[2] + h * math.sin(ti)), (0, ti, 0)
animate(we["g"], pose_e, CUT["S5"], CUT["S6"]); wiggle(we, CUT["S5"], CUT["S6"], 10.0)
tb2 = t_try + 0.16
squash(we, [(0.0, (1.0, 1.0)), (tb2 - 0.04, (1.1, 0.92)), (tb2, (0.60, 1.36)), (tb2 + 0.12, (0.66, 1.30)), (tb2 + 0.32, (1.0, 1.0))])
face(we["parts"], [(0.0, "happy"), (tb2, "x")], [(0.0, "smile"), (tb2, "ouch")])
# the costume flies off on the bonk
for f in range(max(1, fr(CUT["S5"])), min(N, fr(CUT["S6"])) + 1):
    u = max(0.0, (f - 1) / FPS - tb2)
    costume.location = (-1.1 * u, -0.1 * u, 0.9 * u - 1.4 * u * u); costume.rotation_euler = (0, -5 * u, 0); costume.keyframe_insert("location", frame=f); costume.keyframe_insert("rotation_euler", frame=f)
    shades.location = (-0.5 * u, -0.46 - 0.3 * u, 0.09 + 1.3 * u - 2.0 * u * u); shades.rotation_euler = (0, 7 * u, 0); shades.keyframe_insert("location", frame=f); shades.keyframe_insert("rotation_euler", frame=f)
starE = sparkle(XE_ + 0.52, -0.62, 1.05, 12, 0.56, 0.20, ARROW, "starE"); burst(starE, tb2, 0.45)

# ======== set F: the screen is your bodyguard (S6)
XF_ = X["F"]
door = empty("door", (XF_ + 0.05, 0.0, 1.05))
child(mesh_panel("mF", 0.98, 1.30, 7, 9, 0.052), door); frame_bars(door, 0.98, 1.30, 0.11, 0.12, BODY)
for sx in (-1, 1): child(box((sx * 0.215, -0.11, 0.24), (0.38, 0.05, 0.22), SHADE, (0, 0, 0), 0.07), door); child(box((sx * 0.27, -0.145, 0.29), (0.13, 0.008, 0.028), WHITE_E, (0, D2R(35), 0)), door)
child(box((0, -0.11, 0.30), (0.14, 0.04, 0.045), SHADE), door)
for sx in (-1, 1): child(box((sx * 0.23, -0.10, 0.46), (0.30, 0.05, 0.07), INK, (0, D2R(14 * sx), 0), 0.02), door)
for i in range(11):   # a confident one-sided smirk
    x = -0.16 + i * 0.032; child(sph((x, -0.13, -0.17 + 0.09 * max(0.0, (x + 0.04) / 0.20) ** 2), 0.040, EYEW), door)
for sx in (-1, 1):    # crossed arms with gold gloves
    child(cyl((0, -0.17 - 0.03 * sx, -0.44), 0.070, 0.92, BODY_D, 20, (0, D2R(90 - 15 * sx), 0)), door)
    child(sph((0.46 * sx, -0.19 - 0.03 * sx, -0.44 + 0.125 * (-sx) * sx * -1), 0.105, GOLD), door)
def pose_door(t):
    u = t - CUT["S6"]; k = ease(u / 0.35)
    return (XF_ + 0.05, 0.0, 1.05 + 1.3 * (1 - k) + 0.03 * math.sin(u * 7) * (u > 0.4)), (0, D2R(3) * math.sin(u * 4.5), 0)
animate(door, pose_door, CUT["S6"], CUT["S7"])
wf = make_wave("wf", 1.1, 0.14, 0.12, 1.5, 0.38)
animate(wf["g"], lambda t: ((XF_ - 0.62 - wf["L"] / 2 + 0.06 * abs(math.sin((t - CUT["S6"]) * 8)), 0.35, 1.90), (0, D2R(8), 0)), CUT["S6"], CUT["S7"]); wiggle(wf, CUT["S6"], CUT["S7"], 9.0)
face(wf["parts"], [(0.0, "mad"), (CUT["S6"] + 1.1, "sad")], [(0.0, "open"), (CUT["S6"] + 1.1, "frown")])
snack, spk = popcorn_bag("snackF", True); snack.scale = (0.74,) * 3
animate(snack, lambda t: ((XF_ + 0.74, -0.55, 0.34 + 0.08 * abs(math.sin((t - CUT["S6"]) * 7))), (0, D2R(5) * math.sin((t - CUT["S6"]) * 7), 0)), CUT["S6"], CUT["S7"])
face(spk, [(0.0, "open"), (CUT["S6"] + 0.6, "happy")], [(0.0, "open"), (CUT["S6"] + 0.6, "grin")])
for i, (sx, zz) in enumerate(((-0.82, 0.55), (0.86, 1.62), (0.80, 1.05))): pop_in(sparkle(XF_ + sx, -0.4, zz, 8, 0.10, 0.09, WHITE_E, "fs%d" % i), CUT["S6"] + 0.45 + i * 0.22, 1.5)

# ======== set G: now he just sulks (S7)
XG_ = X["G"]
wxG = XG_
NIGHT = pbr("night", (0.03, 0.07, 0.34), 0.5, 0.2, 0.20); NIGHT_D = pbr("nightd", (0.01, 0.02, 0.10), 0.5, 0.2, 0.05)
box((XG_, 0.80, 1.1), (3.4, 0.08, 4.4), NIGHT)
for i in range(9):
    for j in range(14): cyl((XG_ - 0.88 + i * 0.22, 0.75, 0.2 + j * 0.22), 0.035, 0.02, NIGHT_D, 12, (D2R(90), 0, 0))
for sx in (-1.15, 1.15): box((XG_ + sx, 0.1, 1.2), (0.16, 1.4, 4.0), NIGHT_D, (0, 0, 0), 0.03)
wg = make_wave("wg", 1.55, 0.12, 0.155, 1.5, 0.45)
animate(wg["g"], lambda t: ((XG_ + 0.10 - wg["L"] / 2, -0.1, 0.80 - 0.10 * seg(t, CUT["S7"], CUT["S7"] + 0.8) + 0.02 * math.sin(t * 3)), (0, D2R(-9) * (1 - seg(t, CUT["S7"], CUT["S7"] + 0.8)), 0)), CUT["S7"], CUT["S7b"])
wiggle(wg, CUT["S7"], CUT["S7b"], 3.0, 0.7)
squash(wg, [(0.0, (1.0, 1.0)), (CUT["S7"] + 0.5, (1.12, 0.86)), (CUT["S7"] + 1.1, (1.06, 0.92))])
face(wg["parts"], [(0.0, "sad"), (CUT["S7b"] - 0.35, "mad")], [(0.0, "frown"), (CUT["S7b"] - 0.35, "flat")])
tear = sph((XG_ - 0.07, -0.56, 0.75), 0.045, pbr("tearm", (0.1, 0.55, 1.0), 0.1, 0.0, 0.6), (0.8, 0.8, 1.35))
for f in range(max(1, fr(CUT["S7"] + 0.35)), min(N, fr(CUT["S7b"])) + 1):
    u = (((f - 1) / FPS - CUT["S7"] - 0.35) % 0.8) / 0.8; tear.location = (XG_ - 0.07, -0.58, 0.74 - 0.55 * u * u); tear.keyframe_insert("location", frame=f)
vis_window(tear, CUT["S7"] + 0.35, CUT["S7b"])
# ------------------------------------------------ cameras
def C(x0, p0, p1, a0, a1, lens=35):
    return (lambda t, u: (tuple(lerp((x0 + p0[0], p0[1], p0[2]), (x0 + p1[0], p1[1], p1[2]), u)), tuple(lerp((x0 + a0[0], a0[1], a0[2]), (x0 + a1[0], a1[1], a1[2]), u))), lens)
A0P = (-0.02, -3.50, 1.02); A0A = (0.02, 0.0, 0.68)
P1 = tuple(A0A[i] + (A0P[i] - A0A[i]) * 1.035 for i in range(3))        # cancels the assembler's 1.035 drift zoom: last frame = frame 0
SH = {
 "S1":  C(XA, A0P, (A0P[0], A0P[1] + 0.20, A0P[2]), A0A, A0A),
 "S1b": C(XM, (-0.50, -3.95, 1.45), (-0.28, -3.50, 1.32), (0.02, 0, 0.74), (-0.02, 0, 0.76)),
 "S2":  C(XB_, (-0.45, -4.10, 1.10), (-0.30, -3.85, 1.05), (-0.05, 0, 0.66), (-0.02, 0, 0.68)),
 "S2b": C(XB_, (0.10, -3.70, 0.90), (0.0, -3.95, 0.95), (0.0, 0, 0.66), (-0.05, 0, 0.68)),
 "S3":  C(XC, (0.06, -4.25, 1.05), (0.06, -3.85, 1.02), (0.06, 0, 0.74), (0.06, 0, 0.76)),
 "S3b": C(XI, (0.0, -4.10, 1.20), (0.0, -3.80, 1.18), (0.0, 0, 0.82), (0.0, 0, 0.84)),
 "S4":  C(XD_, (0.45, -3.90, 1.20), (0.15, -3.50, 1.12), (0.0, 0, 0.74), (0.0, 0, 0.76)),
 "S4b": C(XO, (0.30, -3.90, 1.20), (0.05, -3.20, 1.10), (-0.05, 0, 0.74), (-0.12, 0, 0.76)),
 "S5":  C(XE_, (-0.40, -4.10, 1.10), (-0.20, -3.85, 1.05), (-0.05, 0, 0.66), (-0.02, 0, 0.68)),
 "S5b": C(XE_, (0.15, -3.75, 0.90), (0.0, -4.05, 0.95), (0.0, 0, 0.66), (-0.05, 0, 0.68)),
 "S6":  C(XF_, (-0.45, -4.40, 0.55), (-0.15, -3.95, 0.55), (0.0, 0, 0.72), (0.0, 0, 0.74)),
 "S7":  C(XG_, (0.0, -3.90, 1.10), (0.0, -3.30, 1.00), (0.0, 0, 0.55), (0.0, 0, 0.58)),
 "S7b": C(XA, (0.45, -4.4, 1.55), P1, A0A, A0A),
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
Q = ["WHY DO MICROWAVE DOORS", "HAVE HOLES?"]
for _sh in ("S1", "S7b"): plate(_sh, Q, 0.0, END_T, 0.135, [WTXT, YTXT], 0.82, 0.048, pop=False)
plate("S1b", Q, 0.0, END_T, 0.135, [WTXT, YTXT], 0.82, 0.048, pop=False)
plate("S2", ["SQUEEZE..."], t0b + 0.40, END_T, 0.150, [YTXT], 0.66, 0.066)
plate("S2b", ["TOO FAT!"], t_bonk, END_T, 0.150, [RTXT], 0.66, 0.072)
plate("S3", ["ABOUT 12 CM"], CUT["S3"] + 0.3, END_T, 0.145, [YTXT], 0.74, 0.062)
plate("S3b", ["BOUNCES BACK"], CUT["S3b"] + 0.1, END_T, 0.140, [WTXT], 0.74, 0.058)
plate("S4", ["LIGHT FITS"], CUT["S4"] + 0.3, END_T, 0.140, [GTXT], 0.66, 0.062)
plate("S4b", ["SNACK: VISIBLE"], CUT["S4b"] + 0.1, END_T, 0.140, [GTXT], 0.74, 0.056)
plate("S5", ["\"I AM LIGHT\""], CUT["S5"] + 0.15, END_T, 0.140, [YTXT], 0.66, 0.062)
plate("S5b", ["NICE TRY"], tb2, END_T, 0.140, [RTXT], 0.66, 0.072)
plate("S6", ["BODYGUARD"], CUT["S6"] + 0.35, END_T, 0.130, [GTXT], 0.70, 0.064)
s.frame_start, s.frame_end = 1, N
print("BUILD_DONE", round(time.time() - _T0, 1), "objects", len(bpy.data.objects), flush=True)
if mode == "stills":
    os.makedirs(out, exist_ok=True)
    for f in (int(x) for x in sys.argv[6:]):
        _a = time.time(); s.frame_set(f); s.render.filepath = f"{out}/s_{f:04d}.png"; bpy.ops.render.render(write_still=True); print("STILL", f, round(time.time() - _a, 1), flush=True)
else:
    a = int(sys.argv[6]) if len(sys.argv) > 6 else 1; b = int(sys.argv[7]) if len(sys.argv) > 7 else N
    os.makedirs(out, exist_ok=True); s.render.use_overwrite = False; z.render(out, start=a, end=b, step=1, prefix="f_")
