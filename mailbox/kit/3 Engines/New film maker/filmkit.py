"""filmkit.py - everything a new 3D Short needs except the idea. Blender 4.2 to 5.x as a Python module (bpy), CPU is enough.

A film is one function of time: frame(T) puts every thing where it belongs at second T. No keyframe chaos, any second can be rendered alone, and a stopped render goes on.
  import filmkit as K
  s = K.start(end=17.5)                 # reads the command line: stills <dir> W H SPP t1 t2 ... | anim <dir> W H SPP
  ... build models, lights ...
  K.run(frame)                          # frame(i) with i = 0, 1, 2 ...
Example: plug_film.py. Copy its STRUCTURE (time tables, shots, light per shot), never its idea."""
import sys, os, math, time, bpy
from mathutils import Vector, Euler, Matrix
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); import face_kit as fk
R = math.radians; FPS = 30; S = type("S", (), {})()
def start(end, hdri="studio_small_03_1k.hdr", sky=.22):
    if len(sys.argv) < 6: sys.exit("use: <film>.py stills <folder> 360 640 4 0 1.5 3.2   or   <film>.py anim <folder> 720 1280 4   or   <film>.py half <folder> 720 1280 4 12-30 95")
    S.mode, S.out = sys.argv[1], sys.argv[2]; S.W, S.H, spp = map(int, sys.argv[3:6]); S.N = int(round(end * FPS)); bpy.ops.wm.read_factory_settings(use_empty=True); s = S.s = bpy.context.scene; r, c = s.render, s.cycles
    r.engine = "CYCLES"; r.resolution_x, r.resolution_y, r.resolution_percentage, r.fps = S.W, S.H, 100, FPS; r.use_persistent_data = True; r.film_transparent = False; r.image_settings.file_format = "PNG"
    dev = os.environ.get("ZS_DEVICE", "CPU").upper(); c.device = "CPU"
    if dev != "CPU":
        try: q = bpy.context.preferences.addons["cycles"].preferences; q.compute_device_type = dev; q.get_devices(); assert any(d.type != "CPU" for d in q.devices); [setattr(d, "use", d.type != "CPU") for d in q.devices]; c.device = "GPU"
        except Exception as e: print("no graphics card, using the processor:", e)
    c.samples = spp; c.use_denoising = True
    try: c.denoiser = "OPENIMAGEDENOISE"
    except TypeError: sys.exit("STOP: this Blender was built without OpenImageDenoise, every picture would be full of dots. Take the official one: pip install bpy==5.3.0 (Python 3.13)")
    c.denoising_input_passes = "RGB_ALBEDO_NORMAL"; c.denoising_quality = "BALANCED"; c.denoising_prefilter = "FAST"
    # measured on two slow cores at 720x1280: these four lines save a third of the time and cost nothing you can see
    c.max_bounces = 3; c.diffuse_bounces = 2; c.glossy_bounces = 2; c.transmission_bounces = 2; c.transparent_max_bounces = 6; c.use_light_tree = False; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 8.0
    s.view_settings.view_transform = "AgX"
    for l in ("AgX - Punchy", "Punchy"):
        try: s.view_settings.look = l; break
        except Exception: pass
    w = bpy.data.worlds.new("sky"); s.world = w; w.use_nodes = True; e = w.node_tree.nodes.new("ShaderNodeTexEnvironment"); e.image = bpy.data.images.load(os.path.join(HERE, "assets", hdri)); b = w.node_tree.nodes["Background"]; b.inputs["Strength"].default_value = sky; w.node_tree.links.new(e.outputs["Color"], b.inputs["Color"])
    S.cam = bpy.data.cameras.new("cam"); S.cam.sensor_fit = "VERTICAL"; S.cam.sensor_height = 36; S.cam.dof.use_dof = True; S.camo = bpy.data.objects.new("cam", S.cam); s.collection.objects.link(S.camo); s.camera = S.camo; S.lights = {}; return s
# ---- time
def E(u, k="io"):
    """how something arrives: lin, in (gets faster), out (slows down), back (too far, then back), hold (jumps at the end), io (soft both ways)"""
    u = max(0., min(1., u))
    if k == "lin": return u
    if k == "in": return u ** 3
    if k == "out": return 1 - (1 - u) ** 3
    if k == "back": c = 1.9; return 1 + (c + 1) * (u - 1) ** 3 + c * (u - 1) ** 2
    if k == "hold": return 0. if u < 1 else 1.
    return u * u * (3 - 2 * u)
def tr(t, K):
    """value from a time table [(second, value, how it arrives), ...]. Values can be numbers or tuples"""
    if t <= K[0][0]: return K[0][1]
    for a, b in zip(K, K[1:]):
        if t <= b[0]: u = E((t - a[0]) / max(b[0] - a[0], 1e-6), b[2] if len(b) > 2 else "io"); return a[1] + (b[1] - a[1]) * u if not isinstance(a[1], tuple) else tuple(p + (q - p) * u for p, q in zip(a[1], b[1]))
    return K[-1][1]
def ring(t, t0, amp, f=9., d=7.):
    """what trembles after a hit at t0: amp = how far, f = how often a second, d = how fast it calms down"""
    return 0. if t < t0 else amp * math.exp(-d * (t - t0)) * math.sin(2 * math.pi * f * (t - t0))
# ---- things
def smooth(me): me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); return me
def lathe(name, prof, m, parent=None, loc=(0, 0, 0), n=72):
    """turned like on a pottery wheel. prof = [(radius, height), ...] from bottom to top"""
    V, F = [], []
    for r, z in prof: V += [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for i in range(n)]
    for j in range(len(prof) - 1): F += [(j * n + i, j * n + (i + 1) % n, (j + 1) * n + (i + 1) % n, (j + 1) * n + i) for i in range(n)]
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.materials.append(m); smooth(me); o = bpy.data.objects.new(name, me); S.s.collection.objects.link(o); o.parent = parent; o.location = loc; return o
def smooth_prof(P, k=8):
    """soft curve through a few (radius, height) points"""
    o = []
    for i in range(len(P) - 1):
        p0, p1, p2, p3 = P[max(i - 1, 0)], P[i], P[i + 1], P[min(i + 2, len(P) - 1)]
        for j in range(k): u = j / k; o.append(tuple(.5 * (2 * p1[a] + (p2[a] - p0[a]) * u + (2 * p0[a] - 5 * p1[a] + 4 * p2[a] - p3[a]) * u * u + (3 * p1[a] - p0[a] - 3 * p2[a] + p3[a]) * u ** 3) for a in (0, 1)))
    return o + [P[-1]]
def lathe_surf(prof):
    """for a face on a turned body: fk.Face(parent, lathe_surf(prof), ...)"""
    def f(x, z):
        z = max(prof[0][1] + .02, min(prof[-1][1] - .02, z)); r = prof[0][0]
        for (a, za), (b, zb) in zip(prof, prof[1:]):
            if min(za, zb) <= z <= max(za, zb) and abs(zb - za) > 1e-5: r = a + (b - a) * (z - za) / (zb - za)
        return -math.sqrt(max(r * r - x * x, .02))
    return f
def ball(r, m, parent=None, loc=(0, 0, 0), seg=24): bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=seg // 2, radius=r, location=loc); q = bpy.context.object; q.parent = parent; q.data.materials.append(m); smooth(q.data); return q
def torus(R_, r, m, parent=None, loc=(0, 0, 0)): bpy.ops.mesh.primitive_torus_add(major_radius=R_, minor_radius=r, major_segments=72, minor_segments=14, location=loc); q = bpy.context.object; q.parent = parent; q.data.materials.append(m); smooth(q.data); return q
def glow(name, col, st=0., base=None, rough=.3, coat=.3):
    """material that can light up. Returns (material, inputs). Strong orange or red: strength 1.15 and a darker base, at 5 it turns pink"""
    m = fk.mat(name, base or col, rough, coat); I = m.node_tree.nodes["Principled BSDF"].inputs; I["Emission Color"].default_value = (*col, 1); I["Emission Strength"].default_value = st; return m, I
def rope(m, r=.09, n=48):
    """a cord drawn new in every frame. set_rope(rope, [points]) puts a soft curve through control points"""
    cu = bpy.data.curves.new("rope", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = r; cu.bevel_resolution = 8; cu.use_fill_caps = True; sp = cu.splines.new("POLY"); sp.points.add(n - 1); cu.materials.append(m); S.s.collection.objects.link(bpy.data.objects.new("rope", cu)); sp.use_smooth = True; return sp
def set_rope(sp, pts):
    n = len(sp.points)
    for k in range(n):
        u = k / (n - 1); p = [Vector(q) for q in pts]
        while len(p) > 1: p = [p[j].lerp(p[j + 1], u) for j in range(len(p) - 1)]
        sp.points[k].co = (*p[0], 1)
class Lazy:
    """a point that follows late and swings past, like a cord or an ear. Call step(target) once per frame in order; reset on a cut"""
    def __init__(s, k=.55, d=.38): s.k, s.d, s.p, s.v = k, d, None, Vector()
    def reset(s): s.p = None; s.v = Vector()
    def step(s, target):
        target = Vector(target)
        if s.p is None: s.p = target.copy()
        for _ in range(4): s.v += ((target - s.p) * s.k - s.v * s.d) * .25; s.p += s.v * .4
        return s.p.copy()
# ---- light and camera
def light(name, loc, energy, col, w, h, look):
    """soft lamp from loc to look. For every shot: key (warm, upper front side), rimA and rimB (narrow strips behind both sides, one cool, one pink), fill (weak, from below)"""
    if name not in S.lights: d = bpy.data.lights.new(name, "AREA"); d.shape = "RECTANGLE"; q = bpy.data.objects.new(name, d); S.s.collection.objects.link(q); S.lights[name] = (q, d)
    q, d = S.lights[name]; q.location = loc; d.energy = energy; d.color = col; d.size = w; d.size_y = h; q.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
def aim(pos, tgt, lens, focus, fstop=6., roll=0.): pos, tgt = Vector(pos), Vector(tgt); S.camo.location = pos; S.camo.rotation_euler = ((tgt - pos).to_track_quat("-Z", "Y") @ Euler((0, 0, R(roll))).to_quaternion()).to_euler(); S.cam.lens = lens; S.cam.dof.focus_distance = (Vector(focus) - pos).length; S.cam.dof.aperture_fstop = fstop
def on_screen(p):
    """where a point of the world is in the picture, in pixels of 1080 x 1920. Keep faces above y 1230"""
    from bpy_extras.object_utils import world_to_camera_view as w; bpy.context.view_layer.update(); q = w(S.s, S.camo, Vector(p)); return round(q.x * 1080), round((1 - q.y) * 1920)
def face_box(parts, lo=(-.40, -.36), hi=(.40, .42)):
    """box of a face in pixels of 1080 x 1920 now, [x0, y0, x1, y1], or None when he is not in the picture. parts = [(object the face sits on, its centre (x, y, z) there, size), ...]"""
    from bpy_extras.object_utils import world_to_camera_view as w; bpy.context.view_layer.update(); out = []
    for o, c, k in parts:
        P = [w(S.s, S.camo, o.matrix_world @ Vector((c[0] + a * k, c[1], c[2] + b * k))) for a in (lo[0], hi[0]) for b in (lo[1], hi[1])]
        if min(p.z for p in P) <= 0: continue
        b = [min(p.x for p in P) * 1080, (1 - max(p.y for p in P)) * 1920, max(p.x for p in P) * 1080, (1 - min(p.y for p in P)) * 1920]
        if b[2] > 0 and b[0] < 1080 and b[3] > 0 and b[1] < 1920: out.append([round(v) for v in b])
    return out
# ---- render
def run(frame, faces=None):
    os.makedirs(S.out, exist_ok=True); s = S.s; go = lambda fn: (setattr(s.render, "filepath", os.path.join(os.path.abspath(S.out), fn)), bpy.ops.render.render(write_still=True))
    if S.mode == "faces":                                                        # <film>.py faces <folder> 270 480 1  -> faces.json, no pictures, seconds only
        import json; J = []
        for i in range(S.N): frame(i); J.append(faces() if faces else [])
        json.dump({"fps": FPS, "reference_size": [1080, 1920], "faces": J}, open(os.path.join(S.out, "faces.json"), "w")); print("FACES", S.N, flush=True); return
    if S.mode == "half":                                                         # <film>.py half <folder> 720 1280 4 12-30 95  -> h_0012.png lies between f_0012 and f_0013. Then finish60.py. For fast moments only
        for q in sys.argv[6:]:
            a, _, b = q.partition("-")
            for i in range(int(a), int(b or a) + 1):
                fn = f"h_{i:04d}.png"
                if not os.path.exists(os.path.join(S.out, fn)): frame(i - .5); go(fn); print("HALF", i, flush=True)
        print("HALF_DONE", flush=True); return
    if S.mode == "stills":
        for t in sys.argv[6:]: frame(int(round(float(t) * FPS))); go(f"s_{float(t):06.2f}.png"); print("STILL", t, flush=True)
    else:
        a = time.time(); done = 0
        for i in range(S.N):
            fn = f"f_{i + 1:04d}.png"
            if os.path.exists(os.path.join(S.out, fn)): continue
            frame(i); go(fn); done += 1; left = (time.time() - a) / done * sum(not os.path.exists(os.path.join(S.out, f"f_{k + 1:04d}.png")) for k in range(i, S.N)); print(f"FRAME {i + 1}/{S.N}, about {left / 60:.0f} min left", flush=True)
    print("FILM_DONE", flush=True)
