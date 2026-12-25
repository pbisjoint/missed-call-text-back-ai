"""The octopus Short, a start: two finished stills out of ready-made models only. Go on from here like example/goatfilm.py.
  python octostart.py tank|sea <out.png> <w> <h> <samples>
split(slug, height, z)  cuts a ready-made model at a height into two parts: the lid comes off the aquarium, the cap off the guard
tint(mesh, ...)         changes the colour of the model's own picture (texture), never its shape"""
import sys, os; HERE = os.path.dirname(os.path.abspath(__file__)); K = HERE if os.path.exists(HERE + "/ready.py") else os.path.dirname(HERE); sys.path.insert(0, K)
from world import *
from ready import *; from ready import _mesh
import colorsys
def split(slug, height, z, by="z"):
    me = _mesh(slug, height, by); out = []
    for up in (False, True):
        m = me.copy(); bm = bmesh.new(); bm.from_mesh(m); g = bmesh.ops.bisect_plane(bm, geom=bm.verts[:] + bm.edges[:] + bm.faces[:], plane_co=(0, 0, z), plane_no=(0, 0, 1), clear_inner=up, clear_outer=not up); bm.to_mesh(m); bm.free(); out.append(m)
    return out
def obj(me, loc=(0, 0, 0), rot=(0, 0, 0), sc=1., parent=None): o = bpy.data.objects.new(me.name, me); link(o, parent); o.location = loc; o.rotation_euler = rot; o.scale = (sc,) * 3; return o
def tint(me, hue, sat=1., val=1., only=None, wet=.0):
    """turns every colour of the texture to one hue; only=(from, to) touches just this part of the colour circle"""
    for m in me.materials:
        b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"); L = b.inputs["Base Color"].links
        if L and L[0].from_node.type == "TEX_IMAGE":
            im = L[0].from_node.image.copy(); a = np.empty(len(im.pixels), np.float32); im.pixels.foreach_get(a); a = a.reshape(-1, 4); r, g, b_ = a[:, 0], a[:, 1], a[:, 2]; mx, mn = a[:, :3].max(1), a[:, :3].min(1); d = np.maximum(mx - mn, 1e-6)
            h = np.where(mx == r, ((g - b_) / d) % 6, np.where(mx == g, (b_ - r) / d + 2, (r - g) / d + 4)) / 6; s = d / np.maximum(mx, 1e-6); hit = s > .12
            if only: hit &= (h >= only[0]) & (h <= only[1])
            h2, s2, v2 = np.full_like(h, hue), np.clip(s * sat, 0, 1), np.clip(mx * val, 0, 1); i = np.floor(h2 * 6).astype(int) % 6; f = h2 * 6 - np.floor(h2 * 6); p, q, t = v2 * (1 - s2), v2 * (1 - f * s2), v2 * (1 - (1 - f) * s2)
            for c, T in enumerate(((v2, q, p, p, t, v2), (t, v2, v2, q, p, p), (p, p, t, v2, v2, q))): a[hit, c] = np.choose(i[hit], [x[hit] for x in T])
            im.pixels.foreach_set(a.ravel()); im.update(); im.pack(); L[0].from_node.image = im
        if wet: b.inputs["Coat Weight"].default_value = wet; b.inputs["Coat Roughness"].default_value = .06; b.inputs["Roughness"].default_value = .32
WATER = lambda: (lambda m: (setattr(m.node_tree.nodes["Principled BSDF"].inputs["Transmission Weight"], "default_value", 1.), setattr(m.node_tree.nodes["Principled BSDF"].inputs["IOR"], "default_value", 1.33), m)[-1])(mat("drop", (.75, .95, 1.), .02))
def drops(P, m, seed=1):
    rnd = random.Random(seed); bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=1); b = bpy.context.object; b.data.materials.append(m); b.data.polygons.foreach_set("use_smooth", [True] * len(b.data.polygons)); b.hide_render = True
    for (x, y, z, r, s) in P: o = bpy.data.objects.new("drop", b.data); link(o); o.location = (x, y, z); o.scale = (r, r, r * s); o.rotation_euler = (rnd.uniform(-.6, .6), rnd.uniform(-.6, .6), 0)
def cap_on(parent, z, sc, rot=(0, 0, 0)): me = split("cartoon-security-guard", 2.6, 2.13)[1]; me.transform(Matrix.Translation((0, 0, -2.13))); return obj(me, (0, 0, z), rot, sc, parent)
def octopus(h, hue=.055): me = _mesh("cartoon-octopus", h); tint(me, hue, 1.75, 1.12, (.70, .86), wet=.9); return me
def look(p, q, lens, focus=None, f=2.8, roll=0.):
    cam = camera(p, q, lens, (V(focus) - V(p)).length if focus else None, f); S().camera = cam; cam.rotation_mode = "XYZ"; cam.rotation_euler.rotate_axis("Z", D2R(roll)); return cam
V = Vector; rnd = random.Random(4)
def tank():
    """0.0 s. He is already halfway out. Glowing tank, dark corridor, one red EXIT lamp, the guard asleep with his cap on"""
    night_world(k=.10); box((0, 0, -.05), (30, 30, .1), mat("floor", (.02, .03, .05), .16)); box((0, 4.6, 4), (30, .1, 10), mat("wall", (.05, .055, .10), .7)); box((0, 0, .32), (3.2, 1.7, .64), mat("desk", (.07, .035, .03), .5))
    low, lid = split("home-fish-aquarium", 1.55, 1.36); obj(low, (0, 0, .64)); obj(lid, (-.30, 1.62, .98), (D2R(38), D2R(-7), 0))
    o = octopus(1.62); obj(o, (-.34, -.14, 1.74), (D2R(8), D2R(-9), D2R(14)))
    drops([(rnd.gauss(-.3, .45), rnd.uniform(-.95, -.68), 2.08 - 1.3 * rnd.random() ** 1.6, rnd.uniform(.008, .021), rnd.uniform(1.2, 3.2)) for i in range(95)], WATER())
    box((.98, 4.5, 4.35), (1.05, .08, .46), mat("exit", (1., .015, .015), .4, emit=5.)); T = txt("EXIT", .40, mat("t", (1, 1, 1), .4, emit=5.)); T.location = (.98, 4.42, 4.35); T.rotation_euler = (D2R(90), 0, 0); light("AREA", (1.0, 3.9, 4.1), 170, (1., .03, .03), .9, (.7, 0, 1.6))
    box((.86, 1.55, .55), (1.2, 1.0, 1.1), mat("chair", (.10, .04, .16), .6)); fx = Fox((.80, 1.35, 1.10), D2R(-14)); fx.pose(1, head=(10, 14, 0), eye="blink", ears=.5, tail=(8, 0, 0)); cap_on(fx.neck, TOPZ - .14, .72)
    light("AREA", (0, -1.0, 1.35), 60, (.10, .85, 1.), 1.6, (0, 1, 1.3)); light("AREA", (.1, .1, 2.10), 150, (.12, .85, 1.), 1.2, (0, 0, 5)); light("AREA", (-3.2, -4.2, 4.4), 330, (1., .86, .66), 1.4, (-.2, 0, 2.3)); light("AREA", (3.4, 1.0, 3.6), 260, (.25, .45, 1.), 1.2, (0, 0, 2.2)); light("AREA", (1.9, -1.4, 3.2), 120, (.45, .80, 1.), .8, (.8, 1.3, 2.2))
    look((-.25, -6.1, 1.95), (.10, 0, 1.92), 42, (-.3, -.9, 2.4), 2.2, 2)
def sea():
    """13.8 s, the biggest picture of the film: out like a cork, in front of the moon, with the cap"""
    night_world(k=.9); w = mat("sea", (.004, .06, .10), .06); bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 20, 0)); p = bpy.context.object; p.data.materials.append(w); n = w.node_tree; b = n.nodes["Principled BSDF"]; t = n.nodes.new("ShaderNodeTexNoise"); t.inputs["Scale"].default_value = 26; u = n.nodes.new("ShaderNodeBump"); u.inputs["Strength"].default_value = .55; n.links.new(t.outputs[0], u.inputs["Height"]); n.links.new(u.outputs[0], b.inputs["Normal"])
    moon((.3, 26, 9.6), 7.4, 2.2); o = octopus(2.5); hero = obj(o, (.05, 0, 2.55), (D2R(10), D2R(15), D2R(8))); cap_on(hero, 2.20, 1.22, (D2R(-4), D2R(5), 0))
    P = []
    for i in range(430):
        a = rnd.uniform(0, 2 * math.pi); h = rnd.random() ** 1.5; r = .25 + 1.75 * h * rnd.uniform(.55, 1.1); P.append((r * math.cos(a) + .25 * h, r * math.sin(a), 3.5 * h * rnd.uniform(.45, 1.) + .05, rnd.uniform(.014, .085) * (1.25 - .7 * h), rnd.uniform(1., 2.1)))
    drops(P, WATER()); foam = mat("foam", (.85, .97, 1.), .5); drops([(rnd.gauss(0, .75), rnd.gauss(0, .5), rnd.uniform(0, .10) + .55 * rnd.random() ** 5, rnd.uniform(.02, .10), .7) for i in range(520)], foam, 2)
    light("AREA", (-3.6, -5.2, 4.2), 620, (1., .84, .62), 1.6, (0, 0, 3.4)); light("AREA", (2.6, 4.2, 5.4), 1300, (.62, .82, 1.), 2.2, (0, 0, 3)); light("AREA", (-3.4, 3.2, 2.0), 520, (.95, .30, .75), 1.4, (0, 0, 3)); light("AREA", (0, -1.8, .3), 90, (.2, .9, 1.), 1.4, (0, 0, 3))
    look((.0, -8.4, 1.15), (.10, 0, 3.05), 40, (0, -.8, 3.6), 5.6, -4)
if __name__ == "__main__":
    w, out, W, H, spp = sys.argv[1], sys.argv[2], *map(int, sys.argv[3:6]); setup(W, H, spp, exposure=.2); globals()[w](); r = S().render; r.resolution_x, r.resolution_y = W, H; r.resolution_percentage = 100; S().cycles.samples = spp; r.image_settings.file_format = "PNG"; r.filepath = os.path.abspath(out); S().frame_set(1); bpy.ops.render.render(write_still=True); print("STILL", w)
