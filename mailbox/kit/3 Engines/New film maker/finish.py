"""finish.py <frames folder> <voice folder> <mix.wav> <cuts, seconds with commas> <seconds> <out.mp4>
30 pictures a second -> 1080x1920, 60 a second, captions, soft light around bright things, sound. Put faces.json (from "<film>.py faces <frames folder> 270 480 1") next to the frames: then words over a face stop it. Every shot is smoothed alone, so nothing melts across a cut.
HALF=<folder>: really rendered in-between pictures (h_0007.png lies between f_0007 and f_0008), better than smoothed ones wherever something is fast. finish60.py sets it.
  python finish.py frames vo mix.wav 0,1.66,4.2,6.42,7.46,9.52,12.02,13.88,15.86 17.5 final.mp4
Then: judge.py final.mp4 (numbers), frame_check.py final.mp4 --at 0,1,2 (pictures), and your own eyes at half speed."""
import sys, os, subprocess, tempfile, shutil, math
if len(sys.argv) < 7: sys.exit(__doc__)
HERE = os.path.dirname(os.path.abspath(__file__)); src, vo, mix, cuts, END, out = sys.argv[1:7]; END = float(END); C = [float(x) for x in cuts.split(",")]; N = round(END * 30); tmp = tempfile.mkdtemp(prefix="fin_")
run = lambda *a, **k: subprocess.run(list(map(str, a)), check=True, **k)
first = [math.ceil(c * 30 - 1e-6) for c in C] + [N]; L = []; miss = [i + 1 for i in range(N) if not os.path.exists(f"{src}/f_{i + 1:04d}.png")]
if miss: sys.exit(f"{len(miss)} pictures are missing, the first is f_{miss[0]:04d}.png. Run the render again, it goes on where it stopped.")
def real(c, a, n):
    """the pictures that exist go in untouched, only the missing in-betweens stay smoothed"""
    from PIL import Image
    pic = lambda p: Image.open(p).convert("RGB"); w, h = pic(f"{src}/f_{a + 1:04d}.png").size; z = w * h * 3; o = c + ".tmp.mkv"; used = 0
    d = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", c, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    e = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", "60", "-i", "-", "-c:v", "libx264", "-crf", "6", "-preset", "ultrafast", "-pix_fmt", "yuv444p", o], stdin=subprocess.PIPE)
    for j in range(2 * n):
        b = d.stdout.read(z); i = a + j // 2 + 1; q = f"{os.environ['HALF']}/h_{i:04d}.png"
        if j % 2 == 0: b = pic(f"{src}/f_{i:04d}.png").tobytes()
        elif j < 2 * n - 1 and os.path.exists(q): b = pic(q).tobytes(); used += 1      # never across a cut
        if len(b) != z: sys.exit(f"STOP: picture {i} has another size or is missing")
        e.stdin.write(b)
    e.stdin.close(); d.kill(); d.wait()
    if e.wait(): sys.exit("STOP: ffmpeg failed while the real in-between pictures went in")
    os.replace(o, c); print("shot from picture", a + 1, ":", used, "real in-between pictures of", n - 1)
for k in range(len(C)):
    n = first[k + 1] - first[k]; c = os.path.join(tmp, f"c{k}.mkv")
    run("ffmpeg", "-y", "-loglevel", "error", "-framerate", 30, "-start_number", first[k] + 1, "-i", os.path.join(src, "f_%04d.png"), "-frames:v", 2 * n, "-vf", f"trim=end_frame={n},minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tpad=stop_mode=clone:stop=8", "-c:v", "libx264", "-crf", 6, "-preset", "ultrafast", "-pix_fmt", "yuv444p", c)
    if os.environ.get("HALF"): real(c, first[k], n)
    L.append("file '" + c.replace(os.sep, "/") + "'\n")
open(os.path.join(tmp, "l.txt"), "w").writelines(L); caps = os.path.join(tmp, "caps"); run(sys.executable, os.path.join(HERE, "captions.py"), vo, caps, 1080, 1920, END, env=dict(os.environ, CAPFPS="60", **({"CAP_FACES": os.path.join(src, "faces.json")} if os.path.exists(os.path.join(src, "faces.json")) else {})))
g = os.environ.get("GRADE", "eq=contrast=1.05:saturation=1.10")
run("ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", 0, "-i", os.path.join(tmp, "l.txt"), "-framerate", 60, "-i", os.path.join(caps, "cap_%04d.png"), "-i", mix, "-filter_complex",
    f"[0:v]scale=1080:1920:flags=lanczos,{g},unsharp=5:5:0.45:5:5:0,split[a][b];[b]curves=all='0/0 0.78/0 1/1',scale=270:480,gblur=sigma=9,scale=1080:1920[h];[a]format=gbrp[a1];[h]format=gbrp[h1];[a1][h1]blend=all_mode=screen:all_opacity=0.35,format=yuv420p[v];[v][1:v]overlay=0:0:format=auto,format=yuv420p[o]",
    "-map", "[o]", "-map", "2:a", "-t", END, "-r", 60, "-c:v", "libx264", "-crf", 17, "-preset", "medium", "-c:a", "aac", "-b:a", "256k", "-movflags", "+faststart", out)
shutil.rmtree(tmp); print("WROTE", out)
