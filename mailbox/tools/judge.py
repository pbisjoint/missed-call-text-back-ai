#!/usr/bin/env python3
"""Measure a Short the same way every time.  usage: python judge.py video.mp4 [more.mp4 ...] [--json out.json]
Needs: ffmpeg + ffprobe on PATH, numpy, opencv-python. Prints numbers only; the limits are in loop/claude/BAR.md."""
import json, re, subprocess, sys
import numpy as np, cv2

def sh(c): return subprocess.run(c, capture_output=True, text=True, encoding="utf-8", errors="replace")

def frames(path, fps=10, w=180, h=320):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={fps},scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(-1, h, w, 3)

def measure(path):
    info = json.loads(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=width,height,r_frame_rate,codec_type", "-of", "json", path]).stdout)
    v = next(s for s in info["streams"] if s["codec_type"] == "video"); dur = float(info["format"]["duration"])
    num, den = v["r_frame_rate"].split("/")
    m = {"file": path.replace("\\", "/").split("/")[-1], "seconds": round(dur, 2), "width": v["width"], "height": v["height"], "fps": round(int(num) / int(den), 2)}
    a = sh(["ffmpeg", "-nostats", "-i", path, "-af", "ebur128=peak=true", "-f", "null", "-"]).stderr
    tail = a[a.rfind("Summary:"):]
    g = lambda pat: (float(re.search(pat, tail).group(1)) if re.search(pat, tail) else None)
    m["lufs"] = g(r"I:\s+(-?[\d.]+) LUFS"); m["true_peak_db"] = g(r"Peak:\s+(-?[\d.]+) dBFS")
    s = sh(["ffmpeg", "-nostats", "-i", path, "-af", "silencedetect=noise=-30dB:d=0.12", "-f", "null", "-"]).stderr
    gaps = [float(x) for x in re.findall(r"silence_duration: ([\d.]+)", s)]
    starts = [float(x) for x in re.findall(r"silence_start: (-?[\d.]+)", s)]
    m["quiet_gaps"] = len(gaps); m["longest_quiet_s"] = round(max(gaps, default=0), 2); m["quiet_share"] = round(sum(gaps) / dur, 3)
    m["lead_quiet_s"] = round(gaps[0], 2) if gaps and starts and starts[0] <= 0.05 else 0.0
    F = frames(path)                                          # 10 pictures a second
    G = np.stack([cv2.cvtColor(f, cv2.COLOR_BGR2GRAY) for f in F]).astype(np.int16)
    d = np.abs(np.diff(G, axis=0)).mean(axis=(1, 2))          # change between neighbours
    def mot(a_, b_):
        x = d[int(a_ * 10):max(int(a_ * 10) + 1, int(b_ * 10))]; return round(float(np.median(x)) if len(x) else 0.0, 2)
    m["motion_0_1s"] = mot(0, 1); m["motion_3_7s"] = mot(3, 7); m["motion_all"] = mot(0, dur)
    still, run = 0, 0
    for x in d:
        run = run + 1 if x < 1.5 else 0; still = max(still, run)
    m["longest_still_s"] = round(still / 10, 1); m["still_share"] = round(float((d < 1.5).mean()), 3)
    H = [cv2.calcHist([cv2.cvtColor(f, cv2.COLOR_BGR2HSV)], [0, 1], None, [18, 8], [0, 180, 0, 256]) for f in F]
    H = [h / h.sum() for h in H]
    jump = np.array([cv2.compareHist(H[i], H[i + 1], cv2.HISTCMP_BHATTACHARYYA) for i in range(len(H) - 1)])
    cuts = [i for i in range(len(jump)) if (jump[i] > 0.30 and d[i] > 12) or d[i] > 40]
    cuts = [c for j, c in enumerate(cuts) if j == 0 or c - cuts[j - 1] > 2]
    m["scene_changes"] = len(cuts); m["changes_per_10s"] = round(len(cuts) / dur * 10, 1)
    m["first_change_s"] = round((cuts[0] + 1) / 10, 1) if cuts else dur
    edges = [0.0] + [(c + 1) / 10 for c in cuts] + [dur]
    m["longest_scene_s"] = round(max(b - a_ for a_, b in zip(edges, edges[1:])), 1)
    hsv = np.stack([cv2.cvtColor(f, cv2.COLOR_BGR2HSV) for f in F])
    m["saturation"] = round(float(hsv[..., 1].mean()) / 255, 3); m["brightness"] = round(float(hsv[..., 2].mean()) / 255, 3)
    g0 = G[0].astype(np.uint8)
    m["frame0_contrast"] = round(float(g0.std()), 1); m["frame0_detail"] = round(float((cv2.Canny(g0, 60, 150) > 0).mean()), 3)
    m["loop_diff"] = round(float(np.abs(G[0] - G[-1]).mean()), 1)
    return m

if __name__ == "__main__":
    a = sys.argv[1:]; out = None
    if "--json" in a:
        i = a.index("--json"); out = a[i + 1]; a = a[:i] + a[i + 2:]
    if not a: sys.exit(__doc__)
    R = [measure(p) for p in a]
    for r in R: print(json.dumps(r))
    if out: json.dump(R, open(out, "w"), indent=1)
