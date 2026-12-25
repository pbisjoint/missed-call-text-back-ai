"""Pick the fewest Cycles samples for ONE shot. Call after the shot is built:
   from pick_samples import pick; pick(bpy.context.scene, middle_frame)
Renders the frame at today's 12 samples, then at 4, 6, 8, and keeps the first that looks the same
(SSIM >= limit against the 12-sample picture). Sets scene.cycles.samples and returns it.
Leaves denoiser, bounces and light tree as they are (light tree off ruined grass in a test)."""
import bpy, os, tempfile, time, cv2
from skimage.metrics import structural_similarity as ssim
def pick(s, frame, limit=0.955, today=12, ladder=(4, 6, 8)):
    keep=(s.render.filepath, s.render.image_settings.file_format); d=tempfile.mkdtemp(); s.render.image_settings.file_format="PNG"; s.frame_set(frame)
    def shot(n):
        s.cycles.samples=n; s.render.filepath=os.path.join(d,f"{n}.png"); t=time.time(); bpy.ops.render.render(write_still=True); return cv2.imread(s.render.filepath), time.time()-t
    ref,tr=shot(today); chosen=today
    for n in ladder:
        a,t=shot(n); q=ssim(ref,a,channel_axis=2); print("PICK",n,"samples",round(t,1),"s, today",round(tr,1),"s, same",round(q,4),flush=True)
        if q>=limit: chosen=n; break
    s.cycles.samples=chosen; s.render.filepath,s.render.image_settings.file_format=keep; print("PICK chosen",chosen,flush=True); return chosen
