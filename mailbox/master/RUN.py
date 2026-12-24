#!/usr/bin/env python3
"""One door to every tool in the MASTER. Windows, Mac and Linux. Python 3.10 or newer.
  python RUN.py check                                   files whole? what can this computer do?
  python RUN.py read [minecraft|ashen|shoebilly|edit]   what you must read, what is still open
  python RUN.py read done "<file>" "<what you learned>" tick one off, in your own words
  python RUN.py minecraft setup | start | enter | film <script.py> | photo <clip> <second> <out.jpg> | cut <script.py> <out.mp4> | fresh | stop
  python RUN.py tuffest setup "<raw recording>" | part <from> <to> | render [workers] | stills <second> ...
  python RUN.py ashen setup | cycle <name> <step>       Ashen Shorts
  python RUN.py shoebilly setup | cycle <name> <step>   ShoeBilly Shorts (same engine)
  python RUN.py edit setup "<footage folder>" "<songs folder>" | go [engine options]
  python RUN.py job new <shoebilly|ashen|long|meowzzz> "<name>" | job <folder> | jobs
  python RUN.py judge <video.mp4>
  python RUN.py where <part of a name>                  finds any file, also one that is stored under another name
  python RUN.py ask <word> [<word> ...]                 searches every rule, log, chat and script for lines with all these words
  python RUN.py save "<what changed>"                   new MASTER zip next to this folder
Work happens in the folder ChannelWork in your home folder (other place: set CHANNEL_WORK). This folder stays clean."""
import csv, hashlib, json, os, pathlib, platform, shutil, subprocess, sys, time, zipfile
H = pathlib.Path(__file__).resolve().parent; W = pathlib.Path(os.environ.get("CHANNEL_WORK") or pathlib.Path.home() / "ChannelWork"); K = H / "Kit"; T = H / "mailbox/tools"; PY = sys.executable
def die(t): sys.exit("STOP: " + t)
def go(*a, cwd=None, env=None): r = subprocess.run([str(x) for x in a], cwd=cwd, env={**os.environ, **(env or {})}); return r.returncode
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
GUIDE = {"minecraft": "1 ASHEN MINECRAFT VIDEO.md", "ashen": "2 ASHEN SHORT.md", "shoebilly": "3 SHOEBILLY SHORT.md", "edit": "4 MEOWZZZ EDIT.md"}
R = "Kit/1 Rules/"; S = "Kit/4 State/"
ALL = ["AI START HERE.md", "5 BETTER THAN US.md", R + "00 Rules for every video.md", R + "05 Voice words and humor.md", R + "06 Pixels sound and export.md", R + "07 What we know and how sure.md", R + "08 Owner orders.md", R + "09 Never do this.md", R + "11 The bar keeps rising.md", R + "12 Every part has a minimum.md", S + "HIS THREE ACCOUNTS.md", S + "LESSONS.md", S + "NOW.md", S + "RESULTS.csv", "Kit/LOG.md", "Chats/HIS WORDS.md"]
Z = "Kit/6 History/Zach chat relay 24 Dec/"; E5 = "Port/esc/"
LANE = {"minecraft": [GUIDE["minecraft"], "What ChatGPT learned/ashen_minecraft.md", R + "03 Ashen long Minecraft videos.md", R + "13 Thumbnails and titles for long videos.md", S + "MC_THUMBNAIL_PLAYBOOK.md", "mailbox/myth/MACE_DEEP_HANDOFF.md", "mailbox/myth/05_tuffest_edit/v6/edl.py", "mailbox/myth/05_tuffest_edit/v6/script.py", "mailbox/myth/11_film_rig/act.py", "mailbox/myth/11_film_rig/ep1.py", "mailbox/myth/11_film_rig/cut/eng.py"],
        "ashen": [GUIDE["ashen"], "What ChatGPT learned/ashen_short.md", R + "02 Ashen Shorts.md", R + "10 Models faces light and picture.md", S + "topic_queue.md", S + "word_sheets.md", S + "script_packs.md", S + "OPENINGS THAT WORK.md", "Kit/3 Engines/READ ME.md", Z + "20_DECISIONS_AND_REASONS.md", Z + "21_GOING_FURTHER.md"],
        "shoebilly": [GUIDE["shoebilly"], "What ChatGPT learned/shoebilly_short.md", R + "01 ShoeBilly Shorts.md", R + "10 Models faces light and picture.md", S + "topic_queue.md", S + "OPENINGS THAT WORK.md", "Kit/3 Engines/READ ME.md", "Kit/3 Engines/New film maker/READ ME.md", Z + "20_DECISIONS_AND_REASONS.md", Z + "21_GOING_FURTHER.md"],
        "edit": [GUIDE["edit"], "What ChatGPT learned/meowzzz_edit.md", R + "04 Meowzzz edits.md"]}
def rlog(): p = W / "read_log.json"; return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else {}
def open_files(l):
    d = rlog(); gone = [f for f in ALL + LANE[l] if not (H / f).is_file()]
    if gone: die("this MASTER is not complete, these files must be read and are missing: " + ", ".join(gone))
    return [f for f in ALL + LANE[l] if d.get(f, {}).get("sha") != sha(H / f)]
def read(a):
    W.mkdir(parents=True, exist_ok=True)
    if a[:1] == ["done"]:
        if len(a) != 3 or len(a[2].split()) < 8: die('say what you learned, 8 words or more: read done "<file>" "<what>"')
        if not (H / a[1]).is_file(): die("no such file: " + a[1])
        d = rlog(); d[a[1]] = dict(sha=sha(H / a[1]), learned=a[2], when=time.strftime("%Y-%m-%d %H:%M")); (W / "read_log.json").write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8"); print("ticked:", a[1]); return
    for l in ([a[0]] if a else LANE):
        if l not in LANE: die("minecraft, ashen, shoebilly or edit")
        o = open_files(l); print(f"\n{l}: {len(o)} still to read"); [print("   ", f) for f in o]
    print("\nA file that was changed since you read it is open again. Open each one completely, then tick it off.")
def gate(lane):
    if os.environ.get("TOOL_TEST") == "1": print("TOOL TEST: reading was skipped. What comes out may never be shown to the owner"); return
    o = open_files(lane)
    if o: die(f"read first, {len(o)} files are open. python RUN.py read {lane}")
def check():
    bad = n = ch = 0; L = H / "MASTER_LIST.csv"
    if L.is_file():
        for r in csv.DictReader(open(L, encoding="utf-8")):
            p = H / r["file"]; n += 1
            if not p.is_file(): bad += 1; print("  MISSING", r["file"])
            elif p.stat().st_size != int(r["bytes"]) or sha(p) != r["sha256"]: ch += 1; print("  CHANGED", r["file"])
        print(f"{n} files in the list, {bad} missing, {ch} changed", "" if not ch else "(your own work since the last save is normal, anything else is damage)")
    else: bad = 1; print("NOT OK: MASTER_LIST.csv is missing, nothing can be checked")
    v = lambda c: (subprocess.run(c, capture_output=True, text=True, shell=False).stdout or "").splitlines()[:1] if shutil.which(c[0]) else None
    print("\nTHIS COMPUTER:", platform.system(), platform.release(), "|", os.cpu_count(), "cores | Python", platform.python_version()); f = shutil.disk_usage(pathlib.Path.home()).free / 2**30; print(f"  free space {f:.0f} GB", "" if f > 20 else "  (Shorts need about 20)")
    for c, why in ((["ffmpeg", "-version"], "needed for everything"), (["java", "-version"], "Minecraft. His launcher's own Java 21 is found by rig.py on Windows"), (["git", "--version"], "only to fetch news from GitHub")): print("  " + c[0].ljust(8), "ok" if shutil.which(c[0]) else "NOT FOUND", " ", why)
    for m, why in (("numpy", "all"), ("cv2", "Minecraft cut, Tuffest, edits. pip name: opencv-python"), ("PIL", "pip name: pillow"), ("scipy", "sound"), ("soundfile", "sound")):
        try: __import__(m); s = "ok"
        except Exception: s = "NOT FOUND"
        print("  " + m.ljust(8), s, " ", why)
    if platform.system() == "Linux" and not os.environ.get("DISPLAY") and not shutil.which("Xvfb"): print("  no screen: Minecraft runs without one here (RIG_NOSCREEN is set by itself)")
    print("\nRESULT:", "OK" if not bad and not ch else "NOT OK"); return 1 if bad or ch else 0
def noscreen(): return {"RIG_NOSCREEN": "1"} if platform.system() == "Linux" and "RIG_NOSCREEN" not in os.environ and not os.environ.get("REAL_SCREEN") else {}
def main(a):
    if not a: print(__doc__); return 0
    c, a = a[0], a[1:]; mc = W / "minecraft"; tf = W / "tuffest"; sh = W / "shorts"; ed = W / "edit"; W.mkdir(parents=True, exist_ok=True)
    if c == "check": return check()
    if c == "read": read(a); return 0
    if c == "minecraft" and a:
        gate("minecraft"); rig = T / "rig.py"
        if a[0] == "setup": return go(PY, rig, "setup", H / "mailbox", mc) or go(PY, rig, "sounds", mc, H)
        if a[0] in ("start", "enter", "fresh", "stop"): return go(PY, rig, a[0], mc, *a[1:], env=noscreen())
        if a[0] in ("film", "photo", "cut", "own"): return go(PY, rig, a[0], mc, *a[1:])
    if c == "tuffest" and a:
        gate("minecraft"); t = T / "tuffest.py"
        if a[0] == "setup" and len(a) == 2: return go(PY, t, "setup", H / "mailbox", H, a[1], tf)
        if a[0] in ("part", "render", "stills"): return go(PY, t, a[0], tf, *a[1:])
    if c in ("ashen", "shoebilly") and a:
        gate(c); X = sh / "shorts_export"
        if a[0] == "setup":
            if not X.is_dir() and go(PY, K / "2 Tools/localize.py", K / "3 Engines/Shorts engine", sh): return 1
            return go(PY, "setup.py", cwd=X) or go(PY, "tools/doctor.py", cwd=X)
        if a[0] == "cycle": return go(PY, "tools/cycle.py", *a[1:], cwd=X)
    if c == "edit" and a:
        gate("edit"); E = ed / "unstable_engine"; N = "UNSTABLE_SMP_EDIT_ENGINE_ALL_IN_ONE.txt"
        if a[0] == "setup" and len(a) == 3:
            ed.mkdir(parents=True, exist_ok=True); shutil.copy2(K / "3 Engines/Meowzzz engine" / N, ed / N)
            if not (E / "scripts").is_dir():
                t = (ed / N).read_text(encoding="utf-8"); (ed / "boot.py").write_text(t.split("#<<" + "BOOTSTRAP>>")[1].split("#<</" + "BOOTSTRAP>>")[0], encoding="utf-8")
                if go(PY, "boot.py", N, "unstable_engine", cwd=ed): return 1
            for src, dst in ((a[1], "input"), (a[2], "songs")):
                (E / dst).mkdir(exist_ok=True); n = 0
                for f in pathlib.Path(src).rglob("*"):
                    if f.suffix.lower() in ((".mp4", ".mov", ".mkv", ".webm") if dst == "input" else (".mp3", ".wav", ".m4a", ".flac", ".ogg", ".opus", ".aac")): shutil.copy2(f, E / dst / f.name); n += 1
                    elif f.is_file(): print("  NOT USED:", f.name)
                print(n, "files into", dst); n or die("nothing usable in " + src)
            return go(PY, "scripts/doctor.py", cwd=E)
        if a[0] == "go": return go(PY, "scripts/auto.py", *(a[1:] or ["--watermark", "meowzzz"]), cwd=E)
    if c in ("job", "jobs"): return go(PY, K / "2 Tools/kit.py", *((["new"] + a[1:]) if a[:1] == ["new"] else [c] + a))
    if c == "where" and a:
        q = " ".join(a).lower(); D = H / "Port/ALREADY THERE.csv"; [print(p.relative_to(H).as_posix()) for p in sorted(H.rglob("*")) if p.is_file() and q in p.name.lower()]
        if D.is_file(): [print(x["left out"], " is the same as ", x["is here"]) for x in csv.DictReader(open(D, encoding="utf-8")) if q in x["left out"].lower()]
        return 0
    if c == "ask" and a:
        w = [x.lower() for x in a]; n = 0
        for p in sorted(H.rglob("*")):
            if p.suffix.lower() not in (".md", ".txt", ".csv", ".json", ".py") or not p.is_file() or p.name == "MASTER_LIST.csv": continue
            for i, l in enumerate(p.read_text(encoding="utf-8", errors="replace").splitlines(), 1):
                if all(x in l.lower() for x in w):
                    k = l.lower().find(w[0]); print(f"{p.relative_to(H).as_posix()}:{i}: {l[max(0, k - 120):k + 240].strip()}"); n += 1
                    if n >= 60: print("... more. Add a word"); return 0
        print(n, "lines"); return 0
    if c == "judge" and a: return go(PY, K / "2 Tools/judge.py", *a)
    if c == "save" and a:
        with open(K / "LOG.md", "a", encoding="utf-8") as f: f.write(f"\n- {time.strftime('%Y-%m-%d %H:%M')} {a[0]}\n")
        return save(H, H.parent / f"MASTER {time.strftime('%Y-%m-%d %H%M')}.zip")
    print(__doc__); return 1
STORE = {".mp4", ".mp3", ".jpg", ".jpeg", ".png", ".ogg", ".zip", ".npz", ".jar", ".webp", ".m4a", ".mkv", ".mov"}
def save(root, out):
    F = sorted(p for p in root.rglob("*") if p.is_file() and "__pycache__" not in p.parts and p.name not in ("MASTER_LIST.csv", "read_log.json") and not p.relative_to(root).as_posix().startswith("Kit/Backups/"))
    with open(root / "MASTER_LIST.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f); w.writerow(["file", "bytes", "sha256"]); [w.writerow([p.relative_to(root).as_posix(), p.stat().st_size, sha(p)]) for p in F]
    tmp = out.with_suffix(".part")
    with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for p in F + [root / "MASTER_LIST.csv"]: z.write(p, "MASTER/" + p.relative_to(root).as_posix(), zipfile.ZIP_STORED if p.suffix.lower() in STORE else zipfile.ZIP_DEFLATED)
    if zipfile.ZipFile(tmp).testzip(): die("the zip is broken, the old one stays")
    tmp.replace(out); print("SAVED", out, f"{out.stat().st_size / 2**20:.0f} MB, {len(F)} files"); return 0
if __name__ == "__main__": sys.exit(main(sys.argv[1:]))
