import sys, os, math, bpy, random
from mathutils import Vector
sys.path.insert(0, "/home/claude/q"); import face_kit as fk, plug_model as pm
W, H, SPP, OUT = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]; R = math.radians
bpy.ops.wm.read_factory_settings(use_empty=True); s = bpy.context.scene; r = s.render; r.engine = "CYCLES"; r.resolution_x, r.resolution_y = W, H; r.film_transparent = True; c = s.cycles; c.samples = SPP; c.use_denoising = True; c.max_bounces = 4; s.view_settings.view_transform = "AgX"
try: s.view_settings.look = "AgX - Punchy"
except Exception: pass
w = bpy.data.worlds.new("w"); s.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.55, .72, 1, 1); w.node_tree.nodes["Background"].inputs[1].default_value = .55
skin = pm.rubber("gskin", (.86, .40, .29), .30, .55, .55, 26.); b = [n for n in skin.node_tree.nodes if n.type == "BSDF_PRINCIPLED"][0]; b.inputs["Subsurface Weight"].default_value = .35; b.inputs["Subsurface Radius"].default_value = (.25, .08, .04)
hair = pm.rubber("ghair", (.055, .025, .012), .5, .4, .5, 60.); shirt = pm.rubber("gshirt", (.90, .90, .86), .7, .1, .1); tie = pm.rubber("gtie", (.75, .02, .03), .5, .3, .1)
lip = pm.rubber("glip", (.72, .13, .13), .22, .7, .2, 30.); glint = fk.mat("gglint", (1, 1, 1), .3, 0, 3.); iris_m = fk.mat("giris", (.10, .30, .45), .15, .5); pupil_m = fk.mat("gpup", (.003, .003, .004), .1, .5); white = fk.mat("gwhite", (.92, .86, .82), .08, 1.)
nt = white.node_tree; wb = nt.nodes["Principled BSDF"]; no = nt.nodes.new("ShaderNodeTexNoise"); no.inputs["Scale"].default_value = 5; no.inputs["Detail"].default_value = 8; no.inputs["Distortion"].default_value = 2.2; ra = nt.nodes.new("ShaderNodeValToRGB"); e = ra.color_ramp.elements; e[0].position, e[0].color = .485, (.93, .88, .84, 1); e[1].position, e[1].color = .515, (.93, .88, .84, 1); m_ = e.new(.50); m_.color = (.80, .20, .16, 1); nt.links.new(no.outputs["Fac"], ra.inputs[0]); nt.links.new(ra.outputs[0], wb.inputs["Base Color"])
def sclera_ball(g, loc, r_): bpy.ops.mesh.primitive_uv_sphere_add(segments=64, ring_count=32, radius=r_, location=loc); o = bpy.context.object; o.parent = g; o.data.materials.append(white); o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
def disc(g, loc, d, r_, m): bpy.ops.mesh.primitive_uv_sphere_add(segments=40, ring_count=20, radius=r_, location=loc); o = bpy.context.object; o.parent = g; o.scale = (1, 1, .12); o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); o.data.materials.append(m); o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
def gerald(loc, sc, yaw=0, tilt=0, look=(0, 0), look2=None, body=True, mouth="grin", eyes="wide"):
    g = fk._empty("gerald", None, loc); g.scale = (sc,) * 3; g.rotation_euler = (0, R(tilt), R(yaw))
    pm.sbox("head", (2., 2., 2.), skin, g, p=14, seg=26)
    for sx, lk in ((-1, look), (1, look2 or look)):
        ex, ez = sx * .47, .22; sclera_ball(g, (ex, -.86, ez), .37); dx, dz = lk[0] * .16, lk[1] * .16; d = Vector((dx, -math.sqrt(.375 ** 2 - dx * dx - dz * dz), dz)); disc(g, Vector((ex, -.86, ez)) + d, d, .115, iris_m); disc(g, Vector((ex, -.86, ez)) + d * 1.035, d, .055, pupil_m); disc(g, Vector((ex - .035, -.90, ez + .045)) + d * 1.0, d, .016, glint)
        for k_, (zz, rr) in enumerate(((.30, .075), (-.31, .085))): pm.tube("lid", tuple((ex + .40 * math.cos(a_), -.99 - .10 * abs(math.sin(a_)), ez + (zz + .02) * (math.sin(a_) if zz > 0 else -math.sin(a_)) * (1 if zz > 0 else -1)) for a_ in [math.pi * q / 8 for q in range(9)]), rr, skin, g)
        pm.tube("bag", ((ex - .30, -1.0, ez - .44), (ex, -1.04, ez - .54), (ex + .30, -1.0, ez - .44)), .022, skin, g)
        for q in range(13): bx = ex - .33 + q * .055; lift = (.62 + .13 * math.sin(math.pi * q / 12)) if sx > 0 else (.44 - .012 * q); pm.tube("browhair", ((bx, -1.0, ez + lift + .03 * math.sin(q)), (bx + .05, -1.06, ez + lift + .085 + .03 * math.sin(q * 2))), .020, hair, g)
    pm.tube("lipu", ((-.34, -1.0, -.60), (-.16, -1.06, -.655), (0, -1.07, -.645), (.16, -1.06, -.655), (.34, -1.0, -.585)), .038, lip, g); pm.tube("lipl", ((-.33, -1.0, -.605), (-.15, -1.07, -.725), (0, -1.085, -.735), (.15, -1.07, -.725), (.33, -1.0, -.59)), .052, lip, g)
    pm.sbox("nose", (.30, .34, .44), skin, g, (0, -1.10, .02), 3.2, seg=12); pm.sbox("ear", (.16, .42, .52), skin, g, (-1.05, .05, .05), 3.5, seg=8); pm.sbox("ear", (.16, .42, .52), skin, g, (1.05, .05, .05), 3.5, seg=8)
    for i in range(6): t = pm.tube("combover", ((-1.02, -.55 + i * .22, .72), (-.6, -.62 + i * .22, 1.07), (.1, -.58 + i * .22, 1.10), (.75, -.50 + i * .22, 1.03)), .035, hair, g)          # six hairs, all to one side
    for sx in (-1, 1): pm.sbox("side", (.10, 1.3, .62), hair, g, (sx * 1.0, .32, .42), 8, seg=6)
    if body: pm.sbox("torso", (2., 1., 3.), shirt, g, (0, .0, -2.55), 14, seg=10); pm.sbox("tie", (.34, .10, 1.7), tie, g, (0, -.55, -1.95), 5, seg=8); [pm.sbox("arm", (.98, .98, 3.), shirt, g, (sx * 1.5, 0, -2.55), 14, seg=8) for sx in (-1, 1)]
    return g
MODE = sys.argv[5] if len(sys.argv) > 5 else "selfie"
if MODE == "selfie": gerald((1.62, 0, .12), 1.52, -8, 4, (-.55, -.10), (.25, .05), body=True)
if MODE == "icon": gerald((0, 0, 0), 1., 24, 0, (.35, 0), (.05, .0), body=False)
if MODE == "over": gerald((.15, 1.2, 1.15), 1.25, 0, 5, (-.05, -.9), (.05, -.75), body=True)
if MODE == "row":
    for i in range(6): gerald((-5.35 + i * 2.14, 6. , -.35 + (0, .10, -.05, .16, -.10, .22)[i]), .80 + .03 * i, (4, -5, 2, -8, 5, -3)[i], (2, -4, 1, 5, -3, 3)[i], ((0, 0), (.6, 0), (-.5, .3), (0, -.5), (.2, .2), (-.2, 0))[i], ((0, 0), (-.6, 0), (-.5, .3), (0, .5), (.2, .2), (.7, 0))[i])
if MODE == "crowd":
    gerald((1.62, 0, .12), 1.52, -8, 4, (-.55, -.10), (.25, .05), body=True); rnd = random.Random(4)
    for (x, y, z, k) in ((-4.75,6,1.35,.56),(-2.95,8,2.15,.56),(-1.35,8.5,2.45,.56),(.15,8,2.35,.56),(-6.9,10,2.55,.56),(-4.6,13,3.25,.56)): gerald((x, y, z), k, rnd.uniform(-6, 6), rnd.uniform(-5, 5), (rnd.uniform(-.2, .2), 0))
def lamp(loc, e, col, sx, sy, look): d = bpy.data.lights.new("l", "AREA"); d.shape = "RECTANGLE"; d.size, d.size_y, d.energy, d.color = sx, sy, e, col; o = bpy.data.objects.new("l", d); s.collection.objects.link(o); o.location = loc; o.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
DK = MODE == "over"
if DK: w.node_tree.nodes["Background"].inputs[1].default_value = .02
if not DK: lamp((-5, -6, 6), 1500, (1, .93, .82), 1.5, 1.5, (1, 0, 0))
lamp((6, 1, 2), 700 if not DK else 260, (.6, .8, 1) if not DK else (.35, .5, 1), .6, 4, (1.4, 0, 0))
if DK: lamp((-2.2, -3.2, -2.6), 95, (1, .62, .30), .5, .5, (.2, 1, .9))
lamp((-3, 3, 3), 500 if not DK else 60, (1, .7, .5), .6, 4, (1, 0, 0))
cam = bpy.data.cameras.new("c"); cam.lens = 35; o = bpy.data.objects.new("c", cam); s.collection.objects.link(o); s.camera = o; o.location = (0, -7.2, .1); o.rotation_euler = (R(90), 0, 0)
if MODE == "icon": cam.type = "ORTHO"; cam.ortho_scale = 2.75; o.location = (0, -8, 2.4); o.rotation_euler = (R(74), 0, 0)
if MODE == "over": o.location = (0, -4.6, -1.6); o.rotation_euler = (R(116), 0, 0); cam.lens = 24
if MODE == "row": cam.lens = 36; o.location = (0, -7.2, -.35)
s.frame_set(1); r.filepath = OUT; bpy.ops.render.render(write_still=True); print("DONE")
