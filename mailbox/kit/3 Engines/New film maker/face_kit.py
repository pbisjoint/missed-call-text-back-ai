"""face_kit.py - one good face for every object. Blender 4.2 or newer (bpy). Round eyes that really turn, eyelids, one mouth that melts from shape to shape.

  import face_kit as fk
  f = fk.Face(parent, surf=fk.flat(-0.42), size=1.0, skin=body_material)     # surf(x, z) gives y of the object's front, camera looks along +Y
  f = fk.Face(parent, surf=fk.round_(0.50), at=(0, 1.3), skin=...)           # on a can of radius 0.5, face centre at x 0, z 1.3
  f.set(1,  eyes="open", mouth="shout", brow="worried", look=(0, 0))         # frame 1
  f.set(13, eyes="squeeze", mouth="grit", brow="angry")                      # melts there from the last key
  f.blink(40)                                                                 # 7 frames, natural
Every shape is a mix of a few numbers, so half way between two moods is a mood too. No swapping of parts, no popping."""
import bpy, bmesh, math
from mathutils import Vector
R = math.radians
def flat(y): return lambda x, z: y
def round_(r, y0=0.0): return lambda x, z: y0 - math.sqrt(max(r * r - x * x, 1e-4))
# upper lid, lower lid: 0 = hidden, 1 = closed to the middle
EYES = dict(open=(.10, .04), wide=(-.05, -.05), sleepy=(.62, .10), smug=(.52, .30), happy=(.06, .60), joy=(-.05, 1.30), squeeze=(1.02, 1.10), closed=(1.18, .80), angry=(.40, .28), sad=(.30, .05))
# height, tilt (degrees, + = inner end down = angry), bend
BROW = dict(calm=(.00, 0, .03), worried=(.07, -20, .02), angry=(-.07, 24, .00), up=(.075, -5, .05), sad=(.03, -26, .02), smug=(.03, 8, .05), flat=(-.02, 0, .0))
# half width, opening, corners up (+) or down (-), roundness (0 = flat top like a grin, 1 = O), teeth, tongue, wobble
MOUTH = dict(smile=(.23, .000, .075, 0, 0, 0, 0), frown=(.21, .000, -.075, 0, 0, 0, 0), line=(.17, .000, .000, 0, 0, 0, 0), smirk=(.19, .000, .035, 0, 0, 0, .0), wobble=(.21, .000, -.020, 0, 0, 0, .030),
             grin=(.27, .150, .070, 0.10, .36, .45, 0), laugh=(.29, .270, .080, 0.12, .24, .50, 0), shout=(.19, .290, -.010, .85, .17, .42, 0), oh=(.095, .150, .000, 1.0, 0, .0, 0), grit=(.25, .125, -.030, .25, 1.0, 0, .008), uh=(.15, .070, -.030, .5, 0, .3, 0))
N = 33                                                                          # columns of the mouth
def mat(name, col, rough=.4, coat=0., emit=0., sss=0., noise=0.):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]; I = b.inputs
    I["Base Color"].default_value = (*col, 1); I["Roughness"].default_value = rough; I["Coat Weight"].default_value = coat; I["Coat Roughness"].default_value = .03
    I["Emission Color"].default_value = (*col, 1); I["Emission Strength"].default_value = emit; I["Subsurface Weight"].default_value = sss; I["Subsurface Radius"].default_value = (.05, .02, .01)
    return m
def _mesh(name, V, F, m, parent, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata(V, [], F); me.materials.append(m); me.polygons.foreach_set("use_smooth", [smooth] * len(me.polygons)); me.update()
    o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.parent = parent; return o
def _empty(name, parent, loc=(0, 0, 0)):
    o = bpy.data.objects.new(name, None); bpy.context.scene.collection.objects.link(o); o.parent = parent; o.location = loc; return o
def _cap(name, rad, deg, m, parent, axis=(0, -1, 0), rings=14, seg=72):
    """part of a ball around `axis`, `deg` from the middle to the edge"""
    q = Vector((0, 0, 1)).rotation_difference(Vector(axis).normalized()); V = [q @ Vector((0, 0, rad))]; F = []
    for i in range(1, rings + 1):
        a = R(deg) * i / rings
        V += [q @ Vector((rad * math.sin(a) * math.cos(2 * math.pi * k / seg), rad * math.sin(a) * math.sin(2 * math.pi * k / seg), rad * math.cos(a))) for k in range(seg)]
    F += [(0, 1 + k, 1 + (k + 1) % seg) for k in range(seg)]
    for i in range(rings - 1):
        a, b = 1 + i * seg, 1 + (i + 1) * seg; F += [(a + k, b + k, b + (k + 1) % seg, a + (k + 1) % seg) for k in range(seg)]
    return _mesh(name, V, F, m, parent)
def _iris(name, col):
    m = mat(name, col, .30, .15, .10); nt = m.node_tree
    if nt.nodes.get("ring"): return m
    b = nt.nodes["Principled BSDF"]; tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); r = nt.nodes.new("ShaderNodeValToRGB"); r.name = "ring"
    nt.links.new(tc.outputs["Object"], sp.inputs[0]); neg = nt.nodes.new("ShaderNodeMath"); neg.operation = "MULTIPLY"; neg.inputs[1].default_value = -1; nt.links.new(sp.outputs["Y"], neg.inputs[0]); nt.links.new(neg.outputs[0], r.inputs[0])
    e = r.color_ramp.elements; e[0].position = .74; e[0].color = (*[c * .10 for c in col], 1); e[1].position = .80; e[1].color = (*col, 1); x = e.new(.93); x.color = (*[min(1, c * 1.7 + .04) for c in col], 1)
    nt.links.new(r.outputs[0], b.inputs["Base Color"]); return m
def _blush(name, col):
    m = bpy.data.materials.get(name)
    if m: return m
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = .6
    tc = nt.nodes.new("ShaderNodeTexCoord"); ln = nt.nodes.new("ShaderNodeVectorMath"); ln.operation = "LENGTH"; r = nt.nodes.new("ShaderNodeMapRange"); r.interpolation_type = "SMOOTHSTEP"
    r.inputs["From Min"].default_value = .35; r.inputs["From Max"].default_value = 1.0; r.inputs["To Min"].default_value = .80; r.inputs["To Max"].default_value = 0.0
    a = nt.nodes.new("ShaderNodeAttribute"); a.attribute_name = "uvw"; nt.links.new(a.outputs["Vector"], ln.inputs[0]); nt.links.new(ln.outputs["Value"], r.inputs["Value"]); nt.links.new(r.outputs[0], b.inputs["Alpha"]); return m
def _teeth(x0, k):
    """white with thin grey gaps, so a grin reads as teeth and not as paper"""
    m = mat("fk_teeth", (.92, .90, .84), .20, .6, .06); nt = m.node_tree
    if nt.nodes.get("gaps"): return m
    b = nt.nodes["Principled BSDF"]; tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); a = nt.nodes.new("ShaderNodeMath"); a.operation = "PINGPONG"; a.inputs[1].default_value = .036 * k; o = nt.nodes.new("ShaderNodeMath"); o.operation = "ADD"; o.inputs[1].default_value = 10 * .072 * k - x0
    r = nt.nodes.new("ShaderNodeMapRange"); r.name = "gaps"; r.interpolation_type = "SMOOTHSTEP"; r.inputs["From Min"].default_value = .0; r.inputs["From Max"].default_value = .0060 * k; mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.inputs[6].default_value = (.36, .30, .28, 1); mx.inputs[7].default_value = (.92, .90, .84, 1)
    L = nt.links.new; L(tc.outputs["Object"], sp.inputs[0]); L(sp.outputs["X"], o.inputs[0]); L(o.outputs[0], a.inputs[0]); L(a.outputs[0], r.inputs["Value"]); L(r.outputs[0], mx.inputs[0]); L(mx.outputs[2], b.inputs["Base Color"]); return m
class Face:
    def __init__(s, parent, surf, size=1.0, at=(0, 0), skin=None, iris=(.05, .20, .55), gap=.185, eye=.145, name="face", cheeks=(1.0, .16, .18), cheek_x=.315):
        s.k, s.at, s.surf, s.name = size, at, surf, name; k = size; s.last = {}; ax, az = at
        s.root = _empty(name, parent); W = mat("fk_white", (.93, .93, .92), .22, .35, .12); P = mat("fk_pupil", (.004, .004, .006), .35, .12); G = mat("fk_glint", (1, 1, 1), .2, 0, 2.2); INK = mat("fk_ink", (.012, .008, .012), .30, .6)
        lid = skin or mat("fk_lid", (.10, .30, .85), .35, .4); s.eyes = []; s.brows = []
        for sx in (-1, 1):
            x = ax + sx * gap * k; z = az + .10 * k; e = _empty(f"{name}_eye{sx}", s.root, (x, surf(x, z) + .012 * k, z)); r = eye * k; e.scale = (r, r * .46, r * 1.10)
            dx = .01; n = (surf(x + dx, z) - surf(x - dx, z)) / (2 * dx); e.rotation_euler = (0, 0, math.atan(n))
            _cap(name + "_white", 1.0, 100, W, e, rings=26); g = _empty(name + "_gaze", e); _cap(name + "_iris", 1.006, 42, _iris("fk_iris_" + name, iris), g); _cap(name + "_pupil", 1.013, 25, P, g)
            _cap(name + "_glint1", 1.030, 9.5, G, e, (-.30, -1, .40), 6, 32); _cap(name + "_glint2", 1.030, 4.5, G, e, (.28, -1, -.26), 5, 24)
            up = _cap(name + "_lidU", 1.050, 90, lid, e, (0, 0, 1), 22); lo = _cap(name + "_lidL", 1.050, 90, lid, e, (0, 0, -1), 22); s.eyes.append((g, up, lo))
            ring = [(1.075 * math.cos(q), 1.075 * math.sin(q), 0) for q in (R(-190 + 200 * i / 40) for i in range(41))]      # lash line on the edge of the upper lid, front half only
            s._tube(up, INK, ring, [.034 * (.25 + .75 * math.sin(math.pi * (i + 1) / 42) ** .6) for i in range(41)], 10)
            for l in (up, lo): x_ = l.modifiers.new("thick", "SOLIDIFY"); x_.thickness = .055; x_.offset = 1
            b = _empty(f"{name}_brow{sx}", s.root, (x, surf(x, z + .23 * k) - .030 * k, z + .215 * k)); b.rotation_euler = e.rotation_euler; m = _empty(name + "_browT", b); s.brows.append((sx, b, m, b.location.z)); s._tube(m, INK, [(-.105 * k + .21 * k * i / 16, 0, .028 * k * (1 - ((i - 8) / 8) ** 2)) for i in range(17)], [.0205 * k * (.62 + .38 * math.sin(math.pi * (i + 1.2) / 18.4)) for i in range(17)])
            cx, cz = ax + sx * cheek_x * k, az - .075 * k; V, F, U = [(cx, surf(cx, cz) - .004 * k, cz)], [], [(0, 0, 0)]
            for i in range(1, 9):
                for a in range(40):
                    q = 2 * math.pi * a / 40; u, w = math.cos(q) * i / 8, math.sin(q) * i / 8; X, Z = cx + u * .085 * k, cz + w * .060 * k; V.append((X, surf(X, Z) - .004 * k, Z)); U.append((u, w, 0))
            F += [(0, 1 + a, 1 + (a + 1) % 40) for a in range(40)]
            for i in range(7): F += [(1 + i * 40 + a, 41 + i * 40 + a, 41 + i * 40 + (a + 1) % 40, 1 + i * 40 + (a + 1) % 40) for a in range(40)]
            c = _mesh(name + "_cheek", V, F, _blush("fk_blush", cheeks), s.root); at_ = c.data.attributes.new("uvw", "FLOAT_VECTOR", "POINT"); at_.data.foreach_set("vector", [t for u in U for t in u])
        CAV = mat("fk_cavity", (.10, .006, .012), .55); T = _teeth(ax, k); TG = mat("fk_tongue", (.80, .085, .11), .28, .7, .05, .25); s.parts = {}
        for part, m, off in (("cavity", CAV, .006), ("tongue", TG, .012), ("teeth", T, .016), ("lip", INK, .020)):
            V, F = s._shape(part, MOUTH["line"], off); o = _mesh(f"{name}_{part}", V, F, m, s.root); o.shape_key_add(name="Basis")
            for st, p in MOUTH.items():
                kb = o.shape_key_add(name=st); kb.data.foreach_set("co", [c for v in s._shape(part, p, off)[0] for c in v])
            s.parts[part] = o
        s.set(1, "open", "smile", "calm")
    def _tube(s, parent, m, pts, rads, seg=16):
        V, F = [], []; n = len(pts)
        for i, p in enumerate(pts):
            a, b = Vector(pts[max(0, i - 1)]), Vector(pts[min(n - 1, i + 1)]); t = (b - a).normalized(); u = Vector((0, 1, 0)); w = t.cross(u).normalized()
            V += [tuple(Vector(p) + (u * math.cos(2 * math.pi * j / seg) * .8 + w * math.sin(2 * math.pi * j / seg)) * rads[i]) for j in range(seg)]
        for i in range(n - 1): F += [(i * seg + j, i * seg + (j + 1) % seg, (i + 1) * seg + (j + 1) % seg, (i + 1) * seg + j) for j in range(seg)]
        for e, d in ((0, -1), (n - 1, 1)):                                       # round ends
            t = (Vector(pts[e]) - Vector(pts[e - d])).normalized(); base = [Vector(V[e * seg + j]) for j in range(seg)]; prev = e * seg
            for h in range(1, 6):
                q = R(90) * h / 6; st = len(V); V += [tuple(Vector(pts[e]) + (v - Vector(pts[e])) * math.cos(q) + t * rads[e] * math.sin(q)) for v in base]
                F += [(prev + j, prev + (j + 1) % seg, st + (j + 1) % seg, st + j) if d > 0 else (prev + j, st + j, st + (j + 1) % seg, prev + (j + 1) % seg) for j in range(seg)]; prev = st
            V.append(tuple(Vector(pts[e]) + t * rads[e])); F += [(prev + j, prev + (j + 1) % seg, len(V) - 1) for j in range(seg)]
        return _mesh(s.name + "_tube", V, F, m, parent)
    def _edges(s, p):
        w, op, cor, rnd, _, _, wob = p; out = []
        for i in range(N):
            u = -1 + 2 * i / (N - 1); c = math.sqrt(max(0, 1 - u * u)); curve = cor * (u * u) + wob * math.sin(u * 11); half = op * c ** (.55 if rnd < .3 else .9)
            top = curve + half * (.16 + .34 * rnd) if op else curve; bot = curve - half * (.84 - .34 * rnd) if op else curve
            if op and rnd < .3: top = curve * .55 + cor * .20 + half * .10
            if op and top < bot: top = bot
            if abs(u) == 1 and op: top = bot = (top + bot) / 2
            out.append((u * w, top, bot))
        return out
    def _shape(s, part, p, off):
        k = s.k; ax, az = s.at; z0 = az - .175 * k; E = s._edges(p); V, F = [], []; y = lambda x, z, o: s.surf(x, z) - o * k
        if part == "lip":                                                        # one closed tube around the opening
            loop = [(x, t) for x, t, b in E] + [(x, b) for x, t, b in E[::-1]]; n = len(loop); seg = 10; op = p[1]
            for i, (x, z) in enumerate(loop):
                a, b = loop[i - 1], loop[(i + 1) % n]; dx, dz = b[0] - a[0], b[1] - a[1]; L = math.hypot(dx, dz) or 1e-6; nx, nz = -dz / L, dx / L
                if i in (0, N, N - 1, n - 1): nx, nz = (-1, 0) if i in (0, n - 1) else (1, 0)
                r = (.0135 if op else .0165) * (.70 + .30 * math.sqrt(max(0, 1 - (x / (p[0] or 1)) ** 2)))
                for j in range(seg):
                    q = 2 * math.pi * j / seg; X = ax + (x + nx * math.sin(q) * r) * k; Z = z0 + (z + nz * math.sin(q) * r) * k; V.append((X, y(X, Z, off) - math.cos(q) * r * k * .9, Z))
            for i in range(n): a, b = i * seg, ((i + 1) % n) * seg; F += [(a + j, a + (j + 1) % seg, b + (j + 1) % seg, b + j) for j in range(seg)]
            return V, F
        rows = 5
        for x, t, b in E:
            u = x / (p[0] or 1); h = t - b
            if part == "teeth": lo = max(b, t - p[4] * (max(e[1] - e[2] for e in E) or 0)); hi = t if p[4] else b; lo = lo if p[4] else b
            elif part == "tongue": lo = b; hi = min(t, b + p[5] * h * (1 - .55 * u * u) * (1 - .10 * math.exp(-(u / .10) ** 2))) if p[5] else b
            else: lo, hi = b, t
            for j in range(rows + 1):
                f = j / rows; z = lo + (hi - lo) * f; bulge = math.sin(math.pi * f) * (.022 if part == "tongue" else .010 if part == "teeth" else 0) * min(1, (hi - lo) / .04); X, Z = ax + x * k, z0 + z * k; V.append((X, y(X, Z, off + bulge), Z))
        for i in range(N - 1): a, b = i * (rows + 1), (i + 1) * (rows + 1); F += [(a + j, b + j, b + j + 1, a + j + 1) for j in range(rows)]
        return V, F
    # ---- moving
    def set(s, frame, eyes=None, mouth=None, brow=None, look=None, amount=1.0):
        """keys the whole face at this frame. Leave something out and it stays as it was. look = (-1..1 left right, -1..1 down up)"""
        s.last = dict(s.last, **{a: b for a, b in dict(eyes=eyes, mouth=mouth, brow=brow, look=look).items() if b is not None}); L = s.last; U, Lw = EYES[L.get("eyes", "open")]; lx, lz = L.get("look", (0, 0)); h, tilt, bend = BROW[L.get("brow", "calm")]
        for (g, up, lo), (sx, b, m, z) in zip(s.eyes, s.brows):
            g.rotation_euler = (R(-24 * lz), 0, R(30 * lx)); g.keyframe_insert("rotation_euler", frame=frame)
            up.rotation_euler = (R(-78 * (1 - U)), 0, 0); lo.rotation_euler = (R(78 * (1 - Lw)), 0, 0); up.keyframe_insert("rotation_euler", frame=frame); lo.keyframe_insert("rotation_euler", frame=frame)
            b.location.z = z + h * s.k; b.keyframe_insert("location", frame=frame); m.rotation_euler = (0, R(-tilt * sx), 0); m.keyframe_insert("rotation_euler", frame=frame); m.scale = (1, 1, 1 + bend * 8); m.keyframe_insert("scale", frame=frame)
        for o in s.parts.values():
            for kb in o.data.shape_keys.key_blocks[1:]: kb.value = 1.0 if kb.name == L.get("mouth", "smile") else 0.0; kb.keyframe_insert("value", frame=frame)
    def blink(s, frame):
        for g, up, lo in s.eyes:
            for o, sh, amp in ((up, -1, 78), (lo, 1, 20)):
                a = o.rotation_euler.x
                for f, v in ((frame, a), (frame + 2, a * 0 if o is up else a * .75), (frame + 3, a * 0 if o is up else a * .75), (frame + 7, a)): o.rotation_euler.x = v; o.keyframe_insert("rotation_euler", index=0, frame=f)
                o.rotation_euler.x = a
