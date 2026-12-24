"""frame_check.py - measures ONE picture, a folder of pictures, or a video, the way a phone shows it.   Only numpy + pillow (+ ffmpeg for videos).

  python frame_check.py still.png [more.png]                         every number, one line per check
  python frame_check.py film.mp4 --at 0,0.5,1.0,3.9                  chosen seconds
  python frame_check.py still.png --hero 180,300,900,1200            your own hero box in pixels of the picture (x0,y0,x1,y1); wins over the guess
  python frame_check.py still.png --face 300,420,820,980 --eyes 300,440,820,640   exact boxes make the face checks real
  python frame_check.py new.png --beat "8 Examples to beat/plug happy end.jpg"    side by side, 90 px wide, grey, plus numbers -> *_beat.jpg

It CANNOT see: whether it is funny, whether the face is beautiful, whether the object is right. It finds measurable faults only. PASS here is never "good".
All positions are given in a 1080 x 1920 picture."""
import sys, os, subprocess, tempfile, argparse
import numpy as np
from PIL import Image
UI_TOP, UI_BOTTOM, UI_RIGHT = 150, 1500, 940          # the app draws over: above y 150, below y 1500, right of x 940 (from y 800 down)
CAP = (1230, 1400)                                    # our caption band
def load(p): return Image.open(p).convert("RGB")
def lum(a): a = a / 255.; a = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4); return a @ np.array([.2126, .7152, .0722])
def small(im, w): return np.asarray(im.resize((w, round(w * im.height / im.width)), Image.LANCZOS)).astype(float)
def lab(a):
    a = a / 255.; a = np.where(a <= .04045, a / 12.92, ((a + .055) / 1.055) ** 2.4); x = a @ np.array([[.4124, .2126, .0193], [.3576, .7152, .1192], [.1805, .0722, .9505]]) / np.array([.9505, 1, 1.089]); f = np.where(x > .008856, np.cbrt(x), 7.787 * x + 16 / 116); return np.stack([116 * f[..., 1] - 16, 500 * (f[..., 0] - f[..., 1]), 200 * (f[..., 1] - f[..., 2])], -1)
def guess_hero(im):
    """box of what differs most from the picture's own border. A guess: print it, look at it, correct it with --hero"""
    a = lab(small(im, 135)); h, w, _ = a.shape; top = a[int(h * .08):int(h * .64)]; side = np.concatenate([top[:, :5].reshape(-1, 3), top[:, -5:].reshape(-1, 3)]); med = np.median(side, 0); d = np.sqrt((((a - med) * [.6, 1, 1]) ** 2).sum(-1)); m = d > max(18, np.percentile(d, 60)); m[int(h * .72):] = False
    ys, xs = np.where(m)
    if len(xs) < 30: return None
    x0, x1 = np.percentile(xs, [3, 97]); y0, y1 = np.percentile(ys, [3, 97]); k = 1080 / w; return [int(v * k) for v in (x0, y0, x1 + 1, y1 + 1)]
def sharp(im):
    g = np.asarray(im.convert("L").resize((1080, 1920), Image.BICUBIC)).astype(float); L = 4 * g[1:-1, 1:-1] - g[:-2, 1:-1] - g[2:, 1:-1] - g[1:-1, :-2] - g[1:-1, 2:]; return float(L.var())
def measure(im, hero=None, face=None, eyes=None):
    k = 1080 / im.width; r = []; say = lambda ok, name, val, want: r.append((ok, name, val, want))
    say("PASS" if im.width >= 1080 else "LOOK" if im.width >= 720 else "FAIL", "picture size", f"{im.width}x{im.height}", "1080x1920; 720x1280 only for tests"); s = sharp(im); say("PASS" if s > 30 else "LOOK" if s > 20 else "FAIL", "sharpness", f"{s:.0f}", "over 45 for busy pictures; smooth walls 30 is normal; under 25 is really soft")
    guessed = hero is None; hero = guess_hero(im) if guessed else [int(v * k) for v in hero]; a = small(im, 270); L = lum(a); A = lab(a)
    if hero:
        x0, y0, x1, y1 = hero; hh = (y1 - y0) / 1920; tag = " (guessed box, check it)" if guessed else ""
        say("PASS" if .34 <= hh <= .66 else "LOOK", "hero height", f"{hh:.0%} of the picture, box {hero}" + tag, "40 to 60%; close shots may be bigger")
        left, right = x0, 1080 - x1; say("PASS" if min(left, right) >= 40 else "FAIL" if min(left, right) < 8 else "LOOK", "side air", f"left {left}px, right {right}px", "40 px or more, or cut on purpose"); say("PASS" if y0 >= UI_TOP - 40 else "LOOK", "head room", f"top at y {y0}", f"below y {UI_TOP - 40}")
        m = np.zeros(L.shape, bool); q = 270 / 1080; m[int(y0 * q):int(y1 * q), int(x0 * q):int(x1 * q)] = True; ring = np.zeros_like(m); p = int(90 * q); ring[max(0, int(y0 * q) - p):int(y1 * q) + p, max(0, int(x0 * q) - p):int(x1 * q) + p] = True; ring &= ~m; ring[int(1500 * q):] = False
        dl = float(np.sqrt(((np.median(A[m], 0) - np.median(A[ring], 0)) ** 2).sum())); say("PASS" if dl >= 35 else "LOOK" if dl >= 22 else "FAIL", "hero against background", f"colour distance {dl:.0f}", "35 or more"); gl = abs(float(np.median(A[m][:, 0]) - np.median(A[ring][:, 0]))); say("PASS" if gl >= 8 else "LOOK", "same in grey", f"brightness distance {gl:.0f}", "8 or more; below that a clear colour difference (35 or more) must carry it")
        ch = np.hypot(A[..., 1], A[..., 2]); hc, bc = float(np.percentile(ch[m], 70)), float(np.percentile(ch[~m], 70)); say("PASS" if hc >= bc else "LOOK", "hero is the most colourful thing", f"hero {hc:.0f}, rest {bc:.0f}", "hero the same or higher")
    for nm, b in (("face", face), ("eyes", eyes)):
        if not b: r.append(("ASK", nm + " box", "not given", "give --%s x0,y0,x1,y1, or this check does not count" % nm)); continue
        x0, y0, x1, y1 = [v * k for v in b]; over = max(0, min(y1, CAP[1]) - max(y0, CAP[0])); say("PASS" if over <= 0 else "FAIL", nm + " and captions", f"y {y0:.0f} to {y1:.0f}", f"nothing between y {CAP[0]} and {CAP[1]}"); say("PASS" if y0 >= UI_TOP and y1 <= UI_BOTTOM and x1 <= UI_RIGHT + 60 else "FAIL", nm + " free of the app's buttons", f"x {x0:.0f} to {x1:.0f}", f"y {UI_TOP} to {UI_BOTTOM}, x under {UI_RIGHT + 60}")
        if nm == "eyes": e = (y1 - y0) / 1920; say("PASS" if e >= .05 else "LOOK", "eye size", f"{e:.1%} of the height, {e * 160:.0f}px on a 90 px thumb", "5% or more = 8 px on the thumb")
    dark, burnt = float((L < .004).mean()), float((L > .97).mean()); say("PASS" if dark < .05 else "LOOK" if dark < .15 else "FAIL", "dead black", f"{dark:.1%}", "under 5%"); say("PASS" if burnt < .02 else "LOOK" if burnt < .06 else "FAIL", "burnt white", f"{burnt:.1%}", "under 2%")
    low = L[int(L.shape[0] * .8):]; say("PASS" if low.mean() > .03 else "LOOK", "lower fifth", f"brightness {low.mean():.2f}", "over 0.03, otherwise a black strip"); lo, hi = np.percentile(A[..., 0], [5, 95]); say("PASS" if hi - lo >= 26 else "LOOK", "light range", f"{hi - lo:.0f}", "26 or more. Never chase it with a dark wall: bright and friendly wins against a high number")
    g = np.abs(np.diff(A[..., 0], axis=1)); top3 = np.array([[g[i * g.shape[0] // 6:(i + 1) * g.shape[0] // 6, j * g.shape[1] // 3:(j + 1) * g.shape[1] // 3].mean() for j in range(3)] for i in range(6)]); i, j = np.unravel_index(top3.argmax(), top3.shape); r.append(("LOOK", "most busy place", f"row {i + 1} of 6, column {j + 1} of 3", "must be the hero's face or the proof, never the floor")); return r, hero
def table(t, im, **kw):
    r, hero = measure(im, **kw); print(f"\n{t}")
    for ok, n, v, w in r: print(f"  {ok:4}  {n:34} {v:48} want: {w}")
    f = sum(o == "FAIL" for o, *_ in r); a = sum(o == "ASK" for o, *_ in r); print(f"  => {f} FAIL, {sum(o == 'LOOK' for o, *_ in r)} LOOK, {a} not measured. PASS never means good."); return f, r, hero
def side_by_side(a, b, out):
    H = 1100; ims = [x.resize((round(H * x.width / x.height), H), Image.LANCZOS) for x in (a, b)]; g = [x.convert("L").convert("RGB").resize((270, 480), Image.LANCZOS) for x in (a, b)]; t = [x.resize((90, 160), Image.LANCZOS) for x in (a, b)]; W = ims[0].width + ims[1].width + 20 + 290; c = Image.new("RGB", (W, H), (24, 24, 24)); c.paste(ims[0], (0, 0)); c.paste(ims[1], (ims[0].width + 20, 0)); x = W - 280; c.paste(g[0], (x, 0)); c.paste(g[1], (x, 490)); c.paste(t[0], (x, H - 125 - 0) if False else (x, H - 120)); c.paste(t[1], (x + 100, H - 120)); c.save(out, quality=93); return out
def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter); p.add_argument("files", nargs="+"); p.add_argument("--at", default="0"); p.add_argument("--beat"); box = lambda s: [float(v) for v in s.split(",")]
    for n in ("hero", "face", "eyes"): p.add_argument("--" + n, type=box)
    a = p.parse_args(); bad = 0
    for f in a.files:
        if f.lower().endswith((".mp4", ".mov", ".webm", ".mkv")):
            pics = []; d = tempfile.mkdtemp()
            for t in a.at.split(","): o = os.path.join(d, f"{t}.png"); subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", t, "-i", f, "-frames:v", "1", o], check=True); pics.append((f"{f} at {t} s", o))
        else: pics = [(f, f)]
        for t, o in pics:
            im = load(o); n, r, _ = table(t, im, hero=a.hero, face=a.face, eyes=a.eyes); bad += n
            if a.beat:
                b = load(a.beat); rb, _ = measure(b); print("  against", a.beat)
                for nm in ("sharpness", "hero height", "hero against background", "same in grey", "light range"): va = [x for x in r if x[1] == nm]; vb = [x for x in rb if x[1] == nm]; print(f"    {nm:28} new: {va[0][2] if va else '-':46} champion: {vb[0][2] if vb else '-'}")
                print("  picture:", side_by_side(im, b, os.path.splitext(o if o == f else os.path.basename(t).replace(' ', '_') + '.x')[0] + "_beat.jpg"), "(left new, right champion). Now LOOK at it.")
    sys.exit(1 if bad else 0)
if __name__ == "__main__": main()
