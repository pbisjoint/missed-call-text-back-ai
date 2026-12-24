"""example_plug_shots.py - makes the two pictures in "8 Examples to beat".   ENGINE=<shorts_export> <bpy python> example_plug_shots.py out.png 540 960 6 [up]
CAM="x,y,z,look x,look y,look z,lens" and LOOK_AT="x,y" move the camera and the eyes."""
import sys, os, math, bpy
HERE = os.path.dirname(os.path.abspath(__file__)); ENG = os.environ["ENGINE"]   # ENGINE = the shorts_export folder of your working engine
sys.path.insert(0, HERE); sys.path.insert(0, ENG + "/scripts"); os.environ.setdefault("ZS_CACHE", ENG + "/assets")
import zshorts as z, face_kit as fk, plug_model as pm
W, H, SPP = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]); s = z.reset(W, H, fps=30, samples=SPP); z.look(s, mblur=False); s.cycles.denoising_input_passes = "RGB_ALBEDO_NORMAL"; s.cycles.transparent_max_bounces = 6
z.sky(z.ph_hdri("studio_small_03"), .35); R = math.radians; up = "up" in sys.argv
p = pm.build(cord=((0, 0, -1.30), (-.03, -.05, -1.62), (.15, -.25, -2.05), (.9, -.5, -2.3), (3.2, -.7, -2.0)) if up else ((0, 0, -1.30), (.03, -.05, -1.62), (.25, -.1, -2.0), (.9, -.2, -2.4), (2.6, -.3, -2.6))); pm.wall(); r = p["root"]
if up: r.rotation_euler = (0, 0, 0); r.location = (0, -.02, 0); p["face"].set(1, "happy", "laugh", "up", (0, 0))
else: r.rotation_euler = (R(-3), R(180 + 5), R(3)); r.location = (.02, -.56, .04); p["face"].set(1, "angry", "grit", "angry", tuple(float(v) for v in os.environ.get("LOOK_AT",".8,-.1").split(",")))
wallm = pm.rubber("paint", (1.0, .66, .04), .75, 0, .35, 9.); bpy.ops.mesh.primitive_plane_add(size=40, location=(0, .98, 0), rotation=(R(90), 0, 0)); bpy.context.object.data.materials.append(wallm)
sk = pm.sbox("skirting", (30, .16, .55), pm.rubber("skirt", (.98, .90, .80), .45, .3, .03), None, (0, .92, -2.62), 12, seg=6)
fl = pm.rubber("floor", (.0, .3, .3), .35, .35, .03); nt = fl.node_tree; b = nt.nodes["Principled BSDF"]; ck = nt.nodes.new("ShaderNodeTexChecker"); tc = nt.nodes.new("ShaderNodeTexCoord"); ck.inputs["Scale"].default_value = .62; ck.inputs["Color1"].default_value = (.0, .34, .34, 1); ck.inputs["Color2"].default_value = (.50, .86, .74, 1); nt.links.new(tc.outputs["Object"], ck.inputs["Vector"]); nt.links.new(ck.outputs[0], b.inputs["Base Color"])
bpy.ops.mesh.primitive_plane_add(size=40, location=(.4, 0.3, -2.90)); bpy.context.object.data.materials.append(fl)
def lamp(loc, e, c, sx, sy, look):
    d = bpy.data.lights.new("l", "AREA"); d.shape = "RECTANGLE"; d.size = sx; d.size_y = sy; d.energy = e; d.color = c; q = bpy.data.objects.new("l", d); s.collection.objects.link(q); q.location = loc; from mathutils import Vector; q.rotation_euler = (Vector(look) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
lamp((-3.4 if up else 3.0, -4.6, 4.2), 520, (1, .94, .86), 1.6, 1.6, (0, 0, 0)); lamp((3.6 if up else -3.6, -1.2, 1.2), 230, (.55, .75, 1), .5, 3.5, (0, -.2, 0)); lamp((-2.9 if up else 2.9, .2, 2.4), 130, (1, .55, .75), .5, 2.5, (0, 0, .3)); lamp((0, -5, -1.5), 60, (1, .8, .6), 3, 1, (0, 0, -.5))
c = bpy.data.cameras.new("c"); c.lens = 50 if not up else 52; c.sensor_fit = "VERTICAL"; c.sensor_height = 36; q = bpy.data.objects.new("c", c); s.collection.objects.link(q); CX,CY,CZ,TX,TY,TZ,LN = [float(v) for v in os.environ.get("CAM","-5.0,-6.4,.35,.02,.15,-.42,50").split(",")]; q.location = (CX if not up else 1.5, CY if not up else -6.6, CZ if not up else .35); c.lens = LN if not up else 52; t = bpy.data.objects.new("t", None); s.collection.objects.link(t); t.location = (TX if not up else .05, TY if not up else .1, TZ if not up else -.45); k = q.constraints.new("TRACK_TO"); k.target = t; k.track_axis = "TRACK_NEGATIVE_Z"; k.up_axis = "UP_Y"; c.dof.use_dof = True; c.dof.focus_object = p["body"]; c.dof.aperture_fstop = 4; s.camera = q
s.frame_set(1); s.render.filepath = sys.argv[1]; bpy.ops.render.render(write_still=True); print("DONE")
