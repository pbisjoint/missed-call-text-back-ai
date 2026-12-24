import sys; sys.path.insert(0, "/home/claude/fox_kit")
from world import *
from ready import Prop
s = setup(400, 400, 24, exposure=.35); sky_ = night_world(top=(.8,.8,.85), mid=(.8,.8,.85), low=(.6,.6,.65), stars=False); s.render.film_transparent = True; s.render.image_settings.file_format = "PNG"; s.render.image_settings.color_mode = "RGBA"
P = Prop("cute-kitten", 1.0); P.add((0, 0, 0), (0, 0, D2R(-6))); light("AREA", (-1.5, -3, 2.5), 110, (1., .92, .8), 1.5, (0, 0, .6))
cam = camera((0, -5, .70), (0, 0, .70), 85); cam.data.type = "ORTHO"; cam.data.ortho_scale = .80; s.camera = cam; s.render.filepath = "/home/claude/fox_kit/caticon.png"; bpy.ops.render.render(write_still=True)
