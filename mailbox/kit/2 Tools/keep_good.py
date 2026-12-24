#!/usr/bin/env python3
"""keep_good.py - REPAIR an edit instead of planning a new one. Works beside the Meowzzz engine (E7), changes none of its scripts.

Why: auto.py plans all shots again after every rejected one. Measured on 24 December: 19 of 25 shots were approved, 1 of 25 was still there one version later,
and "drop": true forbids the whole moment, also the parts that were good.

    python keep_good.py <engine folder>                      after ANY verdict in work/shots.json. NEVER run auto.py or plan.py after this one
    python keep_good.py <engine folder> --learn old.json ...  older plan.json files: their approved shots come back into the choice
    python keep_good.py <engine folder> --look                only measures every shot of the plan, changes nothing

What it does: approved shots stay exactly as they are (one exception: a picture that stands longer than 1.6 s before the drop is cut in two, look at both halves again). Only the rejected ones are replaced: first by approved shots of older versions, then by unused stretches of clean
footage. If there is nothing good left it says how many shots are missing and STOPS. It never fills up with weak footage.
Verdict: {"<id>": {"code": "...", "ok": false, "subject": "why, 3+ words"}}. Optional "ban": true = never this moment again.
Two measured rules apply on top of your "ok" (a shot that breaks one is replaced; "keep_because": "at least eight words" overrules it):
  1 the character has a tracked box      (R3: all 10 without one were rejected, 4 by ChatGPT, 6 by Claude. Allowed without: army pictures you rated 4 or 5)
  2 he fills 45 to 88 % of the height    (8 of 9 closer ones were rejected; the last shot may be closer)
exit 0 finished video | 3 look at work/review/shots_*.jpg (only the NEW shots are on it) or final_*.jpg | 4 more footage needed"""
import copy, json, os, subprocess, sys, shutil
A = sys.argv[1:]
if not A or A[0] in ("-h", "--help"): sys.exit(__doc__)
E = os.path.abspath(A[0])
if not os.path.isfile(os.path.join(E, "scripts", "plan.py")): sys.exit("no engine in " + E)
LEARN = [os.path.abspath(x) for x in A[A.index("--learn") + 1:] if not x.startswith("--")] if "--learn" in A else []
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
M = {m["id"]: m for k in ("hero", "action") for m in moments[k]}; store = jload(W("good_shots.json"), {"good": {}, "bad": {}, "ban": [], "fit": {}}); key = review.shot_key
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
    if why and len(str((d or {}).get("keep_because", "")).split()) < 8: return False, why
    if d and k in idx and len(str(d.get("subject", "")).split()) >= 3: return True, d["subject"]
    return None, "not looked at yet"

def learn(p):
    n = 0
    for s in p["shots"]:
        k = key(s); ok, why = verdict(s)
        if ok and k not in store["good"]: store["good"][k] = copy.deepcopy(s); n += 1
        if ok is False:
            store["good"].pop(k, None); h = height(s); store["bad"][k] = dict(src=s["src"], a=span(s)[0], b=span(s)[1], h=h, why=why)
            if (got.get(k) or {}).get("ban") and s["moment"] not in store["ban"]: store["ban"].append(s["moment"])
    return n

if "--look" in A:
    for s in plan["shots"]:
        h = height(s); print("%s %5.2f s %.2f long  %-10s height %-5s %s" % (key(s), s["t0"], s["t1"] - s["t0"], s["moment"], "none" if h is None else "%d%%" % (100 * h), {True: "KEEP", False: "OUT", None: "?"}[verdict(s)[0]] + "  " + verdict(s)[1]))
    sys.exit(0)
for p in LEARN:
    q = jload(p)
    if not q: sys.exit("cannot read " + p)
    n = learn(q); print("learned %d approved shots from %s" % (n, p))
learn(plan)
byname = {os.path.basename(f["path"].replace("\\", "/")): f for f in foot.values()}
for s in store["good"].values():   # other working folder or new footage added: same file name, new place, new number
    f = byname.get(os.path.basename(s["path"].replace("\\", "/")))
    if f and (f["path"] != s["path"] or f["idx"] != s["src"]): s["path"], s["src"], s["moment"] = f["path"], f["idx"], "K%02d%s" % (f["idx"], s["moment"][3:])
store["good"] = {k: s for k, s in store["good"].items() if os.path.isfile(s["path"]) and s["moment"] not in store["ban"]}

def fit(s):
    k = review.H(str([os.path.basename(s["path"]), s["ss"], s["t1"] - s["t0"], s["speed"], s["focus"], s["box"]]))
    if k not in store["fit"]: store["fit"][k] = round(float(spot.shot_fit(s, asp)), 3)
    return store["fit"][k]

def frame(s, m, fill):
    """box, camera and source fields of a new stretch: same calculation as plan.py, never closer than the rule allows"""
    f = foot[s["src"]]; a, b = span(s); keys = m["box"]; s["box"] = keys; s["src_w"], s["src_h"], s["src_fps"], s["path"] = f["width"], f["height"], float(f["fps"]), f["path"]
    bh = max([style.interp(keys, t, 4) - style.interp(keys, t, 2) for t in (a, (a + b) / 2, b)] + [0.03]); z = style.fit_zoom(bh, fill, f["width"], f["height"], asp)
    kk = [[t] + [float(np.mean([style.interp(keys, t + o, c) for o in (-0.12, -0.06, 0, 0.06, 0.12)])) for c in (1, 2, 3, 4)] for t in np.round(np.arange(a, b + 0.13, 0.12), 3).tolist()]
    up = 0.12 if s["t0"] < min(cfg["hook_seconds"], plan["D"]) else 0.075
    s["focus"] = [[k[0], round((k[1] + k[3]) / 2, 4), round((k[2] + k[4]) / 2 - up / z, 4), round(z, 3)] for k in kk]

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
state = [(False, "new slot") if i in made else verdict(s) for i, s in enumerate(S)]
free = [i for i, (o, _) in enumerate(state) if o is False]; miss = []
order = sorted(free, key=lambda i: (abs(S[i]["t0"] - plan["D"]) > 1e-3, S[i]["kind"] != "end", i != 0, i))   # drop, ending and first second choose first
taken = {i: S[i] for i in range(len(S)) if i not in free}

def options(i):
    s0 = S[i]; L = s0["t1"] - s0["t0"]; near = [taken[j] for j in (i - 1, i + 1) if j in taken]; big = s0["kind"] == "end" or abs(s0["t0"] - plan["D"]) < 1e-3; out = []
    used = [t["moment"] for t in taken.values()]; busy = [(t["src"],) + span(t) for t in taken.values()]
    clash = lambda src, a, b: any(src == q and min(b, d) - max(a, c) > 0.01 for q, c, d in busy)
    for k, g in store["good"].items():
        g_span = span(g)[1] - span(g)[0]; sp = min(g["speed"], g_span / L)
        if g["phase"] != s0["phase"] or sp < 0.36 or used.count(g["moment"]) >= 2 or any(n["moment"] == g["moment"] for n in near) or clash(g["src"], g["ss"], g["ss"] + L * sp): continue
        n = copy.deepcopy(s0); n.update({f: copy.deepcopy(g[f]) for f in ("moment", "src", "path", "ss", "box", "focus", "mode", "hue", "ramp", "src_w", "src_h", "src_fps") if f in g}); n.update({f: g[f] for f in ("rush", "glow", "rim", "particles") if f in g}); n["speed"] = sp if abs(sp - g["speed"]) > 1e-6 else g["speed"]
        h = height(n)   # another length shows another part of the moment: measure again
        if h is None or h < LO or (h > HI and s0["kind"] != "end"): continue
        sc = M.get(g["moment"], {}).get("score", 3); out.append((100 + 10 * sc - 40 * used.count(g["moment"]) - 15 * sum(x["src"] == g["src"] for x in near) - 8 * sum(x["hue"] == g["hue"] and x["mode"] == g["mode"] for x in near), n, "approved before"))
    for m in M.values():
        if not m.get("box") or m.get("iso", 0) < (0.75 if big else 0.5) or m["score"] < (4 if big else 3) or m["id"] in store["ban"] or m.get("blocked") or used.count(m["id"]) >= 2 or any(n["moment"] == m["id"] for n in near): continue
        if big and main_ and main_ not in m.get("who", "").lower(): continue
        end = min(m["t1"], foot[m["src"]]["duration"] - 0.05)
        for sp in sorted({min(s0["speed"], 0.65), 0.5, 0.42, 0.36}, reverse=True):
            x = m["t0"]; hit = False
            while x + L * sp <= end + 0.02:
                if not clash(m["src"], x, x + L * sp) and P.bad_share(m["src"], x, x + L * sp) <= 0.05:
                    for fill in ((0.86, 0.74) if s0["kind"] == "end" else (0.78, 0.70) if big else (0.66, 0.56) if s0["phase"] == "A" else (0.74, 0.62)):
                        n = copy.deepcopy(s0); n.update(moment=m["id"], src=m["src"], ss=round(x, 3), speed=sp); frame(n, m, fill); h = height(n)
                        if not LO <= h <= HI: continue
                        if any(b["src"] == n["src"] and min(b["b"], span(n)[1]) - max(b["a"], x) > 0.5 * min(b["b"] - b["a"], L * sp) and b["h"] is not None and abs(b["h"] - h) < 0.12 for b in store["bad"].values()): continue
                        if n["phase"] != "A":
                            n["hue"] = hue_for(m, n, [q["hue"] for q in near]) if not big else n["hue"]; n["mode"] = "solid" if n["mode"] == "natural" else n["mode"]; n["rush"] = 0.0
                            if n["mode"] == "solid": n["rim"] = n["hue"]
                        out.append((10 * m["score"] + 15 * m["iso"] - 40 * used.count(m["id"]) - 15 * sum(q["src"] == m["src"] for q in near) + 20 * (sp - 0.36), n, "new stretch")); hit = True
                x += 0.12
            if hit: break
    return sorted(out, key=lambda o: -o[0])

for i in order:
    for sc, n, how in options(i):
        q = fit(n)
        if q < 0.55: store["bad"]["fit" + key(n)] = dict(src=n["src"], a=span(n)[0], b=span(n)[1], h=height(n), why="cut-out broken %.2f" % q); continue
        taken[i] = n; print("%5.2f s  %s (%s)  ->  %s from %.2f s, %s, cut-out %.2f" % (S[i]["t0"], S[i]["moment"], state[i][1][:70], n["moment"], n["ss"], how, q)); break
    else: miss.append(i)
jdump(store, W("good_shots.json"))
if miss:
    need = sum(S[i]["t1"] - S[i]["t0"] for i in miss)
    write_result("keep_good", False, ["%d shots stay as they are" % sum(o is True for o, _ in state), "%d rejected shots have NO good replacement: %s" % (len(miss), ", ".join("%.2f s" % S[i]["t0"] for i in miss)), "nothing was changed, plan.json is the old one"],
                 "MORE FOOTAGE: at least %d new moments of 0.6 s or longer (%.1f s of edit) in which the character stands big in front of the camera, face or a real hit visible, in input/. First copy work/plan.json to another name. Mark the new moments in work/review.json with a tight box, run auto.py once (RUN.py edit go --new-plan) until it stops for the close-up check, then keep_good.py --learn <the copy>: the approved shots come back. Do not fill up with weak ones" % (2 * len(miss), need)); sys.exit(4)
if free or made:
    shutil.copy2(W("plan.json"), W("plan_before_repair.json")); plan["shots"] = [taken[i] for i in range(len(S))]
    ghosts = [dict(id=s["moment"], src=s["src"], t0=span(s)[0], t1=span(s)[1], score=3.0, box=s["box"], iso=fit(s), who=main_, role="third") for s in plan["shots"] if s["moment"] not in M]
    ok_, lines, _ = P.score(plan, dict(hero=moments["hero"] + ghosts, action=moments["action"])); plan["floor_lines"] = lines; jdump(plan, W("plan.json")); print("\n".join(l for l in lines if not l.startswith("OK")))
pend = [s for s in plan["shots"] if verdict(s)[0] is None]
if pend:
    if any(key(s) not in idx for s in pend) or not any(f.startswith("shots_") and f.endswith(".jpg") for f in os.listdir(review.RDIR)): review.build_shots(cfg)
    write_result("keep_good", False, ["%d shots kept, %d replaced or new" % (len(plan["shots"]) - len(pend), len(pend))] + ["%s at %.2f s: %s" % (key(s), s["t0"], verdict(s)[1]) for s in pend],
                 "AI ACTION: open EVERY work/review/shots_*.jpg, add these ids to work/shots.json (keep the old entries), then run keep_good.py again. Not auto.py"); sys.exit(3)
py = lambda *a: subprocess.run([sys.executable] + list(a), cwd=E).returncode
known = [dict(id=s["moment"], src=s["src"], t0=span(s)[0], t1=span(s)[1], score=3.0, box=s["box"], iso=fit(s), who="", role="third") for s in plan["shots"] if s["moment"] not in M]   # approved in an older version, the moment is no longer on the list
ok_, lines, _ = P.score(plan, dict(hero=moments["hero"] + known, action=moments["action"])); plan["floor_lines"] = lines
if not ok_:   # every shot is approved, but the edit as a whole is still too thin: no render
    write_result("keep_good", False, lines, "every shot is approved, but the edit is still below a floor. Get more footage for it, then keep_good.py --learn <a copy of this plan.json>. Do not lower the floor"); sys.exit(4)
sig = sha256(W("plan.json")); done = jload(W("done.json"), {}); out = os.path.join(OUT, "edit.mp4")
if done.get("render") != sig or not os.path.exists(out):
    if py("scripts/render.py", "--preview") or py("scripts/render.py", "--name", "edit"): sys.exit("render failed, see above")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", out, "-vf", "scale=1440:-2:flags=lanczos", "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-c:a", "copy", "-movflags", "+faststart", os.path.join(OUT, "edit_1440.mp4")], check=True); done["render"] = sig; jdump(done, W("done.json"))
if py("scripts/qa.py", "out/edit.mp4"): sys.exit(1)
if not review.check_final(cfg): sys.exit(3)
print("REPAIR DONE: out/edit.mp4 with sound. Put it beside his best edit and write down where that one is still better")
