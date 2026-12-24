"""Operation Cat Drop. usage: catfilm.py plan | stills W H SPP shot[:frac,frac..].. | anim OUT W H SPP shot.."""
import sys, json, time, os, math, random; sys.path.insert(0, "/home/claude/fox_kit")
FPS = 30
WD = json.load(open("/home/claude/export_v2/shorts_export/catdrop_vo/words.json"))
ws = lambda i: WD[i]["s"]
END_T = round((WD[-1]["e"] + 1.30) * 30) / 30
CUTS = [("S1", 0.), ("S2", ws(4) - .06), ("S3", ws(11) - .10), ("S3b", ws(19) - .10 - .62 - .16), ("S4", ws(19) - .10), ("S4b", ws(23) - .08), ("S5", ws(28) - .10), ("S6", ws(32) - .10), ("S7", ws(37) - .10), ("S8", ws(43) - .08), ("S9", ws(50) - .10)]
F0 = lambda t: int(round(t * FPS)) + 1; N = F0(END_T) - 1; SHOT = {}
for i, (n, t) in enumerate(CUTS): SHOT[n] = (F0(t), F0(CUTS[i + 1][1]) - 1 if i + 1 < len(CUTS) else N)
T = dict(CUTS)
if sys.argv[1] == "plan": print(N, {k: (v, round(T[k], 2), round((v[1] - v[0] + 1) / 30, 2)) for k, v in SHOT.items()}); json.dump(dict(order=[c[0] for c in CUTS], shots=SHOT, N=N), open("/home/claude/fox_kit/plan_cat.json", "w")); sys.exit()
from world import *
from foxv4 import Fox, TOPZ, NECK
from ready import *
V = Vector; sin, cos, pi = math.sin, math.cos, math.pi
def cam_track(name, fn, lens=35, dof=None, fstop=2.8):
    a, b = SHOT[name]; cam = camera((0, -3, 1), (0, 0, 1), lens, dof and 3., fstop); cam.rotation_mode = "QUATERNION"
    for f in range(a - 1, b + 2):
        t = (f - 1) / FPS; r = fn(t, (f - a) / max(1, b - a)); p, q = V(r[0]), V(r[1]); cam.location = p; cam.rotation_quaternion = (q - p).to_track_quat("-Z", "Y") @ Quaternion((0, 0, 1), D2R(r[2]) if len(r) > 2 else 0); cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_quaternion", frame=f)
        if dof and f == a: cam.data.dof.focus_distance = (V(dof) - p).length
    S().camera = cam; return cam
def frames(name): a, b = SHOT[name]; return [(f, (f - 1) / FPS, (f - a) / max(1, b - a), (f - a) / FPS) for f in range(a - 1, b + 2)]
def key(o, f, *p): [o.keyframe_insert(x, frame=f) for x in p]
def vis(o, f, on):
    o.hide_render = not on; o.keyframe_insert("hide_render", frame=f)
def popk(q, d=.20): return 0. if q <= 0 else (1. if q > d * 2 else 1 + .22 * sin(min(1, q / d) * pi) * (1 - q / (2 * d)) - (1 - min(1, q / (d * .6))) ** 2)
# ------------------------------------------------------------- objects (scenery and props only; every character is ready-made)
def cut_low(me, z):
    bm = bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z < z], context="VERTS"); bm.to_mesh(me); bm.free()
def basket_me():
    """woven wicker basket, open top, origin at bottom"""
    W1 = mat("wick", (.62, .27, .045), .6, bump=(60, .6, "noise")); W2 = mat("wick2", (.34, .12, .02), .6, bump=(60, .6, "noise"))
    def f(b):
        def tor(z, R, r, mi, n=40, m=8, wav=0., ph=0):
            V_ = [[b.verts.new(((R + wav * sin(14 * a + ph) + r * cos(c)) * cos(a), (R + wav * sin(14 * a + ph) + r * cos(c)) * sin(a), z + r * sin(c))) for c in [2 * pi * j / m for j in range(m)]] for a in [2 * pi * i / n for i in range(n)]]
            for i in range(n):
                for j in range(m): b.faces.new((V_[i][j], V_[(i + 1) % n][j], V_[(i + 1) % n][(j + 1) % m], V_[i][(j + 1) % m])).material_index = mi
        for k in range(7): tor(.022 + k * .030, .185 + k * .0085, .019, k % 2, 56, 8, .008, k * pi)
        tor(.245, .250, .030, 0); tor(.012, .175, .018, 1)
        bmesh.ops.create_circle(b, cap_ends=True, segments=32, radius=.19)
    me = bm_me(f, "basket"); me.materials.append(W1); me.materials.append(W2); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); return me
class Kit:
    """linked copies of chute / basket / cat"""
    def __init__(s, chute=True):
        s.bk = basket_me(); s.cats = [Prop("cute-kitten", .50), Prop("cartoon-kitten", .50)]
        if chute:
            s.ch = Prop("round-parachute", 1.55); cut_low(s.ch.me, .20 * 1.55); s.ch.me.transform(Matrix.Translation((0, 0, -.20 * 1.55)))
    def basket(s, loc=(0, 0, 0), parent=None, sc=1.):
        o = bpy.data.objects.new("bk", s.bk); link(o, parent); o.location = loc; o.scale = (sc,) * 3; return o
    def unit(s, i=0, sc=1., cat=True, chute=True, loc=(0, 0, 0)):
        e = empty("u%d" % i, loc); e.scale = (sc,) * 3; s.basket(parent=e); e["i"] = i
        if cat: s.cats[i % 2].add((0, 0, .07), (0, 0, D2R((i * 37) % 30 - 15)), 1., e)
        if chute: s.ch.add((0, 0, .30), (0, 0, D2R(i * 23)), 1., e)
        return e
def sky(top, mid, low, k=1.0): night_world(top=top, mid=mid, low=low, k=k, stars=False)
def sun(at=(0, 0, 1), k=1., col=(1., .90, .74)): light("AREA", (-2.6, -4.0, 4.4), 520 * k, col, 2.0, at); light("AREA", (2.8, -2.6, 1.6), 110 * k, (.85, .90, 1.), 1.6, at)
def rim(k=1., at=(0, 0, .9)): light("AREA", (2.4, 2.4, 2.8), 300 * k, (1., .80, .50), 1.6, at); light("AREA", (-2.6, 1.8, 2.2), 200 * k, (.65, .45, 1.), 1.6, at)
class Clouds:
    def __init__(s, n=16, seed=3, y=(3.5, 11), x=(-4, 4), z=(-3, 8)):
        rnd = random.Random(seed); P = Prop("cumulus-cloud", 1.0, "max"); m = mat("cl", (.93, .95, 1.), .95); nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Emission Color"].default_value = (.75, .85, 1., 1); b.inputs["Emission Strength"].default_value = .22; P.me.materials.clear(); P.me.materials.append(m)
        s.o = [(P.add(), rnd.uniform(*x), rnd.uniform(*y), rnd.uniform(*z), rnd.uniform(.8, 1.9)) for _ in range(n)]; s.z = z
    def pose(s, f, t, v):
        span = s.z[1] - s.z[0]
        for o, x, y, z, k in s.o: o.location = (x, y, s.z[0] + (z - s.z[0] + v * t) % span); o.scale = (k,) * 3; key(o, f, "location", "scale")
def swing(e, f, t, ph, amp=7.): e.rotation_euler = (D2R(amp * .5 * sin(t * 2.1 + ph)), D2R(amp * sin(t * 2.7 + ph * 2)), 0); key(e, f, "location", "rotation_euler")
# =============================================================== frame 0 / the loop
BLUEHOUR = ((.002, .03, .26), (.004, .12, .58), (.005, .30, .72))
def ecu(name, rev=False, variant=os.environ.get("VAR", "B")):
    """fox falling, screaming; a calm cat in a basket under a parachute"""
    sky(*BLUEHOUR); K = Kit(); C = Clouds(18, 3); fx = Fox((0, 0, 0)); sun((0, 0, 1)); rim(1.1)
    light("AREA", (.5, -2.6, 1.4), 45, (1., .88, .70), .6, (0, 0, 1.0))
    hat = None; u1 = K.unit(1, .86)
    mine = K.ch.add((0, .15, 2.55), (0, 0, .4), 1.35)                       # his own parachute, above the frame
    if variant == "C":
        for i, (x, y, z) in enumerate(((-1.0, 2.6, 2.9), (.35, 2.2, 2.45), (1.1, 3.0, 2.0), (-.95, 2.0, .75), (.85, 2.4, 1.25), (-.3, 3.4, 2.05), (-1.3, 3.6, 1.5), (1.2, 4.0, 3.3), (.1, 4.2, 3.4))): K.unit(10 + i, .60, loc=(x, y, z))
    if variant == "B": hat = K.cats[1].add((.01, -.12, TOPZ + .005), (0, 0, D2R(6)), .98, fx.neck)
    for f, t, u, s_ in frames(name):
        # w = 0: the exact frame-0 state.  In S9 we arrive at it at the very end
        if rev:
            back = seg(t, END_T - .85, END_T - .06); w = 1 - back; q = t - END_T
        else: back = 1.; w = 0.; q = t
        fx.pose(f, loc=(-.06 + .10 * w * sin(t * 6.0), 0, .04 * sin(q * 7.5)), yaw=4 + 26 * w * sin((t - T["S9"]) * 3.4), head=(-6 + 3 * sin(q * 6.4), 7 * sin(q * 4.2), 3 * sin(q * 3.0)),
                eye=("shock" if (not rev or back > .55) else "blink" if t < T["S9"] + .55 and t > T["S9"] + .42 else "down" if t > T["S9"] + 1.0 else "shock"), ears=.28, tail=(78, 26 * sin(q * 9), 26), sq=1 + .025 * sin(q * 11))
        u1.location = (.49 + .03 * sin(q * 2.2), -.22, .80 + .07 * sin(q * 2.9)); swing(u1, f, q, .9, 6)
        mine.location = (-.06 + .10 * w * sin(t * 6.0), .15, 2.58 - .72 * w); mine.rotation_euler = (0, D2R(9 * w * sin(t * 6.0)), .4); key(mine, f, "location", "rotation_euler")
        C.pose(f, q if rev else t, 2.6)
    cam_track(name, lambda t, u: (((.02, -2.78 + .22 * ease(u), 1.22), (.05, 0, 1.22)) if not rev else
              ((.02, -2.78 - 1.75 * seg(t, T["S9"], T["S9"] + .7) * (1 - seg(t, END_T - .85, END_T - .04)), 1.22 + .25 * seg(t, T["S9"], T["S9"] + .7) * (1 - seg(t, END_T - .85, END_T - .04))), (.05, 0, 1.22 + .45 * seg(t, T["S9"], T["S9"] + .7) * (1 - seg(t, END_T - .85, END_T - .04))))), 34, (0, -.35, 1.15), 3.2)
def S1(): ecu("S1")
def S9(): ecu("S9", True)
# =============================================================== the drop
def S2():
    """the plane pours them out, the counter runs to 23"""
    sky((.008, .07, .46), (.015, .28, .82), (.22, .66, .96)); K = Kit(); C = Clouds(14, 9, (7, 13), (-5, 5), (-2, 8)); sun((0, 1, 1.5), 1.6)
    plane = empty("pl"); Prop("low-poly-cargo-plane", 2.6, "max").add((0, 0, 0), (0, 0, D2R(90)), 1., plane)
    fx = Fox((0, -1.05, -.18)); rim(1.0, (0, 0, .4)); T0 = T["S2"]
    rnd = random.Random(12); slots = []
    rows = [(.0, 2.05), (.0, 1.55), (.0, 1.05), (.0, .55), (.0, .05)]
    for i in range(23):
        c, r = i % 5, i // 5; x = (c - 2) * .56 + (.26 if r % 2 else -.02) + rnd.uniform(-.05, .05); z = 2.62 - r * .60 - rnd.uniform(0, .12); slots.append((x, 1.3 + .5 * ((i * 7) % 4), z))
    order = list(range(23)); rnd.shuffle(order); U = []
    for n, i in enumerate(order): U.append((K.unit(i, .62), slots[i], T0 + .14 + 1.95 * (n / 22.) ** .85, rnd.uniform(0, 6)))
    for f, t, u, s_ in frames("S2"):
        px = -2.6 + 5.2 * u; plane.location = (px, 3.4, 3.50); plane.rotation_euler = (D2R(-4), D2R(2 * sin(t * 5)), 0); key(plane, f, "location", "rotation_euler")
        for e, p, t0, ph in U:
            q = min(1, max(0, (t - t0) / .34)); start = V((max(-1.6, min(1.6, -2.6 + 5.2 * (t0 - T0) / max(.1, T["S3"] - T0))), 3.2, 3.3)); pos = start.lerp(V(p), 1 - (1 - q) ** 2); pos.z -= .14 * max(0, t - t0 - .34)
            e.location = pos; k = .62 * popk(t - t0, .12); e.scale = (max(k, 1e-3),) * 3; key(e, f, "scale"); swing(e, f, t, ph, 9)
            for o in [e] + list(e.children): vis(o, f, t >= t0)
        fx.pose(f, loc=(.02 * sin(t * 3), -1.05, -.18 + .05 * abs(sin(t * 7))), head=(-20, 8 * sin(t * 5), 16 * sin(t * 2.6)), eye="shock" if u < .7 else "right", ears=.15, tail=(50, 18 * sin(t * 8), 14), sq=1 + .015 * sin(t * 12)); C.pose(f, t, .35)
    cam_track("S2", lambda t, u: ((0, -5.0 - .5 * ease(u), 1.15), (0, 0, 1.42)), 33)
def S3():
    """floating down past the camera; one lands on the fox"""
    sky((.16, .02, .30), (.90, .17, .08), (1., .56, .04)); K = Kit(); C = Clouds(10, 21, (7, 13), (-5, 5), (-2, 8)); sun((0, 0, 1), 1.1, (1., .80, .50))
    fx = Fox((0, .2, -.35)); rim(1.3, (0, .2, .6)); T0 = T["S3"]; TH = T["S4"] - .62
    hero = K.unit(0, .86); rnd = random.Random(5)
    others = [(K.unit(i + 1, sc), x, y, z0, v, rnd.uniform(0, 6)) for i, (x, y, z0, sc, v) in enumerate(((-.58, -1.20, 2.10, .80, 1.55), (.70, -.90, 2.70, .78, 1.55), (-.85, .9, 2.7, .66, .55), (.90, 1.3, 2.2, .66, .50), (-.45, 2.2, 3.4, .6, .45), (.35, 2.8, 2.6, .6, .40), (1.3, 3.2, 3.6, .7, .45), (-1.4, 3.0, 1.8, .7, .40)))]
    for f, t, u, s_ in frames("S3"):
        for e, x, y, z0, v, ph in others: e.location = (x + .06 * sin(t * 2.3 + ph), y, z0 - v * (t - T0)); swing(e, f, t, ph, 10)
        q = min(1, max(0, (t - (T0 + .45)) / (TH - T0 - .45))); hit = max(0, t - TH)
        hero.location = (.55 * (1 - q) ** 2 + .0, .08, 3.10 - (3.10 - (1.16)) * q - .10 * math.exp(-((hit - .07) / .06) ** 2)); swing(hero, f, t, 1.2, 10 * (1 - q))
        sq = 1 - .13 * math.exp(-((t - TH - .07) / .07) ** 2)
        fx.pose(f, loc=(0, .2, -.35), head=((-22 * (1 - q * .2), 8 * sin(t * 2.5), -18 * (1 - q)) if t < TH else (6 * math.exp(-hit / .2), 0, 0)), eye="open" if t < T0 + 1.0 else "shock" if t < TH + .25 else "smug" if t > TH + .55 else "blink", ears=.05 if t < TH else .26, tail=(45, 16 * sin(t * 6), 12), sq=sq)
        C.pose(f, t, .25)
    cam_track("S3", lambda t, u: ((0, -4.3 + .55 * seg(t, TH - .5, TH + .1), 1.05), (0, 0, 1.30 - .28 * seg(t, T0 + .4, TH))), 33)
def S3b():
    """close: it lands right on his face"""
    sky((.10, .01, .22), (.85, .03, .30), (1., .28, .05)); K = Kit(); C = Clouds(10, 33, (4, 9), (-3, 3), (-1, 5)); fx = Fox((0, 0, 0)); sun((0, 0, 1), 1.1, (1., .84, .60)); rim(1.3); light("AREA", (.4, -2.4, 1.3), 40, (1., .88, .70), .6, (0, 0, 1.1))
    TH = T["S4"] - .62; hero = K.unit(0, .90); ch = [c for c in hero.children if c.data == K.ch.me][0]; o1 = K.unit(3, .55); o2 = K.unit(6, .50)
    for f, t, u, s_ in frames("S3b"):
        q = min(1, max(0, (t - (TH - .24)) / .24)); hit = max(0, t - TH); j = math.exp(-((t - TH - .06) / .06) ** 2)
        hero.location = (.02, -.30, 2.45 - 1.19 * q * q - .07 * j); hero.rotation_euler = (D2R(10), D2R(-9 * min(1, hit / .1) + 5 * sin(hit * 14) * math.exp(-hit / .2)), 0); key(hero, f, "location", "rotation_euler")
        k = 1 - seg(t, TH + .03, TH + .22); ch.scale = (max(1e-3, .35 + .65 * k),) * 2 + (max(1e-3, k),); key(ch, f, "scale"); vis(ch, f, k > .02)
        o1.location = (-.78, 1.4, 2.0 - .7 * (t - TH)); o2.location = (.80, 1.9, 1.5 - .6 * (t - TH)); swing(o1, f, t, 1., 9); swing(o2, f, t, 2.5, 9)
        fx.pose(f, head=((-14, 0, 0) if t < TH else (9 * math.exp(-hit / .25), 6 * math.exp(-hit / .3) * sin(hit * 16), 0)), eye="open" if t < TH else "shock" if t < TH + .36 else "right", ears=.08 if t < TH else .28, tail=(50, 20 * sin(t * 9), 14), sq=1 - .14 * j); C.pose(f, t, .6)
    cam_track("S3b", lambda t, u: ((0, -2.75 + .18 * ease(u), 1.28), (0, 0, 1.26)), 38)
# =============================================================== why
def field(seed=4, k=1.0, near=(), n=34, huts=True, gy=(.05, .26, .02)):
    ground(gy, 600); grass((-3.2, 3.2, -2.2, 5.0), col=((.06, .34, .02), (.14, .45, .03), (.04, .24, .03)), h=.11, seed=seed)
    R = Prop("rice-plant", .95); rnd = random.Random(seed); plants = []
    for i in range(n):
        x, y = rnd.uniform(-2.6, 2.6), rnd.uniform(.9, 4.2)
        plants.append((R.add((x, y, 0), (0, 0, rnd.uniform(0, 6)), rnd.uniform(.8, 1.2)), x, y))
    for p in near: plants.append((R.add((p[0], p[1], 0), (0, 0, p[0] * 3), p[2]), p[0], p[1]))
    if huts:
        H = Prop("bamboo-hut", 2.3); H.add((-1.9, 6.0, 0), (0, 0, D2R(22))); H.add((2.1, 7.0, 0), (0, 0, D2R(-28)), 1.1); H.add((.2, 9.5, 0), (0, 0, D2R(4)), 1.2)
        P = Prop("cartoon-coconut-palm", 3.6)
        for x, y, s_ in ((-3.2, 5.2, 1.0), (3.3, 5.6, 1.15), (-.9, 8.0, 1.2), (1.3, 8.4, 1.0), (-4.2, 9.0, 1.3), (4.6, 9.5, 1.3)): P.add((x, y, 0), (0, 0, x), s_)
    return plants
def Rat(h=.62): return Prop("brown-rat", h)
def S4():
    """Why? A big rat, chewing"""
    sky((.0, .05, .13), (.01, .33, .30), (.45, .85, .45)); R = Rat(.92); plants = field(4, 1., ((-.95, .35, .95), (.72, .55, 1.1), (-1.15, 1.0, 1.0)))
    main = R.add((0, -.3, 0)); side = [(R.add((x, y, 0), (0, 0, D2R(r)), s), x, y, r, ph) for x, y, r, s, ph in ((-.62, .45, 35, .62, 1.0), (.70, .25, -40, .66, 2.4), (.30, 1.35, -10, .55, 4.0))]
    sun((0, 0, .6), 1.0); rim(1.0, (0, 0, .5)); light("AREA", (.4, -2.2, 1.0), 30, (1., .9, .75), .5, (0, -.3, .5))
    fx = Fox((-.34, 1.15, -.30), D2R(10))
    T0 = T["S4"]
    for f, t, u, s_ in frames("S4"):
        chew = abs(sin(t * 17)); hop = .10 * math.exp(-((t - T0 - .18) / .08) ** 2)
        main.location = (0, -.3, hop); main.scale = (1 + .04 * chew, 1 + .04 * chew, 1 - .06 * chew); main.rotation_euler = (D2R(5 * chew), 0, D2R(6 * sin(t * 3))); key(main, f, "location", "scale", "rotation_euler")
        for o, x, y, r, ph in side: o.location = (x + .05 * sin(t * 4 + ph), y, .05 * abs(sin(t * 11 + ph))); o.rotation_euler = (D2R(9 * abs(sin(t * 15 + ph))), 0, D2R(r)); key(o, f, "location", "rotation_euler")
        fx.pose(f, head=(8, 4 * sin(t * 3), 8), eye="down" if u < .55 else "shock", ears=.1, tail=(55, 14 * sin(t * 6), 12))
    cam_track("S4", lambda t, u: ((0, -3.15 + .55 * ease(u), 1.22), (0, 0, .80)), 36, (0, -.3, .5), 3.4)
def S4b():
    """the village's fields, emptying"""
    sky((.01, .08, .30), (.05, .45, .55), (.95, .72, .20)); R = Rat(.55); plants = field(8, 1., (), 40)
    sun((0, 2, 1), 1.9); rim(1.0, (0, 2, 1))
    rnd = random.Random(2); runners = [(R.add((0, 0, 0)), rnd.uniform(-1.9, 1.9), rnd.uniform(-.7, 2.6), rnd.choice((-1, 1)), rnd.uniform(.5, 1.1), rnd.uniform(0, 6)) for _ in range(13)]
    gone = sorted(plants, key=lambda p: p[2])[:30]; rnd.shuffle(gone); T0, T1 = T["S4b"], T["S5"]
    fx = Fox((.38, -.75, -.14), D2R(-8))
    for f, t, u, s_ in frames("S4b"):
        for o, x, y, d, v, ph in runners:
            xx = ((x + d * v * (t - T0) + 2.2) % 4.4) - 2.2; o.location = (xx, y, .09 * abs(sin(t * 14 + ph))); o.rotation_euler = (D2R(10 * sin(t * 14 + ph)), 0, D2R(65 * d)); key(o, f, "location", "rotation_euler")
        for i, (o, x, y) in enumerate(gone):
            t0 = T0 + .15 + (T1 - T0 - .35) * i / len(gone); k = 1 - .88 * seg(t, t0, t0 + .18); o.scale = (1, 1, k); key(o, f, "scale")
        fx.pose(f, head=(4, 0, 22 * sin((t - T0) * 4.6)), eye="right" if sin((t - T0) * 4.6) > .3 else "left" if sin((t - T0) * 4.6) < -.3 else "shock", ears=.2, tail=(50, 18 * sin(t * 7), 12))
    cam_track("S4b", lambda t, u: ((0, -4.4 - .7 * ease(u), 2.25 + .25 * u), (0, .9, .62)), 33)
# =============================================================== wanted 30, found 23
def grid(i):
    c, r = i % 5, i // 5; return ((c - 2) * .50 + (.0), -.15 + r * .62, 0)
def floor(col): return box((0, 0, -.05), (600, 600, .1), mat("fl", col, .9, bump=(5, .25, "noise")))
def baskets30(K):
    B = []
    for i in range(30): B.append(K.basket(grid(i), None, .92))
    return B
EMPTY = (1, 8, 12, 15, 19, 23, 27)                                   # the seven nobody could fill
def S5():
    """thirty baskets pop in"""
    sky((.05, .01, .22), (.30, .05, .60), (.85, .30, .75)); K = Kit(chute=False); floor((.16, .035, .36)); B = baskets30(K); sun((0, 1, .3), 1.1); rim(1.1, (0, 1, .5))
    fx = Fox((-.02, -1.02, -.10), D2R(0)); T0 = T["S5"]
    for f, t, u, s_ in frames("S5"):
        for i, o in enumerate(B):
            k = .92 * popk(t - (T0 + .05 + .033 * i), .10); o.scale = (max(k, 1e-3),) * 3; key(o, f, "scale"); vis(o, f, k > .01)
        h = abs(sin((t - T0) * 6.6)); fx.pose(f, loc=(.34 * sin((t - T0) * 3.6), -1.02, -.10 + .20 * h), yaw=26 * sin((t - T0) * 3.6), head=(6, 6 * sin(t * 3), 26 * sin((t - T0) * 5.0)), eye="open" if u < .35 else "left" if u < .55 else "right" if u < .75 else "down", ears=.05, tail=(45, 20 * sin(t * 8), 12), sq=.95 + .09 * h)
    cam_track("S5", lambda t, u: ((-.45 + .9 * ease(u), -4.6 + .7 * ease(u), 3.15 - .35 * ease(u)), (0, .45, .28)), 34)
def S6():
    """only 23 cats. The fox volunteers"""
    sky((.02, .02, .25), (.10, .10, .70), (.95, .35, .55)); K = Kit(chute=False); floor((.02, .09, .42)); B = baskets30(K); sun((0, 1, .3), 1.1); rim(1.1, (0, 1, .5))
    T0, T1 = T["S6"], T["S7"]; full = [i for i in range(30) if i not in EMPTY]
    C = []
    for n, i in enumerate(full): p = V(grid(i)); C.append((K.cats[i % 2].add((p.x, p.y, .06), (0, 0, D2R((i * 37) % 30 - 15)), .92), p, T0 + .04 + .029 * n))
    fx = Fox((-.68, -.95, 0), D2R(30)); big = K.basket((.05, -1.0, 0), None, 1.9); J = T0 + .66
    for f, t, u, s_ in frames("S6"):
        for o, p, t0 in C:
            q = seg(t, t0, t0 + .22); o.location = (p.x, p.y, .06 + 1.6 * (1 - q) ** 2); k = .92 * (1 if t >= t0 else 1e-3); o.scale = (k,) * 3; key(o, f, "location", "scale"); vis(o, f, t >= t0)
        q = seg(t, J, J + .34); x = -.66 + .71 * q; z = .80 * 4 * q * (1 - q) + .10 * q; land = math.exp(-((t - J - .40) / .06) ** 2)
        fx.pose(f, loc=(x, -.98 - .02 * q, z), yaw=30 * (1 - q), head=(0, 6 * sin(t * 3), 0), eye="right" if t < J - .35 else "left" if t < J - .1 else "shock" if t < J + .30 else "smug", ears=.05, tail=(55, 14 * sin(t * 7), 14), sq=1 - .14 * land)
    cam_track("S6", lambda t, u: ((0, -4.55 + .30 * ease(u), 2.9), (0, .20, .24)), 34)
# =============================================================== the landing and the patrol
def S7():
    """right on target"""
    sky((.01, .07, .42), (.04, .36, .85), (.55, .85, .95)); K = Kit(); ground((.07, .38, .02), 600); grass((-3.4, 3.4, -2.6, 4.5), col=((.08, .40, .02), (.17, .52, .03), (.05, .28, .03)), h=.09, seed=6, skip=lambda x, y: x * x + (y - .5) ** 2 < 2.6)
    RD = mat("tr", (.75, .01, .01), .7); WH = mat("tw", (.92, .90, .85), .7)
    for k, r in enumerate((1.55, 1.20, .85, .50, .20)): cyl((0, .5, .006 + .004 * k), r, .01, WH if k % 2 else RD, v=72)
    P = Prop("cartoon-coconut-palm", 3.4); [P.add((x, y, 0), (0, 0, x), 1.) for x, y in ((-2.6, 3.8), (2.7, 4.4), (-3.6, 6.5), (.6, 7.4))]; H = Prop("bamboo-hut", 2.1); H.add((-1.2, 5.6, 0), (0, 0, D2R(14))); H.add((1.9, 6.2, 0), (0, 0, D2R(-24)))
    sun((0, .5, .5), 1.4); rim(1.0, (0, .5, .6)); T0 = T["S7"]; rnd = random.Random(31)
    land = [(.0, .05), (-.55, .55), (.55, .50), (-.12, 1.05), (.30, -.30), (-.55, -.20), (.62, 1.20), (-.70, 1.35), (.05, 1.75)]
    U = [(K.unit(i, .74), V((x, y, 0)), T0 + .30 + .17 * i, rnd.uniform(0, 6)) for i, (x, y) in enumerate(land)]
    for f, t, u, s_ in frames("S7"):
        for e, p, tl, ph in U:
            h = max(0, tl - t); e.location = (p.x + .10 * sin(t * 3 + ph) * min(1, h), p.y, 2.0 * h + .02 * h * h); hit = max(0, t - tl); e.rotation_euler = (0, D2R(9 * sin(t * 3 + ph) * min(1, h * 2)), 0); e.scale = (.74 * (1 + .10 * math.exp(-((t - tl - .05) / .05) ** 2)),) * 2 + (.74 * (1 - .18 * math.exp(-((t - tl - .05) / .05) ** 2)),); key(e, f, "location", "rotation_euler", "scale")
            ch = [c for c in e.children if c.data == K.ch.me][0]; k = 1 - seg(t, tl + .02, tl + .24); ch.scale = (max(1e-3, .4 + .6 * k),) * 2 + (max(1e-3, k),); key(ch, f, "scale"); vis(ch, f, k > .02)
    cam_track("S7", lambda t, u: ((0, -4.3 + .45 * ease(u), 2.75 - .35 * u), (0, .55, .50)), 32)
def S8():
    """the rat patrol marches; rats leave"""
    sky((.18, .0, .08), (.80, .05, .12), (1., .48, .10)); K = Kit(chute=False); R = Rat(.74); ground((.20, .09, .02), 600); grass((-3.4, 3.4, 1.6, 5.5), col=((.10, .30, .02), (.20, .40, .03), (.06, .22, .03)), h=.12, seed=9)
    P = Prop("rice-plant", .95); rnd = random.Random(14); [P.add((rnd.uniform(-2.8, 2.8), rnd.uniform(2.6, 4.6), 0), (0, 0, rnd.uniform(0, 6)), rnd.uniform(.8, 1.2)) for _ in range(30)]
    H = Prop("bamboo-hut", 2.3); H.add((-1.9, 6.0, 0), (0, 0, D2R(22))); H.add((2.1, 6.8, 0), (0, 0, D2R(-28)), 1.1); Q = Prop("cartoon-coconut-palm", 3.6); [Q.add((x, y, 0), (0, 0, x), 1.) for x, y in ((-3.3, 5.0), (3.4, 5.4), (.2, 8.0))]
    T0, T1 = T["S8"], T["S9"]
    cats = []
    for r in range(3):
        for c in range(4): i = r * 4 + c; cats.append((K.cats[i % 2].add((0, 0, 0)), -.75 + c * .50 + (.12 if r % 2 else -.06), -.55 + r * .58, i))
    rats = [(R.add((0, 0, 0)), x, y, d, ph) for x, y, d, ph in ((-.92, .15, -1, 0), (.95, .45, 1, 1.3), (-.82, .95, -1, 2.2), (.88, 1.25, 1, 3.1), (-1.15, 1.7, -1, 4.0), (1.10, 1.95, 1, 5.2))]
    sun((0, .5, .5), 1.2); rim(1.3, (0, .5, .6))
    fx = Fox((.0, 1.05, .0))
    for f, t, u, s_ in frames("S8"):
        for o, x, y, i in cats:
            b = abs(sin((t - T0) * 7.0 + (i % 4) * .25)); o.location = (x, y - .34 * (t - T0), .13 * b); o.scale = (1.0, 1.0, .93 + .13 * b); o.rotation_euler = (D2R(5 * b), 0, D2R((i * 7) % 12 - 6)); key(o, f, "location", "scale", "rotation_euler")
        for o, x, y, d, ph in rats:
            q = max(0, t - T0 - .70 - ph * .07); o.location = (x + d * (.75 * q + .5 * q * q), y + .5 * q, .10 * abs(sin(t * 18 + ph)) * (q > 0)); o.rotation_euler = (D2R(14) if q > 0 else 0, 0, D2R(100 * d) if q > 0 else D2R(-d * 12)); key(o, f, "location", "rotation_euler")
        fx.pose(f, loc=(0, 1.15 - .30 * (t - T0), .16 * abs(sin((t - T0) * 7.0))), head=(0, 4 * sin(t * 7), 0), eye="smug" if t > T0 + 1.2 else "open", ears=.0, tail=(60, 16 * sin(t * 7), 14), sq=.96 + .08 * abs(sin((t - T0) * 7.0)))
    cam_track("S8", lambda t, u: ((0, -4.3 - .5 * ease(u), 1.95), (0, .55, .40)), 34)
if __name__ == "__main__":
    mode = sys.argv[1]
    if mode == "stills":
        W, H, SP = map(int, sys.argv[2:5]); out = os.environ.get("ST", "/home/claude/fox_kit/st"); os.makedirs(out, exist_ok=True)
        for q in sys.argv[5:]:
            n, _, fr = q.partition(":"); s = setup(W, H, SP, exposure=float(os.environ.get("EXPO", .2))); t0 = time.time(); globals()[n](); tb = time.time() - t0; a, b = SHOT[n]
            for u in ([float(x) for x in fr.split(",")] if fr else [.5]):
                f = int(round(a + u * (b - a))); s.frame_set(f); t0 = time.time(); s.render.filepath = f"{out}/{n}_{int(u*100):03d}.jpg"; bpy.ops.render.render(write_still=True); print("STILL", n, f, "build", round(tb, 1), "render", round(time.time() - t0, 1), flush=True)
    else:
        out = sys.argv[2]; W, H, SP = map(int, sys.argv[3:6]); os.makedirs(out, exist_ok=True)
        for n in sys.argv[6:]:
            s = setup(W, H, SP, exposure=float(os.environ.get("EXPO", .2))); globals()[n](); a, b = SHOT[n]; half = os.environ.get("HALF") == "1"
            for f in range(a, b + 1, int(os.environ.get("STEP", 1))):
                p = f"{out}/{'h' if half else 'f'}_{f:04d}.jpg"
                if os.path.exists(p): continue
                s.frame_set(f, subframe=.5 if half else 0.); s.render.filepath = p + ".tmp.jpg"; bpy.ops.render.render(write_still=True); os.replace(p + ".tmp.jpg", p)
