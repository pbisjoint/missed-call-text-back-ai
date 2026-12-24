"""assemble: frames (540x960; f_ = 30 fps, h_ = real half frames) -> 1080x1920 60 fps with captions, HUD, sfx"""
import sys, os, json, subprocess, math, random, re, glob, numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0, "/home/claude/export_v2/shorts_export/scripts"); import captions60 as C
FR, OUT = sys.argv[1], sys.argv[2]; PREV = len(sys.argv) > 3; W, H = 1080, 1920; VO = "/home/claude/export_v2/shorts_export/catdrop_vo"; P = json.load(open("/home/claude/fox_kit/plan_cat.json")); ORD, SH, N = P["order"], P["shots"], P["N"]; D = N / 30; n60 = 2 * N; tmp = "/home/claude/fox_kit/tmp60c"; os.makedirs(tmp, exist_ok=True)
run = lambda *a: subprocess.run([str(x) for x in a], check=True); WD = json.load(open(VO + "/words.json")); cv2.setNumThreads(2)
start = {n: (SH[n][0] - 1) * 2 for n in ORD}; t_of = {n: start[n] / 60 for n in ORD}
# ---- 1) 60 fps source: real half frames where rendered, motion interpolation elsewhere
if not PREV:
    for n in ORD:
        a, b = SH[n]; cnt = b - a + 1; clip = f"{tmp}/{n}.mkv"
        if os.path.exists(f"{FR}/h_{a:04d}.jpg"):
            L = f"{tmp}/{n}.txt"; open(L, "w").write("".join(f"file '{FR}/{k}_{f:04d}.jpg'\nduration 0.0166667\n" for f in range(a, b + 1) for k in "fh")); run("ffmpeg", "-y", "-loglevel", "error", "-r", 60, "-f", "concat", "-safe", 0, "-i", L, "-frames:v", 2 * cnt, "-r", 60, "-c:v", "libx264", "-crf", 6, "-preset", "ultrafast", "-pix_fmt", "yuv444p", clip)
        else: run("ffmpeg", "-y", "-loglevel", "error", "-framerate", 30, "-start_number", a, "-i", f"{FR}/f_%04d.jpg", "-frames:v", cnt, "-vf", "minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tpad=stop_mode=clone:stop=4", "-frames:v", 2 * cnt, "-c:v", "libx264", "-crf", 6, "-preset", "ultrafast", "-pix_fmt", "yuv444p", clip)
def reader():
    if PREV:
        fs = sorted(int(os.path.basename(x)[2:6]) for x in glob.glob(FR + "/f_*.jpg"))
        for i in range(n60):
            f = i // 2 + 1; g = max([q for q in fs if q <= f] or [fs[0]]); yield cv2.imread(f"{FR}/f_{g:04d}.jpg")
        return
    for n in ORD:
        c = cv2.VideoCapture(f"{tmp}/{n}.mkv"); last = None; want = 2 * (SH[n][1] - SH[n][0] + 1)
        for _ in range(want):
            ok, im = c.read(); last = im if ok else last; yield last
# ---- 2) text
FT = C.FONTS[0]
def font(sz): f = ImageFont.truetype(FT, sz); f.set_variation_by_name("ExtraBold"); return f
def sticker(txt, sz, fill, rot=0):
    f = font(sz); sw = int(sz * .14); w = int(f.getlength(txt)) + 2 * sw + 30; h = int(sz * 1.35) + 2 * sw; im = Image.new("RGBA", (w, h), (0,) * 4); d = ImageDraw.Draw(im); d.text((w / 2 + 3, h / 2 + sz * .06), txt, font=f, anchor="mm", fill=(0, 0, 0, 170), stroke_width=sw, stroke_fill=(0, 0, 0, 170)); d.text((w / 2, h / 2), txt, font=f, anchor="mm", fill=fill, stroke_width=sw, stroke_fill=(12, 10, 20, 255)); return im.rotate(rot, expand=True, resample=Image.BICUBIC) if rot else im
spr = Image.open("/home/claude/fox_kit/caticon.png").convert("RGBA"); spr = spr.crop(spr.getbbox())
ICON = spr.resize((int(spr.width * 150 / spr.height), 150), Image.LANCZOS)
cache = {}
def chip(txt, col=(255, 255, 255, 255)):
    if (txt, col) not in cache:
        t = sticker(txt, 128, col); s = ICON; w = t.width + s.width + 16; im = Image.new("RGBA", (w, max(t.height, s.height + 20)), (0,) * 4); g = Image.new("RGBA", s.size, (12, 10, 20, 255)); g.putalpha(s.getchannel("A")); y = (im.height - s.height) // 2
        for dx, dy in ((-7, 0), (7, 0), (0, -7), (0, 7), (5, 5), (-5, -5), (5, -5), (-5, 5)): im.alpha_composite(g, (8 + dx, y + dy))
        im.alpha_composite(s, (8, y)); im.alpha_composite(t, (s.width + 16, (im.height - t.height) // 2)); cache[(txt, col)] = im
    return cache[(txt, col)]
YEL = (255, 226, 40, 255)
HOOK = sticker("23 FLYING CATS?!", 88, YEL, rot=2); PLUS = sticker("+1?", 130, YEL, rot=8)
def pop(q, d=.16): return 0 if q < 0 else (1.0 if q > d * 1.7 else 1 + .28 * math.sin(min(1, q / d) * math.pi) - (1 - min(1, q / (d * .5))) * 1.0)
def paste(im, st, cx, cy, sc=1., rot=0):
    if sc <= .02: return
    s = st if abs(sc - 1) < .004 else st.resize((max(1, int(st.width * sc)), max(1, int(st.height * sc))), Image.BILINEAR); s = s.rotate(rot, resample=Image.BICUBIC, expand=True) if rot else s; im.alpha_composite(s, (max(0, int(cx - s.width / 2)), max(0, int(cy - s.height / 2))))
T2, T5, T6, T7, T9 = t_of["S2"], t_of["S5"], t_of["S6"], t_of["S7"], t_of["S9"]
DROP = [T2 + .14 + 1.95 * (n / 22.) ** .85 for n in range(23)]                 # matches the release times in catfilm.S2
LAND6 = [T6 + .04 + .029 * n + .16 for n in range(23)]
def released(t): return sum(1 for x in DROP if x <= t)
def hud(im, t):
    loop = t >= D - .80
    if t < T2 or loop:
        sc = 1.0 if not loop else pop(t - (D - .80), .16); paste(im, HOOK, 515, 250 + 6 * math.sin((t if not loop else t - D) * 9), sc); paste(im, chip("2"), 540, 425, sc)
    elif t < t_of["S3"]:
        n = max(2, released(t)); last = max([x for x in DROP if x <= t] or [T2]); paste(im, chip(str(n), YEL if n == 23 else (255, 255, 255, 255)), 540, 300, (1.55 if n == 23 else 1.2) * (1 + (.30 if n == 23 else .10) * math.exp(-(t - last) / .07)))
    if T5 <= t < T7:
        n = sum(1 for x in LAND6 if x <= t); last = max([x for x in LAND6 if x <= t] or [T5]); paste(im, chip(f"{n}/30", YEL if n == 23 else (255, 255, 255, 255)), 540, 280, 1.15 * pop(t - T5) * (1 + (.18 if n else 0) * math.exp(-(t - last) / .06)))
    if T6 + 1.08 <= t < T7: paste(im, PLUS, 800, 500, pop(t - T6 - 1.08, .10))
sw, _ = C.word_times(VO); CH = C.chunks(sw, 360); C.YELLOW = (255, 222, 30, 255); cc = {}
def caption(im, t):
    for k, ch in enumerate(CH):
        s, e = ch[0]["s"] - .03, min(ch[-1]["e"] + .30, CH[k + 1][0]["s"] - .03 if k + 1 < len(CH) else 99)
        if k == 0: s = 0.
        if s <= t < e:
            act = max([i for i, x in enumerate(ch) if x["s"] - .02 <= t] or [0])
            if (k, act) not in cc:
                a = C.draw_chunk(W, H, ch, act, .85); cc[(k, act)] = a.crop(a.getbbox())
            paste(im, cc[(k, act)], 540, 1380, 1 + .16 * math.exp(-max(0, t - s) / .035) * (k > 0)); return
# ---- 3) sound (all synthesised here; no music)
SR = 48000; A = np.zeros(int((D + .5) * SR)); rnd = np.random.default_rng(3)
def add(x, t, g): i = max(0, int(t * SR)); m = min(len(x), len(A) - i); A[i:i + m] += x[:m] * g
def env(n, a, d): t = np.arange(n) / SR; return np.minimum(1, t / max(a, 1e-4)) * np.exp(-np.maximum(0, t - a) / d)
def bp(x, lo, hi): F = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); F *= 1 / (1 + (lo / np.maximum(f, 1)) ** 4) / (1 + (f / hi) ** 4); return np.fft.irfft(F, len(x))
def noise(d): return rnd.normal(size=int(d * SR))
def nz(x): return x / np.abs(x).max()
def whoosh(d=.32, lo=500, hi=5200): n = int(d * SR); x = bp(noise(d), lo, hi); return nz(x * np.sin(np.linspace(0, np.pi, n)) ** 2)
def thud(f=95, d=.16): n = int(d * 3 * SR); t = np.arange(n) / SR; return nz(np.sin(2 * np.pi * (f * t + f * .5 * .03 * (1 - np.exp(-t / .03)))) * env(n, .002, d / 3) + .25 * bp(noise(d * 3), 300, 2600) * env(n, .001, .018))
def popf(f=520, d=.09): n = int(d * 3 * SR); t = np.arange(n) / SR; return nz(np.sin(2 * np.pi * np.cumsum(f * (1 + .9 * np.exp(-t / .02))) / SR) * env(n, .002, d / 3))
def meow(f=620, d=.34):
    n = int(d * SR); t = np.arange(n) / SR; u = t / d; fr = f * (1 + .45 * np.sin(np.pi * np.minimum(1, u * 1.25)) - .18 * u); ph = 2 * np.pi * np.cumsum(fr) / SR
    x = sum(np.sin(k * ph) * np.exp(-((k * fr - (900 + 1500 * np.sin(np.pi * u))) / 900) ** 2) for k in range(1, 8)); return nz(x * np.sin(np.pi * u) ** .7)
def squeak(f=2600, d=.09): n = int(d * SR); t = np.arange(n) / SR; return nz(np.sin(2 * np.pi * np.cumsum(f * (1 + .25 * np.sin(np.pi * t / d))) / SR) * np.sin(np.pi * t / d) ** .6)
def click(): x = bp(noise(.05), 1500, 9000) * env(int(.05 * SR), .0005, .004); return nz(x)
def drone(d):
    n = int(d * SR); t = np.arange(n) / SR; x = np.sign(np.sin(2 * np.pi * 86 * t)) + np.sign(np.sin(2 * np.pi * 89 * t)); x = bp(x + .6 * noise(d)[:n], 60, 700); return nz(x) * np.minimum(1, t / .3) * np.minimum(1, (d - t) / .4)
def boing(d=.35): n = int(d * SR); t = np.arange(n) / SR; return nz(np.sin(2 * np.pi * np.cumsum(180 + 420 * (t / d) + 30 * np.sin(2 * np.pi * 18 * t)) / SR) * np.sin(np.pi * t / d) ** .4)
A += bp(noise(D + .5)[:len(A)], 200, 1100) * .012 * (1 + .5 * np.sin(2 * np.pi * .3 * np.arange(len(A)) / SR))          # high-altitude wind
G = .16
for n in ORD[1:]: add(whoosh(), t_of[n] - .14, G * .7)
add(whoosh(.9, 300, 3000), 0.0, G * .9); add(meow(700, .30), .55, G * .55)
add(drone(t_of["S3"] - T2), T2, G * .55)
for k, x in enumerate(DROP): add(popf(340 + 24 * k, .045), x, G * (.55 if k < 22 else 1.5))
for x, f in ((T2 + .5, 640), (T2 + 1.15, 760), (T2 + 1.7, 690), (t_of["S3"] + .5, 600), (t_of["S3"] + 1.3, 720)): add(meow(f, .26), x, G * .42)
TH = t_of["S4"] - .62; add(thud(120, .12), TH, G * 2.0); add(meow(520, .42), TH + .22, G * .9)
for k in range(9): add(click(), t_of["S4"] + .10 + .135 * k, G * .7)                      # chewing
for x in (t_of["S4"] + .25, t_of["S4"] + .9, t_of["S4b"] + .35, t_of["S4b"] + .8, t_of["S4b"] + 1.45): add(squeak(2300 + rnd.random() * 700), x, G * .5)
for k in range(10): add(popf(300, .03), T5 + .05 + .099 * k, G * .45)
for k, x in enumerate(LAND6): add(popf(380 + 18 * k, .04), x, G * .5)
add(boing(), T6 + .66, G * .8); add(thud(100, .14), T6 + 1.02, G * 1.6); add(popf(900, .06), T6 + 1.08, G * .8)
for i in range(9): x = T7 + .30 + .17 * i; add(thud(150 + 12 * i, .07), x, G * 1.1); (add(meow(560 + 40 * i, .22), x + .05, G * .40) if i % 3 == 0 else None)
T8 = t_of["S8"]
for k in range(int((T9 - T8) / .224)): add(thud(210 + 30 * (k % 2), .045), T8 + .224 * k + .1, G * .55)
for k in range(9): add(squeak(2500 + rnd.random() * 900, .07), T8 + .75 + .11 * k, G * .45)
add(meow(660, .45), T8 + .15, G * .8)
add(whoosh(.8, 300, 2600), T9 + .05, G * .8); add(meow(560, .40), D - 1.15, G * .7); add(whoosh(.6, 400, 4000), D - .65, G * .6)
v = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", VO + "/vo.wav", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"], capture_output=True).stdout; v = np.frombuffer(v, np.float32); m = min(len(v), len(A)); duck = np.ones(len(A)); e = np.convolve(np.abs(v[:m]), np.ones(2400) / 2400, "same"); duck[:m] = 1 - .50 * np.clip(e / .05, 0, 1); A = A * duck; A[:m] += v[:m]; A = np.tanh(A * 1.05) / 1.05; A = A[:int(D * SR)]; A[-900:] *= np.linspace(1, .0, 900)
import wave; w = wave.open(f"{tmp}/a.wav", "wb"); w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(A, -1, 1) * 32700).astype(np.int16).tobytes()); w.close()
r = subprocess.run(["ffmpeg", "-nostats", "-i", f"{tmp}/a.wav", "-af", "loudnorm=I=-15.6:TP=-2.0:LRA=9:print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr; j = json.loads(r[r.rindex("{"):])
run("ffmpeg", "-y", "-loglevel", "error", "-i", f"{tmp}/a.wav", "-af", f"loudnorm=I=-15.6:TP=-2.0:LRA=9:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']},aresample=48000", f"{tmp}/a2.wav")
# ---- 4) picture
enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", f"{W}x{H}", "-framerate", "60", "-i", "-", "-i", f"{tmp}/a2.wav", "-vf", "eq=contrast=1.06:saturation=1.25:gamma=1.02,format=yuv420p", "-c:v", "libx264", "-crf", "19", "-preset", "medium", "-profile:v", "high", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-t", f"{D:.4f}", OUT], stdin=subprocess.PIPE)
WHIP = {"S3": 1, "S4": -1, "S5": 1, "S7": -1, "S8": 1}; cuts = [(start[n], n) for n in ORD]; SMASH = {round(DROP[-1], 3): .07, round(t_of["S4"] - .62, 3): .08, round(t_of["S6"] + 1.02, 3): .05}
for i, im in enumerate(reader()):
    t = i / 60; im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4) if im.shape[1] != W else im; bl = cv2.GaussianBlur(im, (0, 0), 1.6); im = cv2.addWeighted(im, 1.45, bl, -.45, 0)
    z = 1 + sum(a * math.exp(-(t - q) / .10) for q, a in SMASH.items() if t >= q)
    if z > 1.003: im = cv2.warpAffine(im, np.float32([[z, 0, W / 2 * (1 - z)], [0, z, H / 2 * (1 - z)]]), (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    for st, n in cuts:
        if n in WHIP and st > 0 and -4 <= i - st < 5:
            k = (4 + (i - st) + 1) / 5 if i < st else (5 - (i - st)) / 5; s = WHIP[n]; dx = (-1 if i < st else 1) * s * W * .40 * k ** 2; im = cv2.warpAffine(im, np.float32([[1, 0, dx], [0, 1, 0]]), (W, H), borderMode=cv2.BORDER_REFLECT); im = cv2.blur(im, (max(3, int(150 * k)), 1))
    pi_ = Image.fromarray(cv2.cvtColor(im, cv2.COLOR_BGR2RGB)).convert("RGBA"); hud(pi_, t); caption(pi_, t); enc.stdin.write(cv2.cvtColor(np.asarray(pi_)[:, :, :3], cv2.COLOR_RGB2BGR).tobytes())
enc.stdin.close(); enc.wait(); print("WROTE", OUT, subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration,size:stream=width,height,nb_frames,r_frame_rate", "-of", "csv=p=0", OUT], capture_output=True, text=True).stdout)
