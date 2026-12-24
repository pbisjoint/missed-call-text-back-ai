"""better_look.py - makes an existing scene look less like plastic boxes. Call upgrade(scene) once, after the scene is built, before rendering.
Each step can be switched off, so its effect can be compared: upgrade(s, steps={"bevel","coat","glow","rim","detail"})"""
import bpy, math
FULL = {"bevel", "coat", "glow", "rim", "detail"}
def _p(m):
    return m.node_tree.nodes.get("Principled BSDF") if m and m.use_nodes and m.node_tree else None
def upgrade(s, steps=FULL, log=True):
    n = dict(bevel=0, coat=0, glow=0, rim=0, detail=0)
    for m in bpy.data.materials:
        b = _p(m)
        if not b: continue
        metal = b.inputs["Metallic"].default_value; rough = b.inputs["Roughness"].default_value; name = m.name.lower()
        eye = name.startswith("eyew") or name.startswith("ink")
        if "glow" in steps and not m.name.lower().startswith(("water", "foam")):       # self-lit paint has no shape: let the lamps draw it
            e = b.inputs["Emission Strength"]
            if not e.is_linked and e.default_value > 0: e.default_value *= 0.30; n["glow"] += 1
        if "coat" in steps:
            if eye: b.inputs["Roughness"].default_value = 0.08; b.inputs["Coat Weight"].default_value = 1.0; b.inputs["Coat Roughness"].default_value = 0.03; n["coat"] += 1
            elif metal < 0.5 and 0.1 < rough < 0.6: b.inputs["Coat Weight"].default_value = 0.45; b.inputs["Coat Roughness"].default_value = 0.12; n["coat"] += 1
        if "detail" in steps and not eye and not b.inputs["Roughness"].is_linked:      # nothing real is equally shiny everywhere
            nt = m.node_tree; tc = nt.nodes.new("ShaderNodeTexCoord"); nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 7.0; nz.inputs["Detail"].default_value = 6.0
            mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = 0.35; mr.inputs["From Max"].default_value = 0.65
            mr.inputs["To Min"].default_value = max(0.03, rough * 0.75); mr.inputs["To Max"].default_value = min(1.0, rough * 1.35)
            nt.links.new(tc.outputs["Object"], nz.inputs["Vector"]); nt.links.new(nz.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs[0], b.inputs["Roughness"]); n["detail"] += 1
    if "bevel" in steps:
        for o in s.objects:
            if o.type != "MESH" or len(o.data.polygons) < 5 or any(x.type == "BEVEL" for x in o.modifiers): continue
            d = [x for x in o.dimensions if x > 1e-4]
            if not d or max(o.dimensions) > 8: continue
            x = o.modifiers.new("edge", "BEVEL"); x.width = min(d) * 0.10; x.segments = 2; x.limit_method = "ANGLE"; x.angle_limit = math.radians(40); x.harden_normals = False; n["bevel"] += 1
    if "rim" in steps:                                                                    # a long bright strip on each side: it draws the outline on shiny things
        for o in list(s.objects):
            if o.type == "LIGHT" and o.data.type == "AREA" and o.data.energy == 75:       # the key lamp of every set
                o.data.size = 1.1; o.data.energy = 120; x0 = o.location.x + 1.7
                for sx, col in ((-1, (0.55, 0.75, 1.0)), (1, (1.0, 0.70, 0.45))):
                    ld = bpy.data.lights.new("strip", "AREA"); ld.shape = "RECTANGLE"; ld.size = 0.35; ld.size_y = 3.2; ld.energy = 70; ld.color = col
                    q = bpy.data.objects.new("strip", ld); s.collection.objects.link(q); q.location = (x0 + sx * 2.1, 1.1, 1.3); q.rotation_euler = (math.radians(90), 0, math.radians(180 - sx * 62)); n["rim"] += 1
    if log: print("BETTER LOOK", n, flush=True)
    return n
