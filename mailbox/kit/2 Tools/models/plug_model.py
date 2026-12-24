"""plug_model.py - a plug that reads as a plug at thumb size. Same sizes as ChatGPT's S1c scene: body 1.48 x .84 x 2.18, blades .52 and .30 high, slots .64 and .40, wall front at y .80.
  p = build(parent); p["face"].set(...) ; wall(parent)      Origin = centre of the body. Blades point to +Y, camera looks along +Y."""
import bpy, bmesh, math
from mathutils import Vector
import face_kit as fk
R = math.radians
def sbox(name, size, m, parent, loc=(0, 0, 0), p=5.0, taper=0.0, seg=22, mod=None):
    """soft box: a ball pressed into a box. p = 2 is a ball, 10 is nearly a box. No visible edges, no flat plastic look."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=2.0); bmesh.ops.subdivide_edges(bm, edges=bm.edges[:], cuts=seg, use_grid_fill=True)
    for v in bm.verts:
        c = v.co; n = (abs(c.x) ** p + abs(c.y) ** p + abs(c.z) ** p) ** (1 / p); q = c / n; t = 1 + taper * q.z; v.co = Vector((q.x * size[0] / 2 * t, q.y * size[1] / 2 * t, q.z * size[2] / 2))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free(); me.materials.append(m); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); o = bpy.data.objects.new(name, me); bpy.context.scene.collection.objects.link(o); o.parent = parent; o.location = loc; return o
def rubber(name, col, rough=.42, coat=.25, grain=.10, scale=70.):
    """moulded plastic: colour, fine grain, slightly uneven shine, light that goes in a little"""
    m = bpy.data.materials.get(name)
    if m: return m
    m = fk.mat(name, col, rough, coat, 0, .06); nt = m.node_tree; b = nt.nodes["Principled BSDF"]; b.inputs["Coat Roughness"].default_value = .18; tc = nt.nodes.new("ShaderNodeTexCoord")
    n1 = nt.nodes.new("ShaderNodeTexNoise"); n1.inputs["Scale"].default_value = scale; bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = grain; bp.inputs["Distance"].default_value = .01
    n2 = nt.nodes.new("ShaderNodeTexNoise"); n2.inputs["Scale"].default_value = 3.; n2.inputs["Detail"].default_value = 6.; mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = .35; mr.inputs["From Max"].default_value = .65; mr.inputs["To Min"].default_value = rough * .8; mr.inputs["To Max"].default_value = rough * 1.3
    L = nt.links.new; L(tc.outputs["Object"], n1.inputs["Vector"]); L(tc.outputs["Object"], n2.inputs["Vector"]); L(n1.outputs["Fac"], bp.inputs["Height"]); L(bp.outputs["Normal"], b.inputs["Normal"]); L(n2.outputs["Fac"], mr.inputs["Value"]); L(mr.outputs[0], b.inputs["Roughness"]); return m
def metal(name, col, rough=.24):
    m = fk.mat(name, col, rough); b = m.node_tree.nodes["Principled BSDF"]; b.inputs["Metallic"].default_value = 1.0
    if not b.inputs["Roughness"].is_linked:
        nt = m.node_tree; tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (60, 2, 60); n = nt.nodes.new("ShaderNodeTexNoise"); n.inputs["Scale"].default_value = 2.5; mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = rough * .6; mr.inputs["To Max"].default_value = rough * 1.9
        nt.links.new(tc.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs["Vector"], n.inputs["Vector"]); nt.links.new(n.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs[0], b.inputs["Roughness"])
    return m
def tube(name, pts, rad, m, parent, res=24):
    cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "3D"; cu.resolution_u = res; cu.bevel_depth = rad; cu.bevel_resolution = 8; cu.use_fill_caps = True; sp = cu.splines.new("BEZIER"); sp.bezier_points.add(len(pts) - 1)
    for b, p in zip(sp.bezier_points, pts): b.co = p; b.handle_left_type = b.handle_right_type = "AUTO"
    cu.materials.append(m); o = bpy.data.objects.new(name, cu); bpy.context.scene.collection.objects.link(o); o.parent = parent; return o
def build(parent=None, col=(.02, .22, .85), wide_x=.30, cord=((0, 0, -1.30), (.05, -.05, -1.75), (.45, -.35, -2.10), (1.2, -.5, -2.0), (2.4, -.6, -2.6))):
    """wide_x: side of the wide blade when the plug is the right way up"""
    root = fk._empty("plug", parent); S = rubber("plug_blue", col); D = rubber("plug_dark", tuple(c * .30 for c in col), .5, .15); BR = metal("plug_brass", (.95, .62, .22)); OR = rubber("plug_wide", (1.0, .16, .01), .28, .6, .03)
    body = sbox("body", (1.48, .84, 2.18), S, root, p=5.5, taper=.05); sbox("back", (1.30, .22, 1.94), D, root, (0, .36, 0), 6)                                        # darker foot against the wall
    for i in range(5):
        for sx in (-1, 1): sbox("grip", (.12, .50, .085), S, root, (sx * .715, .02, -.62 + i * .155 - .10), 4, seg=8)                                           # finger ridges on both sides
    for sx, h, m in ((1, .52, OR), (-1, .30, BR)):
        b = sbox("blade", (.13, 1.02, h), m, root, (sx * wide_x, .82, .05), 9, seg=14); bm = bmesh.new(); bm.from_mesh(b.data)
        for v in bm.verts:
            if v.co.y > .40: k = (v.co.y - .40) / .11; v.co.x *= 1 - .45 * k; v.co.z *= 1 - .10 * k                                                              # pressed tip
        bm.to_mesh(b.data); bm.free()
    for i in range(5): r = .23 - i * .018; bpy.ops.mesh.primitive_torus_add(major_radius=r * .62, minor_radius=r * .42, major_segments=48, minor_segments=20, location=(0, 0, -1.10 - i * .085)); t = bpy.context.object; t.parent = root; t.data.materials.append(D); t.data.polygons.foreach_set("use_smooth", [True] * len(t.data.polygons))   # ribbed neck
    c = tube("cord", cord, .092, D, root); f = fk.Face(root, fk.flat(-.425), size=1.86, at=(0, .10), skin=S, name="plug", iris=(.42, .16, .03), cheek_x=.285); return dict(root=root, face=f, cord=c, body=body)
def wall(parent=None, wide_x=.30, z0=0.0, y=.80, col=(.93, .92, .88)):
    """wall plate with two real holes. y = its front"""
    P = rubber("plate", col, .30, .45, .02, 40); B = fk.mat("hole", (.004, .004, .005), .8); r = fk._empty("wall_plate", parent, (0, y + .09, z0)); o = sbox("plate", (1.99, .18, 2.35), P, r, p=9, seg=30)
    for sx, h in ((1, .64), (-1, .40)):
        q = sbox("cut", (.24, .60, h), B, r, (sx * wide_x, 0, .05), 9, seg=10); m = o.modifiers.new("hole", "BOOLEAN"); m.object = q; m.operation = "DIFFERENCE"; m.solver = "EXACT"; q.hide_render = True; q.hide_viewport = True; sbox("deep", (.30, .02, h + .06), B, r, (sx * wide_x, .070, .05), 9, seg=4)
    for zz in (.86,): s_ = sbox("screw", (.17, .05, .17), metal("screw", (.75, .75, .78), .3), r, (0, -.095, zz), 2.3, seg=10); sbox("slot", (.13, .02, .026), B, r, (0, -.122, zz), 8, seg=4).rotation_euler = (0, R(28), 0)
    return r
