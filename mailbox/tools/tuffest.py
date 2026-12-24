#!/usr/bin/env python3
"""Rebuilds "I Became Minecraft's Tuffest Player" from the owner's raw recording. Windows and Linux.
  python tuffest.py setup  <folder "mailbox" of the repo> <folder with the unpacked Port zips> <raw recording .mp4> <target folder>
  python tuffest.py render <target folder> [workers]     whole film, 1920x1080, 60 fps -> tuffest_master.mp4
  python tuffest.py part   <target folder> 0 15          only seconds 0 to 15 -> part.mp4 (with the right sound)
  python tuffest.py stills <target folder> 0.8 3 6.5     pictures at these seconds -> stills.jpg
Needs ffmpeg in the PATH and: pip install numpy opencv-python pillow scipy soundfile
The edit itself is his original code (05_tuffest_edit/v6), unchanged. l.txt with p1, s0 and px was only how the last fix was glued. Not needed."""
import json, os, pathlib, shutil, subprocess, sys, urllib.request
def die(t): sys.exit("STOP: " + t)
def run(a, **k): r = subprocess.run(a, **k); r.returncode and die("failed: " + " ".join(map(str, a))[:200])
def setup(mail, port, raw, target):
    M, P, T = (pathlib.Path(x).resolve() for x in (mail, port, target)); E = M / "myth/05_tuffest_edit"; W = T / "v6"; W.mkdir(parents=True, exist_ok=True); have = {}
    for f in P.rglob("*"):
        if f.is_file(): have.setdefault("/".join(f.parts[-3:]), f); have.setdefault(f.name, f)
    def need(name, dst):
        q = have.get(name)
        if not q: miss.append(name); return
        dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(q, dst)
    miss = []
    for f in (E / "v6").glob("*"):
        if f.is_file(): shutil.copy2(f, W / f.name)
    shutil.copy2(E / "pts.txt", W / "pts.txt"); shutil.copytree(E / "fonts", W / "fonts", dirs_exist_ok=True)
    s = (W / "audio3.py").read_text(encoding="utf-8")
    import re
    sfx = [d for d in P.rglob("sfx") if d.is_dir() and d.parent.name == "05_tuffest_edit"]; sfx and shutil.copytree(sfx[0], W / "sfx", dirs_exist_ok=True); sfx or miss.append("05_tuffest_edit/sfx (Port 07)")
    for n in sorted({x[1] + "." + (x[3] or "wav") for x in re.finditer(r"MK\('?([\w-]+)'?(,'(\w+)')?\)", s)}): need("mk_" + n, T / "v3/dl" / ("mk_" + n))
    need("elevator.mp3", T / "v3/dl/elevator.mp3")
    for d in (M / "myth/04_my_voice/me/k/final", *[d for d in P.rglob("final") if d.parts[-3:] == ("me", "k", "final")]):
        if d.is_dir(): shutil.copytree(d, T / "me/k/final", dirs_exist_ok=True)
    (T / "me/k/final/h1.wav").is_file() or miss.append("04_my_voice/me/k/final")
    need("a45ebb94-image.jpg", W / "scare.jpg"); q = W / "scare.py"; t = q.read_text(encoding="utf-8").replace("/mnt/user-data/uploads/a45ebb94-image.jpg", "scare.jpg"); q.write_text(t, encoding="utf-8")
    e = W / "fonts/NotoColorEmoji.ttf"; sysf = pathlib.Path("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf")
    if not e.is_file():
        if sysf.is_file(): shutil.copy2(sysf, e)
        else: e.write_bytes(urllib.request.urlopen("https://raw.githubusercontent.com/googlefonts/noto-emoji/main/fonts/NotoColorEmoji.ttf", timeout=120).read())
    r = W / "render.py"; r.write_text(r.read_text(encoding="utf-8").replace("/usr/share/fonts/truetype/noto/NotoColorEmoji.ttf", "fonts/NotoColorEmoji.ttf"), encoding="utf-8")
    import zipfile
    v = json.loads(urllib.request.urlopen("https://piston-meta.mojang.com/mc/game/version_manifest_v2.json", timeout=60).read()); u = next(x["url"] for x in v["versions"] if x["id"] == "1.21.11"); u = json.loads(urllib.request.urlopen(u, timeout=60).read())["downloads"]["client"]["url"]; j = T / "client.jar"
    if not j.is_file(): b = urllib.request.urlopen(u, timeout=300).read(); j.write_bytes(b)
    z = zipfile.ZipFile(j); [z.extract(n, W / "mc") for n in z.namelist() if n == "assets/minecraft/textures/font/ascii.png" or n.startswith("assets/minecraft/textures/item/") and n.endswith(".png")]
    if miss: die("not found in the Port folder: " + ", ".join(miss))
    rawp = W / "raw.mp4"
    if not rawp.is_file(): shutil.copy2(raw, rawp)
    (W / "fr").mkdir(exist_ok=True); n = len((W / "pts.txt").read_text().split())
    if len(list((W / "fr").glob("*.jpg"))) != n: [x.unlink() for x in (W / "fr").glob("*.jpg")]; run(["ffmpeg", "-v", "error", "-y", "-i", "raw.mp4", "-fps_mode", "passthrough", "-q:v", "2", "fr/%05d.jpg"], cwd=W)
    g = len(list((W / "fr").glob("*.jpg"))); g == n or die(f"{g} pictures, must be {n}. Wrong recording?")
    run([sys.executable, "scare.py"], cwd=W); print("SETUP DONE:", T, g, "pictures")
def total(W): return int(float(subprocess.run([sys.executable, "-c", "from edl import T;print(T)"], cwd=W, capture_output=True, text=True).stdout.split()[-1]) * 60)
def sound(W):
    if not (W / "final3.wav").is_file(): run([sys.executable, "audio3.py"], cwd=W, stdout=open(W / "audio.log", "w"))
def frames(W, a, b, k):
    c = [a + (b - a) * i // k for i in range(k + 1)]; ps = [subprocess.Popen([sys.executable, "render.py", f"w{i}.mp4", str(c[i]), str(c[i + 1])], cwd=W) for i in range(k)]
    any([p.wait() for p in ps]) and die("a render worker failed"); (W / "parts.txt").write_text("".join(f"file 'w{i}.mp4'\n" for i in range(k)))
def join(W, out, a, d): run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-i", "parts.txt", "-ss", str(a), "-t", str(d), "-i", "final3.wav", "-map", "0:v", "-map", "1:a", "-c:v", "libx264", "-preset", "medium", "-crf", "17", "-maxrate", "24M", "-bufsize", "48M", "-pix_fmt", "yuv420p", "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709", "-c:a", "aac", "-b:a", "320k", "-shortest", "-movflags", "+faststart", out], cwd=W); print("FINISHED", W / out)
if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 5 and a[0] == "setup": setup(*a[1:])
    elif len(a) >= 2 and a[0] == "render": W = pathlib.Path(a[1]).resolve() / "v6"; n = total(W); sound(W); frames(W, 0, n, int(a[2]) if len(a) > 2 else max(1, (os.cpu_count() or 2) - 1)); join(W, "tuffest_master.mp4", 0, n / 60)
    elif len(a) == 4 and a[0] == "part": W = pathlib.Path(a[1]).resolve() / "v6"; x, y = float(a[2]), float(a[3]); sound(W); frames(W, int(x * 60), int(y * 60), min(4, max(1, (os.cpu_count() or 2) - 1))); join(W, "part.mp4", x, y - x)
    elif len(a) >= 3 and a[0] == "stills": W = pathlib.Path(a[1]).resolve() / "v6"; run([sys.executable, "render.py", "still", "stills.jpg", *a[2:]], cwd=W); print(W / "stills.jpg")
    else: print(__doc__)
