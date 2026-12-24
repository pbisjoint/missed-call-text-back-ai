"""film.py - the plug Short, whole film.  venv/bin/python -I film.py stills <dir> W H SPP t1 t2 ...  |  anim <dir> W H SPP [part nparts]"""
import sys, os, math, json, bpy, time
from mathutils import Vector, Euler, Matrix
sys.path.insert(0, "/home/claude/q"); ENG = "/home/claude/loctest/ChannelOps/04_engine/shorts_export"; sys.path.insert(0, ENG + "/scripts"); os.environ.setdefault("ZS_CACHE", ENG + "/assets")
import zshorts as z, face_kit as fk, plug_model as pm
mode, out = sys.argv[1], sys.argv[2]; W, H, SPP = map(int, sys.argv[3:6]); FPS = 30; EXTRA = .40; END = 17.10 + EXTRA; N = int(round(END * FPS)); R = math.radians
W0, W1 = 6.60, 7.05                                                              # the first success is held longer: story time runs slower here
def st(T): return T if T < W0 else W0 + (T - W0) * (W1 - W0) / (W1 - W0 + EXTRA) if T < W1 + EXTRA else T - EXTRA
def inv(t): return t if t < W0 else W0 + (t - W0) * (W1 - W0 + EXTRA) / (W1 - W0) if t < W1 else t + EXTRA
F = lambda t: int(round(inv(t) * FPS)) + 1
s = z.reset(W, H, fps=FPS, samples=SPP); z.look(s, mblur=False); s.cycles.denoising_input_passes = "RGB_ALBEDO_NORMAL"; s.cycles.transparent_max_bounces = 6; s.render.use_persistent_data = True; s.cycles.max_bounces = 3; s.cycles.diffuse_bounces = 2; s.cycles.glossy_bounces = 2; s.cycles.use_light_tree = False; s.cycles.caustics_reflective = s.cycles.caustics_refractive = False
z.sky(z.ph_hdri("studio_small_03"), .22)
# ------------------------------------------------------------------ small helpers
def E(u, k):
    u = max(0., min(1., u))
    if k == "lin": return u
    if k == "in": return u * u * u
    if k == "out": return 1 - (1 - u) ** 3
    if k == "back": c = 1.9; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
    if k == "hold": return 0. if u < 1 else 1.
    return u * u * (3 - 2 * u)
def tr(t, K):
    """K = [(time, value, how it arrives)]"""
    if t <= K[0][0]: return K[0][1]
    for a, b in zip(K, K[1:]):
        if t <= b[0]: u = E((t - a[0]) / max(b[0] - a[0], 1e-6), b[2] if len(b) > 2 else "io"); return a[1] + (b[1] - a[1]) * u if not isinstance(a[1], tuple) else tuple(p + (q - p) * u for p, q in zip(a[1], b[1]))
    return K[-1][1]
def ring(t, t0, amp, f=9., d=7.): return 0. if t < t0 else amp * math.exp(-d * (t - t0)) * math.sin(2 * math.pi * f * (t - t0))
def lathe(name, prof, m, parent, loc=(0, 0, 0), n=72):
    V, Fc = [], []
    for r, zz in prof: V += [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), zz) for i in range(n)]
    for j in range(len(prof) - 1): Fc += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], Fc); me.materials.append(m); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); o = bpy.data.objects.new(name, me); s.collection.objects.link(o); o.parent = parent; o.location = loc; return o
def smooth_prof(P, k=8):
    o = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for j in range(k): u = j / k; o.append(tuple(.5 * (2 * p1[a] + (p2[a] - p0[a]) * u + (2 * p0[a] - 5 * p1[a] + 4 * p2[a] - p3[a]) * u * u + (3 * p1[a] - p0[a] - 3 * p2[a] + p3[a]) * u ** 3) for a in (0, 1)))
    return o + [P[-1]]
def emis(name, col, st=0., base=None, rough=.3, coat=.3):
    m = fk.mat(name, base or col, rough, coat); I = m.node_tree.nodes["Principled BSDF"].inputs; I["Emission Color"].default_value = (*col, 1); I["Emission Strength"].default_value = st; return m, I
# ------------------------------------------------------------------ the room
wallm = pm.rubber("paint", (1.0, .64, .035), .75, 0, .35, 9.); bpy.ops.mesh.primitive_plane_add(size=40, location=(0, .98, 0), rotation=(R(90), 0, 0)); bpy.context.object.data.materials.append(wallm)
WCOL = [n for n in wallm.node_tree.nodes if n.type == "BSDF_PRINCIPLED"][0].inputs["Base Color"]
pm.sbox("skirting", (30, .16, .55), pm.rubber("skirt", (.98, .90, .80), .45, .3, .03), None, (0, .92, -2.62), 12, seg=6)
fl = pm.rubber("floor", (.0, .3, .3), .4, .25, .03); nt = fl.node_tree; b = nt.nodes["Principled BSDF"]; ck = nt.nodes.new("ShaderNodeTexChecker"); tc = nt.nodes.new("ShaderNodeTexCoord"); ck.inputs["Scale"].default_value = .62; ck.inputs["Color1"].default_value = (.0, .24, .26, 1); ck.inputs["Color2"].default_value = (.40, .74, .62, 1); nt.links.new(tc.outputs["Object"], ck.inputs["Vector"]); nt.links.new(ck.outputs[0], b.inputs["Base Color"])
bpy.ops.mesh.primitive_plane_add(size=40, location=(.4, .3, -2.90)); bpy.context.object.data.materials.append(fl)
plate = pm.wall()
# shelf with the lamp above the socket: made for a tall picture
WOOD = pm.rubber("wood", (.42, .15, .05), .5, .25, .10, 14.); SH = 2.20
pm.sbox("shelf", (3.3, 1.15, .16), WOOD, None, (.0, .42, SH - .08), 10, seg=14)
for sx in (-1, 1): pm.sbox("bracket", (.11, .85, .12), pm.metal("iron", (.30, .30, .33), .35), None, (sx * 1.15, .52, SH - .22), 8, seg=8); pm.sbox("bracket2", (.11, .10, .62), pm.metal("iron", (.30, .30, .33), .35), None, (sx * 1.15, .92, SH - .46), 8, seg=8)
bpy.ops.mesh.primitive_torus_add(major_radius=.145, minor_radius=.04, major_segments=48, minor_segments=14, location=(.98, .02, SH - .165)); q = bpy.context.object; q.data.materials.append(pm.metal("brass", (.95, .60, .20), .22)); q.data.polygons.foreach_set("use_smooth", [True] * len(q.data.polygons))
LAMP = fk._empty("lamp", None, (-.10, .30, SH)); PINK = pm.rubber("pink", (.95, .10, .20), .34, .6, .04); BRASS = pm.metal("brass", (.95, .60, .20), .22)
SHELL, SI = emis("shell", (1., .045, .0), 0., (.95, .60, .20), .25, 0); SI["Metallic"].default_value = 1.
prof = smooth_prof([(.0, .0), (.50, .0), (.60, .05), (.70, .30), (.735, .62), (.66, .95), (.42, 1.20), (.25, 1.30), (.23, 1.40)]); lathe("lamp_body", prof, PINK, LAMP)
lathe("foot", smooth_prof([(.0, -.0), (.60, .0), (.64, .035), (.60, .075), (.50, .09)]), BRASS, LAMP)
p = [(.225, 1.38)] + [(.255 + .028 * math.sin(i * math.pi / 3.), 1.40 + i * .0165) for i in range(28)] + [(.21, 1.875)]; lathe("shell", p, SHELL, LAMP)          # brass screw shell with a thread
BULB, BI = emis("bulb", (1., .70, .34), 0., (.93, .90, .84), .12, .8); lathe("bulb", smooth_prof([(.20, 1.86), (.24, 1.98), (.40, 2.20), (.475, 2.46), (.42, 2.74), (.24, 2.93), (.0, 2.985)]), BULB, LAMP)
SHADE, HI = emis("shade", (1., .55, .22), 0., (1., .74, .38), .8, 0); sh = lathe("shade", [(.98, 2.28), (.985, 2.262), (.965, 2.262), (.62, 3.18), (.64, 3.19), (.655, 3.18), (.98, 2.28)], SHADE, LAMP)
for r_, zz in ((.975, 2.275), (.64, 3.185)): bpy.ops.mesh.primitive_torus_add(major_radius=r_, minor_radius=.022, major_segments=72, minor_segments=12, location=(0, 0, zz)); q = bpy.context.object; q.parent = LAMP; q.data.materials.append(PINK); q.data.polygons.foreach_set("use_smooth", [True] * len(q.data.polygons))
lr = [(a, b_) for a, b_ in prof]
def lamp_surf(x, zz):
    zz = max(.02, min(1.38, zz)); r_ = .7
    for (a, za), (b_, zb) in zip(lr, lr[1:]):
        if min(za, zb) <= zz <= max(za, zb) and abs(zb - za) > 1e-5: r_ = a + (b_ - a) * (zz - za) / (zb - za)
    return -math.sqrt(max(r_ * r_ - x * x, .02))
LF = fk.Face(LAMP, lamp_surf, size=.98, at=(0, .62), skin=PINK, name="lampface", iris=(.05, .25, .42))
CH = [bpy.data.objects.new("bead", None) for _ in range(0)]
def ball(r_, m, parent, loc=(0, 0, 0)):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=24, ring_count=12, radius=r_, location=loc); q = bpy.context.object; q.parent = parent; q.data.materials.append(m); q.data.polygons.foreach_set("use_smooth", [True] * len(q.data.polygons)); return q
chain = fk._empty("chain", LAMP, (.275, -.09, 1.62)); beads = [ball(.024, BRASS, chain, (0, 0, -.05 * i)) for i in range(9)] + [ball(.055, PINK, chain, (0, 0, -.49))]
bl = bpy.data.lights.new("bulbl", "POINT"); bl.shadow_soft_size = .4; bl.color = (1, .72, .40); bo = bpy.data.objects.new("bulbl", bl); s.collection.objects.link(bo); bo.parent = LAMP; bo.location = (0, -.55, 2.05)
gl = bpy.data.lights.new("shelll", "POINT"); gl.shadow_soft_size = .15; gl.color = (1, .16, .02); go = bpy.data.objects.new("shelll", gl); s.collection.objects.link(go); go.parent = LAMP; go.location = (0, -.55, 1.62)
# little lightning around the live shell
SPK, KI = emis("spark", (1., .50, .06), 6.); sparks = []
for i in range(6): cu = bpy.data.curves.new("sp", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .009; sp = cu.splines.new("POLY"); sp.points.add(7); cu.materials.append(SPK); o = bpy.data.objects.new("sp", cu); s.collection.objects.link(o); o.parent = LAMP; sparks.append((o, sp))
# ------------------------------------------------------------------ the hero
P = pm.build(cord=((0, 0, -1.3), (0, 0, -1.4))); root, PF, body = P["root"], P["face"], P["body"]; bpy.data.objects.remove(P["cord"]); DARK = fk.mat("plug_dark", (0, 0, 0))
cu = bpy.data.curves.new("cord", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = .092; cu.bevel_resolution = 8; cu.use_fill_caps = True; csp = cu.splines.new("POLY"); csp.points.add(47); cu.materials.append(DARK); s.collection.objects.link(bpy.data.objects.new("cord", cu)); csp.use_smooth = True
# ------------------------------------------------------------------ the story, as time tables
IN, HIT, OFF = .28, -.56, -1.05; CLICK1, CLICK2 = 6.50, 15.28
T_Y = [(0, HIT), (.20, -.80, "out"), (.42, -.92), (.55, HIT, "in"), (.78, -.80, "out"), (1.02, -.95), (1.14, HIT, "in"), (1.40, -.74, "out"), (1.64, -.78),
       (1.70, -1.12, "hold"), (2.90, -1.12), (3.06, -1.30, "io"), (3.21, HIT, "in"), (3.36, -.68, "out"), (3.53, HIT, "in"), (3.78, HIT + .015, "io"), (4.18, HIT, "io"),
       (4.24, -.95, "hold"), (5.34, -.95), (6.10, -1.05), (6.32, -1.22), (CLICK1, IN, "in"), (7.04, IN), (13.46, IN), (13.50, -.95, "hold"), (14.62, -.95), (14.84, -1.15), (15.02, -1.20), (CLICK2, IN, "in"), (16.62, IN), (16.74, IN + .02), (16.92, -1.3, "in"), (17.1, -2.6, "lin")]
T_ROLL = [(0, 180), (5.30, 180), (5.44, 194), (5.92, -10, "io"), (6.06, 5), (6.18, 0), (7.02, 0), (7.06, 180, "hold"), (13.46, 180), (14.86, 180), (14.92, 192), (15.12, -6, "io"), (15.2, 0), (16.68, 0), (17.1, 128, "in")]
def pose(t):
    y = tr(t, T_Y); roll = tr(t, T_ROLL); x = zz = pitch = yaw = 0.; sq = 0.
    for h_ in (0., .55, 1.14, 3.21, 3.53): sq += ring(t, h_, .10, 7., 9.); roll += ring(t, h_, 3.2, 8., 7.); zz += ring(t, h_, .035, 9., 8.); pitch += ring(t, h_, -4., 6., 8.)
    for c_ in (CLICK1, CLICK2): sq += ring(t, c_, .11, 5.5, 8.)
    if 3.55 < t < 4.2: x += .018 * math.sin(t * 95); roll += 1.2 * math.sin(t * 80)                                    # he pushes and trembles
    if 4.2 <= t < 5.3: zz += .025 * math.sin((t - 4.2) * 5.5)
    if 5.3 <= t < 6.3: zz += .18 * math.sin(math.pi * max(0, min(1, (t - 5.42) / .52)))
    if 6.62 < t < 7.05: zz += .035 * abs(math.sin((inv(t) - 6.62) * 13)); sq += .03 * math.sin((inv(t) - 6.62) * 26)      # he laughs
    if 7.05 <= t < 13.46: zz += .012 * math.sin(t * 6)
    yaw += tr(t, [(13.70, 0), (13.86, -20), (14.04, 20), (14.22, -18), (14.40, 14), (14.56, 0)]) if 13.5 < t < 14.8 else 0.
    pitch += tr(t, [(14.5, 0), (14.70, 9), (14.95, 0)]) if 14.4 < t < 15 else 0.
    if t > 15.5: pitch += tr(t, [(15.6, 0), (15.80, -5), (16.02, -6), (16.12, 6, "out"), (16.30, 0, "back"), (16.6, 0)]); zz += tr(t, [(15.6, 0), (15.9, .03), (16.5, .03), (16.62, 0), (16.74, -.05), (17.1, .75, "in")]); sq += tr(t, [(15.6, 0), (15.85, .05), (16.55, .05), (16.7, -.06), (16.9, .16), (17.1, .16)])
    sz = 1 + sq; sx = 1 / math.sqrt(max(sz, .3)); up_ = .5 - .5 * math.cos(math.radians(roll)); return (.02 + x, y, .10 * up_ + zz), (R(pitch), R(roll), R(yaw)), (sx, sx, sz)
def neck(t):
    l, r_, sc = pose(t); M = Matrix.Translation(l) @ Euler(r_).to_matrix().to_4x4(); d = (M.to_3x3() @ Vector((0, 0, -1))).normalized(); return M @ Vector((0, 0, -1.30 * sc[2])), d
# the cord is a spring: it always comes a little late
shot_i = lambda t: (t >= 1.66) + (t >= 4.20) + (t >= 7.06) + (t >= 13.48); last_s = -1
CE = Vector((.98, .02, SH - .02)); cord = []; vel = Vector(); vel2 = Vector(); c1 = c2 = None
for i in range(-20, N + 3):
    t = st(max(i, 0) / FPS); a, d = neck(t); down = d.z < 0; g1 = a + d * (.42 if not down else 1.0); g2 = CE + Vector((.0, -.05, -.34)).lerp(Vector((.95, -.55, -3.3)), max(0, -d.z)); a_ = a
    sn = shot_i(t)
    if c1 is None or sn != last_s: c1, c2 = g1.copy(), g2.copy(); vel = Vector(); vel2 = Vector(); last_s = sn
    for _ in range(4): dt = .25; vel += ((g1 - c1) * .55 - vel * .38) * dt; c1 += vel * dt * 1.6; vel2 += ((g2 - c2) * .30 - vel2 * .30) * dt; c2 += vel2 * dt * 1.6
    if i >= 0: cord.append((a, a + d * .28, c1.copy(), c2.copy(), CE))
def set_cord(i):
    q0, q1 = cord[min(math.floor(i), len(cord) - 1)], cord[min(math.ceil(i), len(cord) - 1)]; a, a2, c, e, z_ = [v0.lerp(v1, i % 1) for v0, v1 in zip(q0, q1)]; n = 48
    for k in range(n):
        u = k / (n - 1); p = [a, a2, c, e, z_]
        while len(p) > 1: p = [p[j].lerp(p[j + 1], u) for j in range(len(p) - 1)]
        csp.points[k].co = (*p[0], 1)
GUIDE, GI = emis("guide", (1., .85, .05), 3.); guides = []
for zz in (.05 + .245, .05 - .245): q = pm.tube("guide", ((-.28, 0, 0), (-.28, .5, 0), (-.28, 1., 0)), .012, GUIDE, None); q.location = (0, 0, zz); guides.append(q)
# ------------------------------------------------------------------ faces
f = PF.set
f(1, eyes="angry", mouth="grit", brow="angry", look=(.8, -.1)); f(F(.14), eyes="angry", mouth="grit", brow="angry"); f(F(.44)); f(F(.54), eyes="squeeze", mouth="grit", brow="angry"); f(F(.66), eyes="open", mouth="wobble", brow="worried", look=(.9, 0)); f(F(.98), eyes="angry", mouth="grit", brow="angry"); f(F(1.12), eyes="squeeze"); f(F(1.26), eyes="wide", mouth="oh", brow="up", look=(.9, -.1)); f(F(1.62))
f(F(1.68), eyes="open", mouth="line", brow="calm", look=(.95, 0)); f(F(2.95)); f(F(3.05), eyes="angry", mouth="grit", brow="angry"); f(F(3.18)); f(F(3.24), eyes="squeeze"); f(F(4.17))
f(F(4.20) , eyes="sad", mouth="smile", brow="calm", look=(0, 0)); f(F(4.95), eyes="open"); f(F(5.30)); f(F(5.42), eyes="wide", brow="up", look=(0, 0)); f(F(5.80), eyes="happy", mouth="smile", brow="calm"); f(F(6.12), eyes="open", mouth="smile", brow="up"); f(F(6.30), eyes="angry", mouth="line", brow="calm"); f(F(CLICK1)); f(F(CLICK1 + .10), eyes="joy", mouth="laugh", brow="up"); f(F(7.03)); PF.blink(F(4.98))
f(F(7.07), eyes="wide", mouth="wobble", brow="worried", look=(0, 0)); f(F(7.50)); f(F(7.62), eyes="open", mouth="wobble", brow="up", look=(0, -.95)); f(F(9.1)); f(F(11.62), eyes="open", mouth="line", brow="flat", look=(0, -.9)); f(F(12.80), look=(0, -.9)); f(F(12.96), eyes="sleepy", mouth="line", brow="flat", look=(0, 0)); f(F(13.46))
f(F(13.52), eyes="open", mouth="line", brow="flat", look=(-.8, 0)); f(F(13.70), eyes="closed", mouth="line", brow="up"); f(F(14.60)); f(F(14.76), eyes="open", mouth="line", brow="up", look=(0, 0)); f(F(15.15)); f(F(CLICK2 + .10), eyes="happy", mouth="grin", brow="up"); f(F(15.60)); f(F(15.80), eyes="closed", mouth="smirk", brow="up"); f(F(16.20)); f(F(16.34), eyes="smug", mouth="smirk", brow="smug", look=(0, 0)); f(F(16.60)); f(F(16.70), eyes="wide", mouth="oh", brow="worried", look=(-.5, -.8)); f(F(16.86), eyes="wide", mouth="shout", brow="worried")
g = LF.set
g(1, eyes="closed", mouth="line", brow="calm", look=(0, 0)); g(F(CLICK1)); g(F(CLICK1 + .12), eyes="wide", mouth="oh", brow="up", look=(0, 0)); g(F(6.80), eyes="happy", mouth="grin", brow="calm"); g(F(7.04)); g(F(7.07), eyes="closed", mouth="line", brow="calm"); g(F(8.38)); g(F(8.50), eyes="wide", mouth="oh", brow="up", look=(0, 0)); g(F(8.72), eyes="joy", mouth="laugh", brow="up"); g(F(9.42)); g(F(9.54), eyes="closed", mouth="line", brow="calm"); g(F(10.22)); g(F(10.50), eyes="closed", mouth="smirk", brow="calm"); g(F(10.80)); g(F(10.98), eyes="smug", mouth="smirk", brow="smug", look=(-.8, .2)); g(F(11.60)); g(F(11.66), eyes="open", mouth="oh", brow="up", look=(-.9, .7)); g(F(12.2), look=(.9, .7)); g(F(12.55)); g(F(12.72), eyes="open", mouth="oh", brow="worried", look=(0, .8)); g(F(13.46))
g(F(13.5), eyes="closed", mouth="line", brow="calm", look=(0, 0)); g(F(CLICK2)); g(F(CLICK2 + .12), eyes="happy", mouth="grin", brow="up")
# ------------------------------------------------------------------ light and camera
L = {}
def lamp(n): d = bpy.data.lights.new(n, "AREA"); d.shape = "RECTANGLE"; q = bpy.data.objects.new(n, d); s.collection.objects.link(q); L[n] = (q, d)
for n in ("key", "rimA", "rimB", "fill"): lamp(n)
def light(n, loc, e, c, sx, sy, look): q, d = L[n]; q.location = loc; d.energy = e; d.color = c; d.size = sx; d.size_y = sy; q.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
cam = bpy.data.cameras.new("c"); cam.sensor_fit = "VERTICAL"; cam.sensor_height = 36; co = bpy.data.objects.new("c", cam); s.collection.objects.link(co); s.camera = co; cam.dof.use_dof = True
def aim(pos, tgt, lens, focus, fs, roll=0.): pos, tgt = Vector(pos), Vector(tgt); co.location = pos; co.rotation_euler = ((tgt - pos).to_track_quat("-Z", "Y") @ Euler((0, 0, R(roll))).to_quaternion()).to_euler(); cam.lens = lens; cam.dof.focus_distance = (Vector(focus) - pos).length; cam.dof.aperture_fstop = fs
CLOUD, _ = emis("cloud", (.92, .94, 1.), .80, (1., 1., 1.), .9, 0); bub = fk._empty("bubble", co); D = 1.5; HH = D * 18 / 50; WW = HH * 9 / 16
import random; rnd = random.Random(5)
PER = 4 * (WW + HH); nb = 38
for i in range(nb):
    d_ = PER * i / nb; e_ = [(2 * WW, lambda q_: (-WW + q_, HH)), (2 * HH, lambda q_: (WW, HH - q_)), (2 * WW, lambda q_: (WW - q_, -HH)), (2 * HH, lambda q_: (-WW, -HH + q_))]
    for ln_, fn_ in e_:
        if d_ <= ln_: cx, cy = fn_(d_); break
        d_ -= ln_
    q = ball(.050 + .026 * rnd.random(), CLOUD, bub, (cx * 1.05, cy * 1.02, -D))
SHOTS = [("S1", 0), ("S2", 1.66), ("S3", 4.20), ("S3b", 6.42), ("S4", 7.06), ("S5", 9.12), ("S6", 11.62), ("S7", 13.48), ("S8", 15.46)]
def shot(t): return [n for n, a in SHOTS if t >= a - 1e-6][-1]
def frame(i):
    """everything that is not a face key"""
    t = st(i / FPS); n = shot(t); a = dict(SHOTS)[n]; u = t - a; s.frame_set(int(math.floor(i + 1)), subframe=(i + 1) % 1); l, r_, sc = pose(t); root.location, root.rotation_euler, root.scale = l, r_, sc; set_cord(i); dream = n in ("S4", "S5", "S6")
    on = 1. if (CLICK1 <= t < 7.05 or t >= CLICK2 and t < 16.80) else 0.
    if t < CLICK1 + .2 and on: on = 1.6 - 3 * (t - CLICK1)
    if dream: on = tr(t, [(8.40, 0), (8.46, 1.7, "lin"), (8.62, 1.), (9.46, 1.), (9.50, 0, "lin")])
    live = tr(t, [(10.16, 0), (10.34, 1.4, "out"), (10.6, 1.), (13.4, 1.)]) if dream else 0.; live *= .82 + .18 * math.sin(t * 31) * math.sin(t * 13)
    BI["Emission Strength"].default_value = 5.5 * on; HI["Emission Strength"].default_value = 1.15 * on; bl.energy = 95 * on; SI["Emission Strength"].default_value = 1.15 * live; SI["Base Color"].default_value = (.95 - .55 * min(1, live), .60 - .58 * min(1, live), .20 - .20 * min(1, live), 1); gl.energy = 14 * live; go.hide_render = live < .01; bo.hide_render = on < .01
    rr = random.Random(i // 2)
    for j, (o, sp_) in enumerate(sparks):
        o.hide_render = live < .3 or rr.random() < .35; a0 = rr.random() * 2 * math.pi; z0 = 1.44 + .36 * rr.random(); r0 = .285
        for q_, pt in enumerate(sp_.points): v = q_ / 7; aa = a0 + v * .9; rr_ = r0 + .19 * math.sin(math.pi * v) + rr.uniform(-.03, .03); pt.co = (rr_ * math.cos(aa), rr_ * math.sin(aa), z0 + v * .10 + rr.uniform(-.045, .045), 1)
    pull = tr(t, [(9.24, 0), (9.40, .17, "io"), (9.50, .17), (9.58, -.03, "out"), (9.75, 0)]) if dream else 0.; chain.location.z = 1.62 - pull * .5; chain.scale.z = 1 + pull; chain.rotation_euler = (R(ring(t, 9.52, 16, 2.4, 2.2)), R(ring(t, 9.52, 20, 2.1, 2.)), 0)
    LAMP.scale = (1, 1, 1 + ring(t, 8.44, .07, 5., 7.) + ring(t, CLICK1, .06, 5., 7.) + ring(t, 9.52, -.05, 5., 7.)); plate.location.x = sum(ring(t, h_, .012, 14, 12) for h_ in (0., .55, 1.14, 3.21, 3.53)); plate.rotation_euler.y = sum(ring(t, h_, R(1.1), 11, 10) for h_ in (0., .55, 1.14, 3.21, 3.53))
    gk = tr(t, [(2.30, 0), (2.52, 1, "out"), (3.02, 1), (3.12, 0)])
    for q in guides: q.hide_render = gk < .02 or n != "S2"; q.scale = (1, max(.001, (.80 - (l[1] + 1.31)) * gk), 1); q.location.y = l[1] + 1.31
    WCOL.default_value = (.20, .13, .62, 1) if dream else (1.0, .64, .035, 1); bub.scale = (1, 1, 1) if dream else (0, 0, 0)
    for q in bub.children: q.hide_render = not dream
    pul = tr(u, [(0, 1.16), (.18, 1., "back")]) if n == "S4" else 1.; bub.scale = (pul, pul, 1) if dream else (1, 1, 1)
    warm, cool, pink = (1, .92, .82), (.50, .72, 1), (1, .50, .72)
    if n == "S7": light("key", (-3.4, -4.4, 4.6), 620, warm, 1.0, 1.0, (0, .3, 0)); light("rimA", (3.6, -1.0, 1.2), 210, cool, .5, 3.5, (0, -.2, 0)); light("rimB", (-2.9, .2, 2.4), 150, pink, .5, 2.5, (0, 0, .3)); light("fill", (0, -5, -1.5), 30, warm, 3, 1, (0, 0, -.5))
    elif n == "S1": light("key", (3.4, -4.4, 4.6), 620, warm, 1.0, 1.0, (0, .3, 0)); light("rimA", (-3.6, -1.0, 1.2), 210, cool, .5, 3.5, (0, -.2, 0)); light("rimB", (2.9, .2, 2.4), 150, pink, .5, 2.5, (0, 0, .3)); light("fill", (0, -5, -1.5), 30, warm, 3, 1, (0, 0, -.5))
    elif n == "S2": light("key", (-1.4, -4.4, 4.4), 560, warm, .8, .8, (0, .5, 0)); light("rimA", (-4.2, -1.0, -.6), 60, cool, .5, 3, (0, .3, 0)); light("rimB", (2.9, -.6, 2.4), 110, pink, .5, 2.5, (0, 0, .3)); light("fill", (-3, -3, -1.5), 25, warm, 3, 1, (0, 0, 0))
    else: k = .55 if dream else (1. if not on or n in ("S3", "S7") else .8); light("key", (-3.6, -4.6, 4.4), 640 * k, warm if not dream else (.80, .80, 1), 1.0, 1.0, (0, .2, .4)); light("rimA", (3.6, -1.2, 1.2), 230 * (1.2 if dream else 1), cool, .5, 3.5, (0, -.2, 0)); light("rimB", (-2.9, .2, 2.4), 140, pink, .5, 2.5, (0, 0, .3)); light("fill", (0, -5, -1.5), 34, warm, 3, 1, (0, 0, -.5))
    sh_ = sum(ring(t, h_, .05, 13, 12) for h_ in (.55, 1.14, 3.21, 3.53, CLICK1, CLICK2))
    if n == "S1": aim((-5.0 + .25 * u, -6.4 + .35 * u, .35), (.14, .12 + sh_, -.42 + sh_), 49 + 2 * u, (0, -.9, 0), 5)
    elif n == "S2": aim((-3.75 + .10 * u, -2.75 + .08 * u, .95), (-.18, -.10 + sh_, -.30 + sh_), 34 + 1.2 * u, (-.3, .2, .05), 7)
    elif n == "S3": k = tr(t, [(5.30, 0), (5.62, 1), (5.80, 1), (6.12, 0)]); aim((1.5 - .25 * u, -7.1 + .28 * u - 1.7 * k, .30), (.05 - .10 * k, -.2, -.42 + .12 * k + sh_), 50, l, 5)
    elif n == "S3b": k = tr(u, [(0, 0), (.34, 1, "out")]); aim((1.3, -9.8, 1.0 + 1.0 * k), (.05, .2, .2 + 1.35 * k + sh_), 50 - 4 * k, (0, 0, 1.5), 9)
    elif n == "S4": k = tr(t, [(7.56, 0), (7.96, 1, "io")]); aim((-.9 + .6 * k, -6.7 - .3 * k, .2 + (SH + .9) * k), (.03, .1, -.36 + (SH + 1.12) * k), 50 - 2 * k + 1.2 * u, (0, -.3 * (1 - k), (SH + .8) * k), 6)
    elif n == "S5": k = tr(u, [(0, 0), (.75, 0), (1.25, 1)]); aim((-1.9 + .5 * k, -5.0 + .9 * k, SH + .9 + .25 * k), (-.08, .3, SH + .71 - .22 * k), 50 + 1 * k, (-.10, -.2, SH + 1.3), 6)
    elif n == "S6": k = tr(t, [(12.44, 0), (12.72, 1, "io")]); aim((.9 - .4 * k, -6.4, SH + .5 - (SH + .35) * k), (-.04 + .06 * k, .2, SH + .62 - (SH + 1.02) * k), 50 + 5 * k, (0, -.3, (SH + .6) * (1 - k)), 6)
    elif n == "S7": k = tr(t, [(14.8, 0), (15.25, 1)]); aim((4.4 - .15 * u + .3 * k, -6.5 + .2 * u, .05 + .35 * k), (-.16 + .12 * k, -.10 + sh_, -.56 + sh_), 48 + 4 * k - 8 * tr(t, [(14.80, 0), (14.98, 1), (15.04, 1), (15.20, 0)]), (0, -.9, 0), 6)
    else: aim((1.45 - .10 * u, -6.5 + .30 * u, .15), (.05, .0, -.42 + .02), 51 if t < 16.7 else 51 - 14 * (t - 16.7), (0, -.3 if t < 16.7 else l[1] - .4, 0), 5)
if os.environ.get("Q", "1") == "1": s.cycles.denoising_quality = "BALANCED"; s.cycles.denoising_prefilter = "FAST"
if mode == "bench":
    def go(lbl, f=[200]): f[0] += 1; frame(f[0]); a0 = time.time(); s.render.filepath = f"{out}/b_{lbl}.png"; bpy.ops.render.render(write_still=True); print("BENCH", lbl, round(time.time() - a0, 1), flush=True)
    c_ = s.cycles; go("warm"); go("base"); c_.samples = 1; go("1spp"); c_.samples = 4; c_.use_light_tree = False; go("no_tree"); c_.max_bounces = 3; c_.diffuse_bounces = 2; c_.glossy_bounces = 2; go("bounces3"); c_.diffuse_bounces = 1; go("diffuse1"); s.render.compositor_device = s.render.compositor_device; print("adaptive", c_.use_adaptive_sampling, c_.adaptive_threshold, "auto_tile", c_.use_auto_tile, "polys", sum(len(o.data.polygons) for o in s.objects if o.type == "MESH")); s.render.use_persistent_data = False; go("not_persistent"); sys.exit()
os.makedirs(out, exist_ok=True)
if mode == "stills":
    for t in sys.argv[6:]: frame(int(round(float(t) * FPS))); s.render.filepath = f"{out}/s_{float(t):05.2f}.png"; bpy.ops.render.render(write_still=True); print("STILL", t, flush=True)
else:
    ids = [int(v) for v in open(sys.argv[6]).read().split()]; a0 = time.time()
    for n_, i in enumerate(ids):
        fn = f"{out}/h_{i:04d}.png"
        if os.path.exists(fn): continue
        frame(i - .5); s.render.filepath = fn; bpy.ops.render.render(write_still=True); print("HALF", n_ + 1, len(ids), round(time.time() - a0), flush=True)
print("HALF_DONE")
