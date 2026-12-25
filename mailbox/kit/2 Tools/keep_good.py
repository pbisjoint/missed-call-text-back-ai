#!/usr/bin/env python3
"""keep_good.py - REPAIR an edit instead of planning a new one. Works beside the Meowzzz engine (E7), changes none of its scripts.

Why: auto.py plans all shots again after every rejected one. Measured on 24 December: 19 of 25 shots were approved, 1 of 25 was still there one version later,
and "drop": true forbids the whole moment, also the parts that were good.

    python keep_good.py <engine folder>                      after ANY verdict in work/shots.json. NEVER run auto.py or plan.py after this one
    python keep_good.py <engine folder> --learn old.json ...  older plan.json files: their approved shots come back into the choice
    python keep_good.py <engine folder> --look                only measures every shot of the plan, changes nothing
    python keep_good.py <engine folder> --pin 0:K05_00327:33.85   YOUR eyes choose: place 0 (the first second) shows this moment from this second on. More than one is possible.
                                                              Only for this run. The other minimums still count, the pinned shot is shown to you like every new one

    python keep_good.py <engine folder> --colours             a repair that is already running: gives every chorus shot you have NOT approved yet a new colour behind him (see colours() below). Approved ones stay
    python keep_good.py <engine folder> --colours all         the same when everything is approved already: only the colours behind him change, moment, cut and size stay. Every changed shot has to be looked at once more. The plan before it: work/plan_before_colours.json
    python keep_good.py <engine folder> --colours 14:blue 11:fog   YOUR eyes choose: place:colour, places counted from 0. Colours: fog, purple, magenta, blue, red, orange, green, crimson. Goes together with "all"

What it does: approved shots stay exactly as they are (one exception: a pose standing longer than 1.6 s in the build is cut in two and shown to you again). Only the rejected ones
are replaced: moments not yet in the edit first, then approved shots of older versions, then unused stretches of clean footage. Every shot whose length, speed or file changed is shown to you again.
All minimums of the engine are tested BEFORE plan.json is written and again before the render. If one fails it says which and STOPS. It never fills up with weak footage.
Verdict: {"<id>": {"code": "...", "ok": false, "subject": "why, 3+ words"}}. Optional "ban": true = never this moment again.
Two measured rules apply on top of your "ok" (a shot that breaks one is replaced; "keep_because": "at least eight words" overrules it):
  1 the character has a tracked box      (R3: all 10 without one were rejected, 4 by ChatGPT, 6 by Claude. Allowed without: army pictures you rated 4 or 5)
  2 he fills 45 to 88 % of the height    (8 of 9 closer ones were rejected; the last shot may be closer)
In the calm first half nothing is cut out, so moments with a weak cut-out are welcome there. Frames with little contrast count as "blank" in the engine. Grey stone or fog behind a character you tracked and rated 4 or 5 is not blank: such stretches may be used (dark frames and menus never).
exit 0 finished video, with out/UPLOAD.txt for its hook | 3 look at work/review/shots_*.jpg (only the NEW shots are on it) or final_*.jpg | 4 more footage needed"""
import bisect, copy, json, os, random, subprocess, sys, shutil
A = sys.argv[1:]; RENDER = "--render" in A   # --render: only used by this tool itself, renders the plan with the room under the hook bar
if not A or A[0] in ("-h", "--help"): sys.exit(__doc__)
E = os.path.abspath(A[0]); ME = os.path.abspath(__file__)
if not os.path.isfile(os.path.join(E, "scripts", "plan.py")): sys.exit("no engine in " + E)
def after(flag):
    """the words behind a flag, up to the next flag"""
    if flag not in A: return []
    q = A[A.index(flag) + 1:]; return q[:next((i for i, x in enumerate(q) if x.startswith("--")), len(q))]
LEARN = [os.path.abspath(x) for x in after("--learn")]; PIN = {}
for x in after("--pin"):
    try: a, b, c = x.split(":"); PIN[int(a)] = (b, float(c))
    except ValueError: sys.exit("--pin needs place:moment:second, for example 0:K05_00327:33.85")
sys.path.insert(0, os.path.join(E, "scripts")); os.chdir(E); sys.argv = [sys.argv[0]]
import numpy as np
from common import *
import style, floors, review, spot
import plan as P
LO, HI, MAXBUILD, MAXCHORUS = 0.45, 0.88, 1.6, 0.8
W = lambda n: os.path.join(WORK, n)
cfg = load_config(); asp = 1.0 if cfg["aspect"] == "square" else 9 / 16.0
plan, moments, foot = jload(W("plan.json")), jload(W("moments.json")), jload(W("footage.json"))
if not (plan and moments and foot): sys.exit("run auto.py first until it stops for the close-up check of the shots")
foot = {f["idx"]: f for f in foot}; got = jload(W("shots.json"), {}); idx = jload(os.path.join(review.RDIR, "shots_index.json"), {})
M = {m["id"]: m for k in ("hero", "action") for m in moments[k]}; store = jload(W("good_shots.json"), {"good": {}, "bad": {}, "ban": [], "fit": {}}); store.setdefault("why", {}); key = review.shot_key
# the engine's fingerprint of a shot contains the whole path of the film. After a move (other cloud, his computer) all verdicts would be lost without a word: carry them over
byname = {os.path.basename(f["path"].replace("\\", "/")): f for f in foot.values()}; moved = {}
def same_film(s, f): return (f["width"], f["height"]) == (s["src_w"], s["src_h"]) and abs(float(f["fps"]) - float(s["src_fps"])) <= 0.5 and f["idx"] == s["src"]
def move(shots):
    for s in shots:
        f = byname.get(os.path.basename(s["path"].replace("\\", "/")))
        if not f or f["path"] == s["path"] or not same_film(s, f): continue
        a = key(s); s["path"] = f["path"]; b = key(s); moved[a] = b
        for d in (got, idx, store["why"]):
            if a in d and b not in d: d[b] = d[a]
move(plan["shots"])
if any(s["path"] != byname[os.path.basename(s["path"].replace("\\", "/"))]["path"] for s in store["good"].values() if os.path.basename(s["path"].replace("\\", "/")) in byname):
    G = list(store["good"].values()); move(G); store["good"] = {key(s): s for s in G}
OLD = [(p, jload(p)) for p in LEARN]
for p, q in OLD:
    if not q: sys.exit("cannot read " + p)
    move(q["shots"])
if plan.get("song", {}).get("file") and not os.path.isfile(plan["song"]["file"]):
    n = os.path.basename(plan["song"]["file"].replace("\\", "/")); q = [os.path.join(d, x) for d, _, F_ in os.walk(os.path.join(E, "songs")) for x in F_ if x == n]
    if q: plan["song"]["file"] = q[0]; moved["song"] = q[0]
if moved and "--look" not in A:
    for n, o in (("plan.json", plan), ("shots.json", got)):
        if os.path.isfile(W(n)) and not os.path.isfile(W("before_move_" + n)): shutil.copy2(W(n), W("before_move_" + n))
        jdump(o, W(n))
    jdump(idx, os.path.join(review.RDIR, "shots_index.json")); print("the engine folder was moved: %d shots found again, their verdicts are kept" % len([k for k in moved if k != "song"]))
span = lambda s: (s["ss"], s["ss"] + (s["t1"] - s["t0"]) * s["speed"]); mid = lambda s: sum(span(s)) / 2; main_ = plan.get("main", "")

def height(s):
    """share of the picture height the character fills, in the middle of the shot"""
    if not s.get("box"): return None
    t = mid(s); f = s["focus"]; z = style.interp(f, t, 3) if isinstance(f[0], (list, tuple)) else f[2]
    return (style.interp(s["box"], t, 4) - style.interp(s["box"], t, 2)) * z * s["src_h"] * asp / min(s["src_w"], s["src_h"] * asp)

def verdict(s):
    """True approved | False rejected (with reason) | None nobody looked at it yet"""
    k = key(s); d = got.get(k)
    h = height(s); m_ = M.get(s["moment"], {}); army = h is None and m_.get("role") == "intro" and m_.get("score", 0) >= 4   # a strong army or arena picture needs no single hero
    why = "" if army else "no tracked character" if h is None else "%d %% of the height, too small" % (100 * h) if h < LO else "%d %% of the height, head and legs cut off" % (100 * h) if h > HI and s["kind"] != "end" else ""
    if d and k in idx and review.H(str(d.get("code", "")).strip().upper()) != idx[k]["code"]: return None, "wrong code, open the sheet"
    if d and d.get("ok") is not True: return False, d.get("subject", "rejected")
    if why and len(str((d or {}).get("keep_because") or s.get("keep_because", "")).split()) < 8: return False, why
    if d and k in idx and len(str(d.get("subject", "")).split()) >= 3: return True, d["subject"]
    return None, "not looked at yet"

def learn(p):
    n = 0
    for s in p["shots"]:
        k = key(s); ok, why = verdict(s)
        if ok and k not in store["good"]: store["good"][k] = copy.deepcopy(s); n += 1
        if ok: store["why"][k] = why
        if ok and got[k].get("keep_because"): store["good"][k]["keep_because"] = got[k]["keep_because"]
        if ok is False:
            store["good"].pop(k, None); h = height(s); store["bad"][k] = dict(src=s["src"], a=span(s)[0], b=span(s)[1], h=h, why=why)
            if (got.get(k) or {}).get("ban") and s["moment"] not in store["ban"]: store["ban"].append(s["moment"])
    return n

# ---- the white hook bar covers the top of the picture for the first six seconds (two lines: a fifth of it), and the engine draws its review sheets WITHOUT the bar.
# Measured on the Wemmbu plan, 25 December 2026: the face in the first second stood behind the bar and no sheet showed it. So: under the bar the picture slides down
# until the head is free (the empty strip that opens at the top is hidden by the bar itself, never more than its height), and the sheets show the bar
import render as RR, fx
_r = RR.Renderer(plan, cfg); BAR, BAR_END = (max([_r.hbar] + [b.shape[0] for _, _, b in _r.seqbars]) / _r.H, plan["hook"]["t1"]) if plan.get("hook") else (0.0, 0.0); Q = np.linspace(0, 1, 9); _down = {}; cam0 = style.cam_state
def head(s):
    """where the top of his head is on the finished picture (0 = upper edge), at nine moments of the shot"""
    L = s["t1"] - s["t0"]; out = []; z = s["zoom"]
    for q in Q:
        t = style.src_at(s, q * L); cx, cy, cw, ch = style.crop_rect(s["focus"], asp, s["src_w"], s["src_h"], t); zz = z[0] + (z[1] - z[0]) * q if len(z) == 2 else z[0] * (1 - q) ** 2 + 2 * (2 * z[1] - (z[0] + z[2]) / 2) * q * (1 - q) + z[2] * q * q
        out.append(0.5 + ((style.interp(s["box"], t, 2) - cy) / ch - 0.5) * (0.03 + zz))
    return np.array(out)
def room(s):
    k = (key(s), s["t0"], s["t1"])
    if k not in _down: n = np.clip(BAR + 0.07 - head(s), 0, BAR) if s.get("box") else np.zeros(9); _down[k] = np.convolve(np.r_[n[0], n, n[-1]], [0.25, 0.5, 0.25], "valid")   # soft, so that it looks like a camera
    return _down[k]
def cam(s, nxt, lt, L):
    sc, ro, dx, dy = cam0(s, nxt, lt, L); t = s["t0"] + lt
    if BAR and s["t0"] < BAR_END and t < BAR_END + 0.22: dy += float(np.interp(lt / max(L, 1e-3), Q, room(s))) * (1 - fx.ease_in(fx.clamp01((t - BAR_END) / 0.22)))   # goes back while the bar leaves
    return sc, ro, dx, dy
style.cam_state = cam; review.Renderer = lambda p, c, fast=False: RR.Renderer(dict(p, hook=plan.get("hook")), c, fast)
if RENDER: sys.argv = [sys.argv[0]] + (["--preview"] if "--preview" in A else ["--name", "edit"]); RR.main(); sys.exit(0)

HUD = 0.893   # below this line of a recorded game picture lie the hearts, the food and the hotbar of the person who filmed, in the middle
def hotbar(s):
    """are the hearts and the hotbar of the person who filmed in the picture? Four of the shots ChatGPT rejected had them. Under the hook bar the picture slides down and they leave it at the bottom"""
    if s["t0"] < BAR_END: return False
    x, y, w, h = style.crop_rect(s["focus"], asp, s["src_w"], s["src_h"], mid(s)); return y + h > HUD + 0.01 and x < 0.62 and x + w > 0.38

if "--look" in A:
    for s in plan["shots"]:
        h = height(s); print("%s %5.2f s %.2f long  %-10s height %-5s %s" % (key(s), s["t0"], s["t1"] - s["t0"], s["moment"], "none" if h is None else "%d%%" % (100 * h), {True: "KEEP", False: "OUT", None: "?"}[verdict(s)[0]] + "  " + verdict(s)[1] + ("  [HOTBAR in the picture]" if hotbar(s) else "") + ("  [head was behind the hook bar, picture moved down %d %%]" % (100 * room(s).max()) if s["t0"] < BAR_END and room(s).max() > 0.02 else "")))
    sys.exit(0)
for p, q in OLD:
    n = learn(q); print("learned %d approved shots from %s" % (n, p))
learn(plan)
for s in store["good"].values():   # other working folder or new footage added: same file name, new place, new number
    f = byname.get(os.path.basename(s["path"].replace("\\", "/")))
    if f and ((f["width"], f["height"]) != (s["src_w"], s["src_h"]) or abs(float(f["fps"]) - float(s["src_fps"])) > 0.5 or f["duration"] < span(s)[1]): s["path"] = "same name, other film"; continue
    if f and (f["path"] != s["path"] or f["idx"] != s["src"]): s["path"], s["src"], s["moment"] = f["path"], f["idx"], "K%02d%s" % (f["idx"], s["moment"][3:])
store["good"] = {k: s for k, s in store["good"].items() if os.path.isfile(s["path"]) and s["moment"] not in store["ban"]}

SEEN = [(m["src"], m["t0"], m["t1"]) for m in M.values() if m.get("box") and m["score"] >= 4] + [(s["src"],) + span(s) for s in store["good"].values() if s.get("box")]; _cum = {}
def bad_share(src, a, b):
    """the engine's test for menus, black and blank frames, but low contrast alone does not count where a character was tracked and seen by eye"""
    if src not in _cum:
        f = P.features(src); t = f["t"]; seen = np.zeros(len(t), bool)
        for q, x, y in SEEN:
            if q == src: seen |= (t >= x - 0.02) & (t <= y + 0.02)
        _cum[src] = (t.tolist(), np.r_[0, np.cumsum((f["val"] < 0.13) | (f["gui"] > 0.12) | ((f["std"] < 26) & ~seen))].tolist())
    t, c = _cum[src]; i, j = bisect.bisect_left(t, a), bisect.bisect_right(t, b)
    return (c[j] - c[i]) / (j - i) if j > i else 0.0
P.bad_share = bad_share   # so the engine's own score uses the same test
for s in store["good"].values():   # an approved shot of an older version belongs to the moment of today that contains it
    if s["moment"] not in M:
        q = [m for m in M.values() if m.get("box") and m["src"] == s["src"] and span(s)[0] >= m["t0"] - 0.03 and span(s)[1] <= m["t1"] + 0.05]
        if q: s["moment"] = q[0]["id"]

def gate(p, measure=True):
    """every minimum of the engine for this plan -> (passed, lines). A moment that is only known from an older version counts because you approved it by eye there, and only then"""
    old = {}
    for s in p["shots"]:
        if s["moment"] in M: continue
        k = s.get("old"); why = store["why"].get(k, "")
        if not why: return False, ["FAIL %s at %.2f s: nobody ever approved this moment" % (s["moment"], s["t0"])]
        a, b = span(s); o = old.setdefault(s["moment"], dict(id=s["moment"], src=s["src"], t0=a, t1=b, score=3.0, box=s["box"], iso=1.0, who=main_ if main_ and main_ in why.lower() else "", role="third")); o["t0"], o["t1"], o["iso"] = min(o["t0"], a), max(o["t1"], b), min(o["iso"], fit(s, measure))
    ok, lines, _ = P.score(p, dict(hero=moments["hero"] + list(old.values()), action=moments["action"])); return ok, lines

def fit(s, measure=True):
    """how clean the cut-out is, 0 to 1. measure=False: only if it was measured before, otherwise 1 (costs no time)"""
    k = review.H(str([os.path.basename(s["path"]), s["ss"], s["t1"] - s["t0"], s["speed"], s["focus"], s["box"]]))
    if k not in store["fit"] and not measure: return 1.0
    if k not in store["fit"]: store["fit"][k] = round(float(spot.shot_fit(s, asp)), 3)
    return store["fit"][k]

def clean(s, measure=True):
    """is the picture usable? In the calm first half the engine shows the real picture and cuts nothing out (render.py: mode "cine"), so a weak cut-out does not matter there.
    0.3 is how the engine says that the box stands beside the player, and then the camera would miss him. Under 0.15 something stands in front of him: ChatGPT found an obsidian pillar with 0.02 and
    0.00 in the first second, 25 December 2026"""
    q = fit(s, measure); return (q != 0.3 and q >= 0.15) if s["phase"] == "A" else q >= 0.55

def frame(s, m, fill):
    """box, camera and source fields of a new stretch: same calculation as plan.py, never closer than the rule allows"""
    f = foot[s["src"]]; a, b = span(s); keys = m["box"]; s["box"] = keys; s["src_w"], s["src_h"], s["src_fps"], s["path"] = f["width"], f["height"], float(f["fps"]), f["path"]
    bh = max([style.interp(keys, t, 4) - style.interp(keys, t, 2) for t in (a, (a + b) / 2, b)] + [0.03]); z = style.fit_zoom(bh, fill, f["width"], f["height"], asp); z = 1.12 if asp == 1 and z < 1.12 and bh * 1.12 <= HI else z   # this close the hotbar can stay out of the picture
    kk = [[t] + [float(np.mean([style.interp(keys, t + o, c) for o in (-0.12, -0.06, 0, 0.06, 0.12)])) for c in (1, 2, 3, 4)] for t in np.round(np.arange(a, b + 0.13, 0.12), 3).tolist()]
    up = 0.12 if s["t0"] < min(cfg["hook_seconds"], plan["D"]) else 0.075
    low = HUD - 0.5 / z if asp == 1 and z >= 1.119 else 9   # his feet may leave the picture, the foreign hearts have to
    s["focus"] = [[k[0], round((k[1] + k[3]) / 2, 4), round(min((k[2] + k[4]) / 2 - up / z, low), 4), round(z, 3)] for k in kk]

def hue_for(m, s, near):
    """a colour that is neither his own nor the one of the neighbours: he must stand out"""
    sh = m.get("shue"); d = lambda h: 180 if sh is None else min(abs(sh - style.HUE_DEG[h]), 360 - abs(sh - style.HUE_DEG[h]))
    ok = [h for h, _ in style.THEMES[plan["theme"]] if d(h) >= 34 and h not in near] or [h for h, _ in style.THEMES[plan["theme"]] if h not in near] or [s["hue"]]
    return s["hue"] if s["hue"] in ok else ok[0]

S = plan["shots"]
# a long standing pose in the build is cut in two on the beat, the second half gets a new shot
i = 0; made = set()
while i < len(S):
    s = S[i]; L = s["t1"] - s["t0"]
    if s["phase"] == "A" and L > MAXBUILD and len(str((got.get(key(s)) or {}).get("keep_because", "")).split()) < 8:
        c = [b for b in plan["beats"] if s["t0"] + 0.6 <= b <= s["t1"] - 0.6]
        if c:
            c = min(c, key=lambda b: abs(b - (s["t0"] + s["t1"]) / 2)); n = copy.deepcopy(s); s["t1"] = n["t0"] = round(c, 3); n["trans"] = dict(n["trans"], type="cut", xt="none", wf=False); S.insert(i + 1, n); made.add(i + 1); print("%.2f s: %.2f s of one picture, cut in two at %.2f" % (s["t0"], L, c))
            got_first = got.get(key(s)); i += 1
    i += 1
state = [(False, "new slot") if i in made else verdict(s) for i, s in enumerate(S)]; free = [i for i, (o, _) in enumerate(state) if o is False]
for s, (o, w) in zip(S, state):
    if o and s["moment"] not in M: s["old"] = key(s)
for i, (mid_, x) in PIN.items():
    if not 0 <= i < len(S): sys.exit("--pin: there are places 0 to %d" % (len(S) - 1))
    if not (M.get(mid_) or {}).get("box") and not any(g["moment"] == mid_ for g in store["good"].values()): sys.exit("--pin: %s is neither a moment with a tracked character in work/moments.json nor an approved shot of an older version" % mid_)
    if i not in free: free.append(i)

def refused(n, h, share=0.85, size=0.05):
    """the same picture as one you rejected: same film, nearly the same stretch, same size. The newest verdict counts, also against an older approval"""
    if (got.get(key(n)) or {}).get("ok") is False: return True
    a, b = span(n)
    return any((got.get(k) or {}).get("ok") is False and q["src"] == n["src"] and q["h"] is not None and h is not None and abs(q["h"] - h) < size and min(q["b"], b) - max(q["a"], a) > share * max(q["b"] - q["a"], b - a) for k, q in store["bad"].items())

def options(i, S, taken, noise):
    s0 = S[i]; L = s0["t1"] - s0["t0"]; near = [taken[j] for j in (i - 1, i + 1) if j in taken]; big = s0["kind"] == "end" or abs(s0["t0"] - plan["D"]) < 1e-3; out = []
    used = [t["moment"] for t in taken.values()]; busy = [(t["src"],) + span(t) for t in taken.values()]
    clash = lambda src, a, b: any(src == q and min(b, d) - max(a, c) > 0.01 for q, c, d in busy)
    if i in PIN:
        name, x = PIN[i]; speeds = sorted({min(s0["speed"], 0.65), 0.5, 0.42, 0.36}, reverse=True); base = {f: copy.deepcopy(v) for f, v in s0.items() if f not in ("keep_because", "old")}
        for k, g in store["good"].items():       # the part of an approved shot, with the camera you approved
            a, b = span(g)
            for sp in speeds:
                if g["moment"] != name or x < a - 0.03 or x + L * sp > b + 0.03 or clash(g["src"], x, x + L * sp): continue
                n = copy.deepcopy(base); n.update({f: copy.deepcopy(g[f]) for f in ("moment", "src", "path", "box", "focus", "src_w", "src_h", "src_fps") if f in g}); n.update(ss=round(x, 3), speed=sp); h = height(n)
                if h is not None and LO <= h <= max(HI, height(g) + 0.03): n["old"] = k if name not in M else None; n["keep_because"] = "pinned to this place by eye, stronger than what the tool found"; out.append((1000 + 10 * sp, n, "pinned by you, out of an approved shot"))
        m = M.get(name) or {}; end = min(m.get("t1", 0), foot[m["src"]]["duration"] - 0.05) if m.get("box") else 0
        for sp in speeds:
            if x < m.get("t0", 1e9) - 0.03 or x + L * sp > end + 0.03 or clash(m["src"], x, x + L * sp): continue
            for fill in (0.80, 0.74, 0.68, 0.60):
                n = copy.deepcopy(base); n.update(moment=name, src=m["src"], ss=round(x, 3), speed=sp); frame(n, m, fill); h = height(n)
                if LO <= h <= HI: n["old"] = None; out.append((990 + 10 * sp + fill, n, "pinned by you"))
        return sorted(out, key=lambda o: -o[0])
    for k, g in store["good"].items():
        g_span = span(g)[1] - span(g)[0]; sp = min(g["speed"], g_span / L); sp = sp if abs(sp - g["speed"]) > 1e-6 else g["speed"]; rest = g_span - L * sp
        if g["phase"] != s0["phase"] or sp < 0.36 or used.count(g["moment"]) >= 2 or any(n["moment"] == g["moment"] for n in near): continue
        for off in ((0, rest / 2, rest) if rest > 0.1 else (0,)):   # a shorter place: the beginning, the middle or the end of what you approved
            x = round(g["ss"] + off, 3)
            if clash(g["src"], x, x + L * sp): continue
            n = {f: copy.deepcopy(v) for f, v in s0.items() if f not in ("keep_because", "old")}; n.update({f: copy.deepcopy(g[f]) for f in ("moment", "src", "path", "box", "focus", "mode", "hue", "ramp", "src_w", "src_h", "src_fps", "rush", "glow", "rim", "particles", "keep_because") if f in g}); n["ss"] = x; n["speed"] = sp
            h = height(n)   # another length shows another part of the moment: measure again
            if h is None or h < LO or (h > (max(HI, height(g) + 0.03) if g.get("keep_because") else HI) and s0["kind"] != "end") or refused(n, h): continue
            n["old"] = k if g["moment"] not in M else None; sc = M.get(g["moment"], {}).get("score", 3)
            out.append((noise() + 100 - 25 * hotbar(n) - 20 * (off > 0) - 120 * refused(n, h, 0.4, 0.12) + 10 * sc - 100 * used.count(g["moment"]) - 15 * sum(x_["src"] == g["src"] for x_ in near) - 8 * sum(x_["hue"] == g["hue"] and x_["mode"] == g["mode"] for x_ in near), n, "approved before"))
    for m in M.values():
        if not m.get("box") or m.get("iso", 0) < (0 if s0["phase"] == "A" else 0.75 if big else 0.5) or m["score"] < (4 if big else 3) or m["id"] in store["ban"] or m.get("blocked") or used.count(m["id"]) >= 2 or any(n["moment"] == m["id"] for n in near): continue
        if big and main_ and main_ not in m.get("who", "").lower(): continue
        end = min(m["t1"], foot[m["src"]]["duration"] - 0.05)
        for sp in sorted({min(s0["speed"], 0.65), 0.5, 0.42, 0.36}, reverse=True):
            x = m["t0"]; hit = False
            while x + L * sp <= end + 0.02:
                if not clash(m["src"], x, x + L * sp) and P.bad_share(m["src"], x, x + L * sp) <= 0.05:
                    for fill in ((0.86, 0.74) if s0["kind"] == "end" else (0.78, 0.70) if big else (0.66, 0.56) if s0["phase"] == "A" else (0.74, 0.62)):
                        n = {f: copy.deepcopy(v) for f, v in s0.items() if f not in ("keep_because", "old")}; n.update(moment=m["id"], src=m["src"], ss=round(x, 3), speed=sp); frame(n, m, fill); h = height(n)
                        if not LO <= h <= HI or refused(n, h): continue
                        if any(b["src"] == n["src"] and min(b["b"], span(n)[1]) - max(b["a"], x) > 0.5 * min(b["b"] - b["a"], L * sp) and b["h"] is not None and abs(b["h"] - h) < 0.12 for b in store["bad"].values()): continue
                        if n["phase"] != "A":
                            n["hue"] = hue_for(m, n, [q["hue"] for q in near]) if not big else n["hue"]; n["mode"] = "solid" if n["mode"] == "natural" else n["mode"]; n["rush"] = 0.0
                            if n["mode"] == "solid": n["rim"] = n["hue"]
                        again = any(b["src"] == n["src"] and min(b["b"], span(n)[1]) - max(b["a"], x) > 0.5 * min(b["b"] - b["a"], L * sp) for b in store["bad"].values())   # nearly what you rejected, only closer or further away: last choice
                        n["old"] = None; out.append((noise() - 60 * again - 25 * hotbar(n) + 10 * m["score"] + 15 * m["iso"] - 100 * used.count(m["id"]) - 15 * sum(q["src"] == m["src"] for q in near) + 20 * (sp - 0.36), n, "new stretch")); hit = True
                x += 0.12
            if hit: break
    return sorted(out, key=lambda o: -o[0])

EYE = {}
def paint(T):
    """the colours your eyes chose (--colours place:colour), also for a shot that was pinned into this place in the same call"""
    for i, c in EYE.items(): T[i].update(mode="haze" if c == "fog" else "solid", hue="purple" if c == "fog" else c, rim="white" if c == "fog" else c)

def colours(T, places, say, again=False):
    """the colour behind him, for shots nobody approved yet. The engine mixes colours when it plans, a repair took the colour of the old place: after the Wemmbu repair 9 of 17 chorus shots were purple
    behind a purple man, none blue, none in pale fog, and the best face of all versions (pink against cold blue) stood on pink. In his samples about 1 chorus shot in 5 is pale fog, "which makes the dark ones hit harder"."""
    ang = lambda a, b: min(abs(a - b), 360 - abs(a - b)); base = style.HUE_DEG.get(plan["theme"], 266); LOOK = ("mode", "hue", "rush", "glow", "rim", "particles"); ch = [i for i, s in enumerate(T) if s["phase"] != "A"]; mine = []
    paint(T)
    for i in ch:
        s = T[i]
        if i in EYE or i not in places or (verdict(s)[0] is True and not again): continue
        g = [g for g in store["good"].values() if g["moment"] == s["moment"] and g["phase"] == s["phase"] and len(str(g.get("keep_because", "")).split()) >= 8 and span(g)[0] - 0.05 <= span(s)[0] and span(s)[1] <= span(g)[1] + 0.05]
        if g: s.update({f: copy.deepcopy(g[0][f]) for f in LOOK if f in g[0]})   # the one you called the strongest keeps the look you saw
        else: mine.append(i)
    soft = {i for i in mine if "approved" in say.get(i, "")}; fog = [i for i in ch if T[i]["mode"] == "haze"]; want = int(round(len(ch) / 5.0))
    for i in sorted(mine, key=lambda i: (i in soft, -fit(T[i], False), i)):
        s = T[i]
        if len(fog) < want and s.get("box") and s["kind"] != "end" and abs(s["t0"] - plan["D"]) > 1e-3 and s["trans"]["type"] != "drop" and s["t1"] - s["t0"] >= 0.3 and fit(s, False) >= 0.8 and all(abs(i - j) > 2 for j in fog):
            s.update(mode="haze", hue="magenta" if plan["theme"] == "magenta" else "purple", rim="white", glow=1.0); fog.append(i)
    W_ = style.THEMES[plan["theme"]]; share = {h: 0.5 * w + 0.5 / len(W_) for h, w in W_}; solid = [i for i in ch if T[i]["mode"] == "solid"]; todo = [i for i in mine if i in solid]; n = {h: sum(T[i]["hue"] == h for i in solid if i not in todo) for h in share}
    for i in sorted(todo, key=lambda i: (i not in soft, i)):   # shots that were approved with their colour keep it as long as there is not too much of it
        s = T[i]; near = [T[j]["hue"] for j in (i - 1, i + 1) if 0 <= j < len(T) and T[j]["mode"] == "solid" and (j not in todo or j in soft or j < i)]; his = M.get(s["moment"], {}).get("shue"); his = base if his is None else his
        if not (i in soft and s["hue"] in share and n[s["hue"]] < share[s["hue"]] * len(solid) and s["hue"] not in near and not (again and ang(his, style.HUE_DEG[s["hue"]]) < 34)):   # 34 degrees: the engine's own rule, nobody stands in front of his own colour
            s["hue"] = max(share, key=lambda h: min(ang(his, style.HUE_DEG[h]), 90) / 90.0 - 1.2 * n[h] / (share[h] * len(solid)) - 1.5 * (h in near) - 2.0 * (again and ang(his, style.HUE_DEG[h]) < 34)); s["rim"] = s["hue"]
        if s["hue"] in n: n[s["hue"]] += 1

def solve(p, S, free, rnd):
    """fills the free places -> (missing places, {place: shot}, {place: line for the report})"""
    taken = {i: S[i] for i in range(len(S)) if i not in free}; miss = []; say = {}; noise = (lambda: rnd.uniform(-12, 12)) if rnd else (lambda: 0)
    order = sorted(free, key=lambda i: (i not in PIN, abs(S[i]["t0"] - p["D"]) > 1e-3, S[i]["kind"] != "end", i != 0, rnd.random() if rnd else i))   # drop, ending and first second choose first
    for i in order:
        for sc, n, how in options(i, S, taken, noise):
            if not clean(n, False): continue
            taken[i] = n; say[i] = "%5.2f s  %s  ->  %s from %.2f s, %s" % (S[i]["t0"], S[i]["moment"], n["moment"], n["ss"], how); break
        else: miss.append(i)
    return miss, taken, say

def broken(shots):
    """measures the cut-outs of a finished choice. A broken one is never chosen again"""
    n = 0
    for s in shots:
        q = fit(s)
        if not clean(s): n += 1; store["bad"]["fit" + key(s)] = dict(src=s["src"], a=span(s)[0], b=span(s)[1], h=height(s), why="box beside the player" if q == 0.3 else "cut-out broken %.2f" % q)
    return n

def usable(S, free):
    """every different moment that could be in this edit at all"""
    kept = {i: S[i] for i in range(len(S)) if i not in free}
    return {s["moment"] for s in kept.values()} | {o[1]["moment"] for i in free for o in options(i, S, kept, lambda: 0) if clean(o[1], False)}

ALL = "--colours" in A and "all" in after("--colours")
for x in after("--colours"):
    if x == "all": continue
    a, _, c = x.partition(":")
    if not a.isdigit() or int(a) >= len(S) or (c != "fog" and c not in style.HUE_DEG): sys.exit("--colours needs all or place:colour, for example 14:blue. Places 0 to %d, colours fog, %s" % (len(S) - 1, ", ".join(style.HUE_DEG)))
    if S[int(a)]["phase"] == "A": sys.exit("place %s is in the calm first half, there is no colour behind him" % a)
    EYE[int(a)] = c
calm = lambda s: s["phase"] == "A" or s["kind"] == "end" or s["trans"]["type"] == "drop" or len(str((got.get(key(s)) or {}).get("keep_because") or s.get("keep_because", "")).split()) >= 8   # drop and ending keep the colour of the theme, the strongest shot keeps its look
recolour = [i for i, (o, _) in enumerate(state) if i not in EYE and ((o is None and S[i]["phase"] != "A") or (o is True and ALL and not calm(S[i])))] if "--colours" in A else []
if recolour or EYE:
    if ALL or EYE: shutil.copy2(W("plan.json"), W("plan_before_colours.json"))
    before = [(s["mode"], s["hue"]) for s in S]
    paint(S)
    colours(S, recolour, {i: "approved" for i in recolour if state[i][0] is True}, ALL); made |= {i for i in recolour + list(EYE) if (S[i]["mode"], S[i]["hue"]) != before[i]}
    print("new colour behind him:", ", ".join("%.2f s %s" % (S[i]["t0"], "pale fog" if S[i]["mode"] == "haze" else S[i]["hue"]) for i in sorted(made)) or "nothing to change")
elif "--colours" in A: print("--colours: every chorus shot is approved, so nothing was changed. If the colours are still poor: --colours all")
for i, (name, x) in PIN.items():   # a pin that cannot work says why, before anything is searched
    if not options(i, S, {j: S[j] for j in range(len(S)) if j not in free}, lambda: 0):
        L = S[i]["t1"] - S[i]["t0"]; have = [(M[name]["t0"], M[name]["t1"])] if (M.get(name) or {}).get("box") else [span(g) for g in store["good"].values() if g["moment"] == name]
        sys.exit("--pin %d:%s:%.2f does not fit. The place at %.2f s needs %.2f to %.2f s of film. The moment goes from %s. Already in the edit: %s. Nothing was changed" % (i, name, x, S[i]["t0"], L * .36, L * .65,
                 ", ".join("%.2f to %.2f" % q for q in have), ", ".join("place %d %.2f to %.2f" % ((j,) + span(S[j])) for j in range(len(S)) if S[j]["moment"] == name and j != i) or "no"))
best = found = None; pool = usable(S, free); floor = floors.F["distinct_moments"][0]
def tries(a, b):
    """many orders give many results. Those that pass every minimum, the most different moments first (fewer repeats, and a reserve when you reject some), then the most shots you approved before"""
    global best
    R = []
    for v in range(a, b):
        miss, tk, say = solve(plan, S, free, random.Random(v) if v else None); q = dict(plan, shots=[tk[i] for i in range(len(S)) if i in tk])
        if not miss and free: colours(q["shots"], free, say)
        ok, lines = (False, []) if miss else gate(q, False)
        r = (len(miss), sum(l.startswith("FAIL") for l in lines)); best = min(best or (r, miss, lines), (r, miss, lines), key=lambda x: x[0])
        if ok: R.append((-len({t["moment"] for t in q["shots"]}), v - 1000 * sum("approved" in x for x in say.values()), q, tk, say))
    return sorted(R, key=lambda x: x[:2])
for _ in range(60):
    R = tries(0, 1 if not free else 8 if len(pool) < floor else 60) or (tries(60, 400) if free and len(pool) >= floor else []); again = False
    for _, _, q, tk, say in R:
        if broken([tk[i] for i in free]): pool = usable(S, free); again = True; break   # once more without the broken cut-outs
        if any(tk[i]["mode"] == "haze" and fit(tk[i]) < 0.8 and i in free and verdict(tk[i])[0] is None and "approved" not in say.get(i, "") for i in free): again = True; break   # pale fog shows every torn edge: now that it is measured, another shot gets the fog
        ok, lines = gate(q)
        if ok: found = q; break
    if not again: break
jdump(store, W("good_shots.json"))
if not found:
    _, miss, lines = best; npool = len(pool)
    write_result("keep_good", False, ["%d shots stay as they are" % sum(o is True for o, _ in state)] + (["%d rejected shots have NO good replacement: %s" % (len(miss), ", ".join("%.2f s" % S[i]["t0"] for i in miss))] if miss else [l for l in lines if l.startswith("FAIL")]) + ["%d different good moments of the character are known, %d are needed" % (npool, floors.F["distinct_moments"][0]), "nothing was changed, plan.json is the old one"],
                 ("" if len(LEARN) > 1 else "FIRST: --learn the plan.json of EVERY older version, their approved shots come back. ONLY AFTER THAT ") + "MORE FOOTAGE: at least %d new moments of 0.6 s or longer in which the character stands big in front of the camera, face or a real hit visible, in input/. First copy work/plan.json to another name. Mark the new moments in work/review.json with a tight box, run auto.py once (RUN.py edit go --new-plan) until it stops for the close-up check, then keep_good.py --learn <the copy>: the approved shots come back. Do not fill up with weak ones" % (max(2, 2 * len(miss), 2 * (floors.F["distinct_moments"][0] - npool)))); sys.exit(4)
if free or made:
    shutil.copy2(W("plan.json"), W("plan_before_repair.json"))
    for i in sorted(say): print("%s, cut-out %.2f%s" % (say[i], fit(tk[i]), "" if tk[i]["phase"] == "A" else ", behind him: %s" % ("pale fog" if tk[i]["mode"] == "haze" else tk[i]["hue"])))
    plan = dict(found, floor_lines=lines); jdump(plan, W("plan.json")); print("\n".join(l for l in lines if not l.startswith("OK")))
out_ = [s for s in plan["shots"] if verdict(s)[0] is False]   # must never happen, but a rejected shot is never rendered
if out_: write_result("keep_good", False, ["%s at %.2f s is rejected and still in the plan: %s" % (key(s), s["t0"], verdict(s)[1]) for s in out_], "run keep_good.py again. If it stays: --pin another moment into this place"); sys.exit(4)
pend = [s for s in plan["shots"] if verdict(s)[0] is None]
if pend:
    if any(key(s) not in idx for s in pend) or not any(f.startswith("shots_") and f.endswith(".jpg") for f in os.listdir(review.RDIR)): review.build_shots(cfg)
    write_result("keep_good", False, ["%d shots kept, %d replaced or new" % (len(plan["shots"]) - len(pend), len(pend))] + ["%s at %.2f s: %s" % (key(s), s["t0"], verdict(s)[1]) for s in pend],
                 "AI ACTION: open EVERY work/review/shots_*.jpg, add these ids to work/shots.json (keep the old entries), then run keep_good.py again. Not auto.py"); sys.exit(3)
py = lambda *a: subprocess.run([sys.executable] + list(a), cwd=E).returncode
ok, lines = gate(plan)
if not ok: write_result("keep_good", False, [l for l in lines if l.startswith("FAIL")], "nothing was rendered: these minimums fail. Reject the weakest shot (ok: false) and run keep_good.py again"); sys.exit(4)
sig = sha256(W("plan.json")) + "+room under the hook bar"; done = jload(W("done.json"), {}); out = os.path.join(OUT, "edit.mp4")
if done.get("render") != sig or not os.path.exists(out):
    if py(os.path.abspath(ME), E, "--render", "--preview") or py(os.path.abspath(ME), E, "--render"): sys.exit("render failed, see above")
    big, tmp = os.path.join(OUT, "edit_1440.mp4"), os.path.join(OUT, "edit_1440.part.mp4")
    r = subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", "scale=1440:-2:flags=lanczos", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", tmp]).returncode
    q = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets", "-show_entries", "stream=width,nb_read_packets", "-of", "csv=p=0", tmp], capture_output=True, text=True).stdout.strip().split(",")
    if r or q[0] != "1440" or abs(int(q[1]) - plan["T"] * plan["fps"]) > 2: sys.exit("the 1440 copy is broken (%s), nothing is marked as finished" % q)
    os.replace(tmp, big); done["render"] = sig; jdump(done, W("done.json"))
# the engine writes UPLOAD.txt only when it plans anew. After a repair the old one was still there (title of another hook) or none at all
import ideas
hk = plan["hook"]["text"] if plan.get("hook") else ""; c2 = dict(cfg, plot=ideas.plot_of(hk)); cs = ideas.generate(c2, plan["palette"], 40); con = dict(next((c for c in cs if c["hook_text"].upper() == hk), cs[0])); pk = jload(W("picks.json"), {})
if str(pk.get("hook_text", "")).upper() == hk: con.update({k: pk[k] for k in ("title", "description", "hashtags") if pk.get(k)})   # your own wording, if it was written for this hook
music = os.path.splitext(os.path.basename(plan["song"]["file"].replace("\\", "/")))[0].replace("-full", "").replace("-", " ")
if music.lower() not in con["description"].lower(): con["description"] += "\nMusic: " + music
open(os.path.join(OUT, "UPLOAD.txt"), "w", encoding="utf-8").write(P.upload_text(c2, plan, {"_concept": con}))
if py("scripts/qa.py", "out/edit.mp4"): sys.exit(1)
if not review.check_final(cfg): sys.exit(3)
print("REPAIR DONE: out/edit.mp4 with sound. Put it beside his best edit and write down where that one is still better")
