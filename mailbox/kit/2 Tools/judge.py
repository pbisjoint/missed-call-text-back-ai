#!/usr/bin/env python3
"""Measure a Short the same way every time.  usage: python judge.py video.mp4 [more.mp4 ...] [--json out.json]
Needs: ffmpeg + ffprobe on PATH, numpy, opencv-python. The limits are in "1 Rules/00 Rules for every video.md".
This is a MACHINE check of part of the gates. All PASS does not mean a video is ready: G5 to G8 and G11 to G14 need eyes."""
import hashlib, json, re, subprocess, sys
import numpy as np, cv2

def sh(c): return subprocess.run(c, capture_output=True, text=True, encoding="utf-8", errors="replace")

def frames(path, fps=10, w=180, h=320):
    p = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", f"fps={fps},scale={w}:{h}", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True)
    return np.frombuffer(p.stdout, np.uint8).reshape(-1, h, w, 3)

def measure(path):
    info = json.loads(sh(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=width,height,r_frame_rate,codec_type", "-of", "json", path]).stdout)
    v = next(s for s in info["streams"] if s["codec_type"] == "video"); dur = float(info["format"]["duration"])
    num, den = v["r_frame_rate"].split("/")
    m = {"video_sha256": hashlib.sha256(open(path, "rb").read()).hexdigest(), "file": path.replace("\\", "/").split("/")[-1], "seconds": round(dur, 2), "width": v["width"], "height": v["height"], "fps": round(int(num) / int(den), 2)}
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
    m["black_share"] = round(float((G.mean(axis=(1, 2)) < 12).mean()), 3)
    m["loop_diff"] = round(float(np.abs(G[0] - G[-1]).mean()), 1)
    m.update(speech(path)); m["tail_s"] = None if m.get("last_word_s") is None else round(dur - m["last_word_s"], 2); m["gates"] = gates(m)
    return m

def speech(path):
    """Words per second, spoken hook and longest pause. Skipped (None) without faster-whisper. Audio goes in as numbers, so PyAV is not involved."""
    try:
        from faster_whisper import WhisperModel
    except ImportError:
        return {"words": None, "words_per_s": None, "hook_words": None, "hook_end_s": None, "max_pause_s": None, "last_word_s": None, "transcript": None}
    a = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", "16000", "-f", "f32le", "-"], capture_output=True).stdout, np.float32).copy()
    global _WM
    _WM = globals().get("_WM") or WhisperModel("base.en", device="cpu", compute_type="int8")
    seg, _ = _WM.transcribe(a, word_timestamps=True, beam_size=3, language="en")
    w = [(x.word.strip(), x.start, x.end) for s in seg for x in s.words]
    if not w: return {"words": 0, "words_per_s": 0, "hook_words": 0, "hook_end_s": None, "max_pause_s": None, "last_word_s": None, "transcript": ""}
    text = " ".join(x[0] for x in w)
    n = next((i + 1 for i, x in enumerate(w) if x[0][-1:] in ".?!"), len(w))
    return {"words": len(w), "words_per_s": round(len(w) / max(w[-1][2] - w[0][1], 0.1), 2), "hook_words": n, "hook_end_s": round(float(w[n - 1][2]), 2),
            "max_pause_s": round(float(max([b[1] - x[2] for x, b in zip(w, w[1:])] or [0])), 2), "last_word_s": round(float(w[-1][2]), 2), "transcript": text}

def gates(m):
    """NA = could not measure, which is not a pass. LOOK = only eyes can decide."""
    def g(v, ok): return "NA" if v is None else ("PASS" if ok(v) else "FAIL")
    return {"G0 format 9:16, 540x960+, 60 fps": "PASS" if m["width"] >= 540 and abs(m["height"] / m["width"] - 16 / 9) < 0.02 and 59 <= m["fps"] <= 61 else "FAIL", "G1 length<=25s": g(m["seconds"], lambda v: v <= 25), "G2 first change<=2.0s": g(m["first_change_s"], lambda v: v <= 2.0),
            "G3 hook<=8 words and <=2.0s": "NA" if m.get("hook_end_s") is None else ("PASS" if m["hook_words"] <= 8 and m["hook_end_s"] <= 2.0 else "FAIL"),
            "G4a speech>=2.9 w/s": g(m.get("words_per_s"), lambda v: v >= 2.9), "G4b pause<=1.0s": g(m.get("max_pause_s"), lambda v: v <= 1.0),
            "G9a frozen<=0.6s": g(m["longest_still_s"], lambda v: v <= 0.6), "G9b no black picture": g(m["black_share"], lambda v: v <= 0.01), "G10 loudness": g(m["lufs"], lambda v: -17 <= v <= -15), "G10 peak": g(m["true_peak_db"], lambda v: v <= -1.0),
            "G15 tail<=0.4s": "NA" if m.get("tail_s") is None else ("PASS" if m["tail_s"] <= 0.4 else "LOOK")}

if __name__ == "__main__":
    a = sys.argv[1:]; out = None
    if "--json" in a:
        i = a.index("--json"); out = a[i + 1]; a = a[:i] + a[i + 2:]
    if not a: sys.exit(__doc__)
    R = [measure(p) for p in a]
    for r in R: print(json.dumps(r))
    print("MACHINE PART ONLY. Still to judge by eye: G5 promise paid, G6 said = seen, G7 continuity, G8 subject is king, G11 phone, G12 facts, G13 second 3 to 7, G14 first frame.", file=sys.stderr)
    if out: json.dump(R, open(out, "w"), indent=1)
