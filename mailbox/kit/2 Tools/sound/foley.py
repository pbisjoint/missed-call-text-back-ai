"""foley.py - sounds built from what a thing IS: material, size, how hard, which room. Only numpy + scipy. No files, no licences, always different.

  import foley as F
  t = F.Track(17.1)                                   # seconds, 48 kHz stereo
  t.add(0.55, F.hit("plastic", size=1.0, hard=.8), db=-8, pan=.1)      # a hit at 0.55 s, loudest point -8 dBFS
  t.add(6.50, F.plug_in(), db=-7)
  t.save("foley.wav", room="tiles")                   # one room for the whole place, or every sound floats
  F.mix("vo.wav", "foley.wav", "mix.wav")             # makes room for the voice, sets -16 LUFS and the peak

Order for a good hit: 1 contact (2 to 5 ms, bright) + 2 body (the material rings) + 3 weight (low, short) + 4 what is loose rattles late (20 to 90 ms) + 5 room.
Python -I foley.py demo out.wav plays every sound once, 0.8 s apart, and prints the list."""
import sys, math, subprocess, re, wave
import numpy as np
from scipy.signal import fftconvolve, butter, sosfilt
SR = 48000; rng = np.random.default_rng(7)
# ratios of the ringing tones, how fast they die (bigger = faster), base tone in Hz for size 1, share of contact noise, brightness
MAT = dict(plastic=([1, 1.29, 1.59, 1.94, 3.29, 5.1], 88, 375, .60, 5200), plate=([1, 1.41, 2.09, 2.76, 3.9], 62, 230, .50, 4200), brass=([1, 2.32, 4.25, 6.63, 9.38, 12.2], 17, 980, .28, 11000), glass=([1, 2.65, 5.04, 7.9], 32, 1950, .25, 12000),
           ceramic=([1, 1.59, 2.31, 2.46], 62, 2100, .45, 9000), wood=([1, 1.49, 2.16, 2.85], 46, 960, .55, 4200), rubber=([1, 1.5, 2.2], 78, 120, .25, 900), metal=([1, 1.38, 2.05, 3.6, 4.61, 6.0], 36, 1000, .40, 9000), stone=([1, 1.9, 2.7, 3.9], 60, 420, .7, 5200))
# checked 24 Dec 2026 against five real CC0 recordings (Freesound 707823 plastic box, 410363 metal, 427389 glass, 615308 cup, 405550 wood): real things ring 2 to 4 times shorter than our first numbers. One object each, so a direction, not a law
def T(d): return np.arange(int(d * SR)) / SR
def noise(d): return rng.standard_normal(int(d * SR))
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [max(lo, 20) / (SR / 2), min(hi, SR / 2 * .98) / (SR / 2)], "band", output="sos"), x)
def lp(x, f, o=2): return sosfilt(butter(o, min(f, SR / 2 * .98) / (SR / 2), "low", output="sos"), x)
def norm(x): return x / (np.abs(x).max() + 1e-9)
def put(a, b, at): i = int(at * SR); n = max(len(a), i + len(b)); y = np.zeros(n); y[:len(a)] += a; y[i:i + len(b)] += b; return y
def hit(m="plastic", size=1.0, hard=.7, weight=.5):
    """size 1 = a fist, 0.3 = a coin, 3 = a door. hard 0..1. weight = low push"""
    R_, dk, f0, cn, br = MAT[m]; f0 = f0 / size ** .8 * rng.uniform(.96, 1.04); d = min(1.6, 5.5 / (dk / size ** .35) + .06); t = T(d); y = np.zeros(len(t))
    for i, r in enumerate(R_):
        f = f0 * r * rng.uniform(.985, 1.015)
        if f < SR * .45: y += np.sin(2 * math.pi * f * t + rng.uniform(0, 6)) * np.exp(-t * dk / size ** .35 * (1 + .55 * i)) * (hard ** (i * .75)) * rng.uniform(.7, 1.1) / (1 + .35 * i)
    y = norm(y); c = lp(noise(.02), br * (.35 + .65 * hard)) * np.exp(-T(.02) * 380); y = put(y, norm(c) * cn * (.4 + .8 * hard), 0)
    if weight: w = T(.16); y = put(y, np.sin(2 * math.pi * (95 / size ** .3) * w * (1 - .9 * w)) * np.exp(-w * 30) * weight, 0)
    a = int(.0006 * SR); y[:a] *= np.linspace(0, 1, a); return norm(y)
def rattle(m="plate", size=.4, n=4, first=.03, gap=.028, hard=.4):
    y = np.zeros(1); at = first; g = 1.
    for _ in range(n): y = put(y, hit(m, size * rng.uniform(.9, 1.1), hard, 0) * g, at); at += gap * rng.uniform(.8, 1.25); gap *= .86; g *= .62
    return y
def bump(m1="plastic", m2="plate", size=1.0, hard=.8): return norm(put(put(hit(m1, size, hard, .7), hit(m2, size * 1.5, hard * .8, .5) * .75, .0015), rattle(m2, .45, 3, .035, .03, .45) * .28, 0))
def scrape(d=.3, m="plastic", speed=1.0, press=.6):
    """two surfaces sliding: many tiny slips, coloured by the material"""
    R_, dk, f0, cn, br = MAT[m]; x = noise(d) * .3; k = max(3, int(d * 210 * speed)); x[rng.integers(0, len(x), k)] += rng.uniform(2, 9, k) * press; y = sum(bp(x, f0 * r * 1.5, f0 * r * 2.1) / (1 + i * .3) for i, r in enumerate(R_[:4])); e = np.sin(np.linspace(0, math.pi, len(y))) ** .6; return norm(y * e)
def whoosh(d=.45, peak=.55, lo=260, hi=2600, size=1.0):
    """air. peak = where in the movement it is fastest"""
    t = T(d); u = t / d; e = np.where(u < peak, (u / peak) ** 2.2, ((1 - u) / (1 - peak)) ** 1.6); x = noise(d); y = np.zeros(len(t)); B = 9; f = lo + (hi - lo) * e ** 1.3
    for i in range(B): c = lo * (hi / lo) ** (i / (B - 1)); y += bp(x, c * .8, c * 1.25) * np.exp(-((np.log2(f / c)) / .55) ** 2)
    return norm(lp(y, 6500 / size ** .5) * e)
def spring(d=.7, f=170, depth=.5): t = T(d); w = f * (1 + depth * np.exp(-t * 5) * np.sin(2 * math.pi * 13 * t)); p = 2 * math.pi * np.cumsum(w) / SR; return norm((np.sin(p) + .5 * np.sin(2.76 * p) + .28 * np.sin(5.4 * p)) * np.exp(-t * 6.5))
def squeak(d=.10, f0=620, f1=980): t = T(d); p = 2 * math.pi * np.cumsum(np.linspace(f0, f1, len(t)) * (1 + .02 * np.sin(2 * math.pi * 55 * t))) / SR; return norm((np.sin(p) + .45 * np.sin(2 * p) + .2 * np.sin(3 * p) + .1 * noise(d)[:len(t)]) * np.sin(np.linspace(0, math.pi, len(t))) ** .7)
def plug_in():
    """blades find the slot, slide, stop: scrape 60 ms, two springs give way, body lands on the plate"""
    y = scrape(.085, "metal", 1.6, .8) * .30; y = put(y, hit("metal", .35, .6, 0) * .35, .052); y = put(y, hit("metal", .30, .7, 0) * .40, .070); y = put(y, bump("plastic", "plate", 1.15, .75), .085); return norm(y)          # the big moment is 85 ms in
def switch(m="brass"): return norm(put(put(hit(m, .28, .5, 0) * .35, hit("plastic", .35, .85, .35), .022), hit("plate", .5, .5, .3) * .4, .024))
def chain(d=.2, n=9):
    y = np.zeros(int(d * SR))
    for i in range(n): y = put(y, hit("brass", .16, .5, 0)[: int(.03 * SR)] * rng.uniform(.4, 1), d * (i / n) ** 1.25)
    return norm(y)
def lamp_on(): t = T(.55); y = np.sin(2 * math.pi * (70 + 90 * np.exp(-t * 26)) * t) * np.exp(-t * 13); a = lp(noise(.55), 1500) * np.exp(-t * 11) * (1 - np.exp(-t * 90)) * .5; return norm(put(y + a, hit("glass", 1.0, .35, 0) * .16, .012))
def lamp_off(): return norm(put(lamp_on()[: int(.12 * SR)][::-1] * .4, hit("glass", .9, .3, .2) * .3, .10))
def hum(d, f=60., crackle=22):
    """live current: buzz with uneven small sparks"""
    t = T(d); s = np.sign(np.sin(2 * math.pi * f * t)) * .35 + sum(np.sin(2 * math.pi * f * k * t + k) / k ** .8 for k in (2, 3, 4, 6, 8, 12, 16)); s = bp(np.tanh(s * 1.3), 90, 3200) * (.8 + .2 * np.sin(2 * math.pi * 3.1 * t) * np.sin(2 * math.pi * 1.7 * t)); y = norm(s) * .45
    for a in np.sort(rng.uniform(0, max(d - .05, .01), int(d * crackle))): n = rng.integers(1, 4); y = put(y, bp(noise(.012), 1800, 9000) * np.exp(-T(.012) * 420) * rng.uniform(.15, .75), a) if n else y
    return norm(y[: len(t)] * np.minimum(1, np.minimum(t / .05, (d - t) / .06 + 1e-3)))
def whistle(notes, d=.17, cut=False):
    """notes in Hz. cut = he stops in the middle, caught"""
    y = np.zeros(1); at = 0.
    for i, f in enumerate(notes): last = cut and i == len(notes) - 1; L = d * (.45 if last else 1); t = T(L); v = f * (1 + .012 * np.sin(2 * math.pi * 6 * t)) * (1 + .05 * np.exp(-t * 40)); e = np.minimum(1, t / .015) * (np.ones(len(t)) if last else np.minimum(1, (L - t) / .035)); y = put(y, (np.sin(2 * math.pi * np.cumsum(v) / SR) + .06 * bp(noise(L), f * .9, f * 1.1)) * e, at); at += L * .97
    return norm(y)
def pop(f=420, up=2.1): t = T(.09); return norm(np.sin(2 * math.pi * np.cumsum(f * (1 + (up - 1) * (t / .09) ** .6)) / SR) * np.exp(-t * 42) * np.minimum(1, t / .002))
def dream(d=.8): t = T(d); y = sum(np.sin(2 * math.pi * f * t + i) * np.exp(-((t - d * .25 - .05 * i) / .16) ** 2) for i, f in enumerate((784, 988, 1175, 1568, 1976))); return norm(y + .35 * bp(noise(d), 3000, 9000) * np.sin(np.linspace(0, math.pi, len(t))) ** 2)
def yank(): return norm(put(put(scrape(.10, "rubber", 2, 1) * .5, hit("rubber", .8, .9, 1.), .07), spring(.5, 210, .7) * .35, .085))
def fuse(d=1.5):
    """hiss that gets nervous: thousands of tiny sparks, faster and brighter to the end"""
    t = T(d); e = .45 + .55 * (t / d) ** 2; y = bp(noise(d), 2600, 9500) * .30 * e; n = int(d * 95)
    for q in np.sort(rng.random(n) ** .7) * (d - .02): i = int(q * SR); k = min(int(.006 * SR), len(y) - i); y[i:i + k] += rng.standard_normal(k) * np.exp(-np.arange(k) / (SR * .0013)) * rng.uniform(.3, 1.) * .8
    return norm(y * np.minimum(1, t / .03))
def boom(d=2.6, size=1.):
    """crack, body, air going away, stones coming down"""
    t = T(d); f = 38 / size + 95 * np.exp(-t * 16); y = np.sin(2 * math.pi * np.cumsum(f) / SR) * np.exp(-t * 3.4 / size); y = np.tanh(2.4 * y) * .8
    y += lp(noise(d), 900) * np.exp(-t * 5.) * 2.2 + bp(noise(d), 1200, 7000) * np.exp(-t * 34) * .9 + lp(noise(d), 260) * np.exp(-t * 1.5) * 1.5 * (1 - np.exp(-t * 9))
    for q in .35 + np.sort(rng.random(16)) ** 1.4 * (d - .75): y = put(y, hit("wood", rng.uniform(.5, 1.3), .5, .5) * rng.uniform(.03, .13), q)[:len(t)]
    return norm(np.tanh(1.3 * y))
def step(ground="grass"): d = .14; t = T(d); lo, hi = dict(grass=(500, 3800), stone=(900, 5200), wood=(250, 1800)).get(ground, (500, 3800)); y = bp(noise(d), lo, hi) * np.exp(-t * 34) * (1 - np.exp(-t * 300)); y += .5 * np.sin(2 * math.pi * 95 * t) * np.exp(-t * 48); return norm(y)
def night(d): t = T(d); y = lp(noise(d), 420) * .25; c = np.sin(2 * math.pi * 4150 * t) * (np.sin(2 * math.pi * 21 * t) > .2) * (np.sin(2 * math.pi * .62 * t) > .35) * .05; return y * .4 + c
ROOM = dict(tiles=(.34, .16, 6500), living=(.24, .10, 4200), box=(.12, .14, 3000), hall=(.9, .20, 5000), outside=(.07, .03, 3000))
class Track:
    def __init__(s, sec): s.n = int(sec * SR); s.x = np.zeros((s.n, 2)); s.log = []
    def add(s, at, y, db=-12., pan=0., lead=0., name=""):
        """lead = seconds inside the sound before its important moment. at = when that moment happens in the picture"""
        i = int(round((at - lead) * SR)); y = norm(np.asarray(y, float)) * 10 ** (db / 20); y = y[max(0, -i):]; i = max(0, i); y = y[: max(0, s.n - i)]; l, r = math.cos((pan + 1) * math.pi / 4) * 1.2, math.sin((pan + 1) * math.pi / 4) * 1.2; s.x[i:i + len(y), 0] += y * l; s.x[i:i + len(y), 1] += y * r; s.log.append((round(at, 3), name, db)); return s
    def save(s, path, room="tiles", tone=-62.):
        rt, wet, br = ROOM[room]; t = T(rt * 1.3); out = s.x.copy()
        for c in (0, 1):
            ir = lp(noise(rt * 1.3)[: len(t)], br) * np.exp(-6.9 * t / rt) * (t > .006)
            for k in (.0071, .0113, .0174, .0231): ir[int((k + .0013 * c) * SR)] += .9 * (1 - k * 20)
            ir /= np.sqrt((ir ** 2).sum()); out[:, c] += fftconvolve(s.x[:, c], ir)[: s.n] * wet * 2.2
            out[:, c] += norm(lp(noise(s.n / SR + .01)[: s.n], 900)) * 10 ** (tone / 20) * 3
        wr(path, out); return s.log
def wr(p, x): w = wave.open(p, "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes()); w.close()
def rd(p): r = subprocess.run(["ffmpeg", "-v", "error", "-i", p, "-f", "f32le", "-ac", "2", "-ar", str(SR), "-"], capture_output=True, check=True).stdout; return np.frombuffer(r, np.float32).reshape(-1, 2).astype(float)
def loud(p): r = subprocess.run(["ffmpeg", "-nostats", "-i", p, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr; r = r[r.rfind("Summary"):]; return float(re.search(r"I:\s+(-?[\d.]+)", r).group(1)), float(re.search(r"Peak:\s+(-?[\d.]+)", r).group(1))
def mix(vo, fol, out, duck=7., lufs=-16., peak=-1.5):
    """the voice always wins: foley goes down by `duck` dB while he talks, 25 ms fast, 140 ms back"""
    v, f = rd(vo), rd(fol); n = len(f); v = np.vstack([v, np.zeros((max(0, n - len(v)), 2))])[:n]; e = np.abs(v).max(1); k = int(.025 * SR); e = np.convolve(e, np.ones(k) / k, "same"); on = (e > .012).astype(float); a = math.exp(-1 / (.14 * SR)); g = np.zeros(n); q = 0.; at = 1 - math.exp(-1 / (.02 * SR))
    for i in range(0, n, 32): z = on[min(i + 480, n - 1)]; q = q + (z - q) * (1 - (1 - at) ** 32) if z > q else z + (q - z) * a ** 32; g[i:i + 32] = q
    y = v + f * (10 ** (-duck * g / 20))[:, None]
    for _ in range(4):
        wr(out, y / max(1, np.abs(y).max())) if np.abs(y).max() > 1 else wr(out, y); I, P = loud(out); y = y / max(1, np.abs(y).max()) * 10 ** ((lufs - I) / 20); c = 10 ** ((peak - .4) / 20); m = np.abs(y).max(1); need = np.minimum(1, c / np.maximum(m, 1e-9)); w = int(.004 * SR)
        from scipy.ndimage import minimum_filter1d, uniform_filter1d
        y = y * uniform_filter1d(minimum_filter1d(need, 2 * w + 1), w)[:, None]
    wr(out, y); return loud(out)
if __name__ == "__main__" and len(sys.argv) > 2 and sys.argv[1] == "demo":
    D = dict(plastic_hit=hit(), plate_bump=bump(), brass=hit("brass", .5), glass=hit("glass"), ceramic=hit("ceramic"), wood=hit("wood", 1.5), scrape=scrape(), whoosh=whoosh(), spring=spring(), squeak=squeak(), plug_in=plug_in(), switch=switch(), chain=chain(), lamp_on=lamp_on(), lamp_off=lamp_off(), hum=hum(.7), whistle=whistle((1568, 1318, 1568, 1976), cut=True), pop=pop(), dream=dream(), yank=yank())
    t = Track(.8 * len(D) + .5); [(t.add(.2 + .8 * i, y, -8), print(f"{.2 + .8 * i:5.1f} s  {n:12} {len(y) / SR:.2f} s")) for i, (n, y) in enumerate(D.items())]; t.save(sys.argv[2])
