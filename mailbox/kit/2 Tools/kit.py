#!/usr/bin/env python3
"""kit.py - keeps the Channel Kit whole. Needs only Python 3.9 or newer, no extra packages. Works on Windows, Mac and Linux.

  python kit.py check                       is anything missing, changed or broken?
  python kit.py save "what changed"         log it, update the list of files, make a dated zip in Backups
  python kit.py new <lane> "<name>"         start a video (lanes: shoebilly, ashen, long, meowzzz)
  python kit.py job "<job folder or name>"  look at the files of a video and name the next step
  python kit.py jobs                        all videos and where they stand
  python kit.py moveoff                     zip everything and print the text for the next AI

It never deletes anything and never goes online.
It checks files, not people: it cannot know who wrote a review or a yes. Whoever posts must have read the owner's yes himself."""
import datetime, hashlib, json, math, os, py_compile, re, subprocess, sys, tempfile, zipfile
from pathlib import Path
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")
KIT = Path(__file__).resolve().parent.parent
MAN = KIT / "2 Tools" / "MANIFEST.json"
SKIP_TOP = {"Backups"}
NO_ZIP = {".mp4"}   # finished films in "7 Videos" are not listed or zipped: get_videos.py checks them and brings them back
SKIP_NAME = {"__pycache__", ".git", ".DS_Store", "Thumbs.db", "desktop.ini", "venv", "venv_tts", "node_modules"}
MUST = ["START HERE.txt", "AI START HERE.md", "LOG.md", "1 Rules/00 Rules for every video.md", "1 Rules/01 ShoeBilly Shorts.md", "1 Rules/02 Ashen Shorts.md",
        "1 Rules/03 Ashen long Minecraft videos.md", "1 Rules/04 Meowzzz edits.md", "1 Rules/05 Voice words and humor.md", "1 Rules/06 Pixels sound and export.md",
        "1 Rules/07 What we know and how sure.md", "1 Rules/08 Owner orders.md", "1 Rules/09 Never do this.md", "1 Rules/10 Models faces light and picture.md", "1 Rules/11 The bar keeps rising.md", "1 Rules/12 Every part has a minimum.md", "1 Rules/13 Thumbnails and titles for long videos.md", "2 Tools/test_kit.py", "2 Tools/frame_check.py", "2 Tools/models/face_kit.py", "2 Tools/models/plug_model.py", "2 Tools/kit.py", "2 Tools/judge.py",
        "2 Tools/localize.py", "2 Tools/check_ledger.py", "2 Tools/get_videos.py", "3 Engines/READ ME.md", "4 State/NOW.md", "4 State/RESULTS.csv", "4 State/LESSONS.md"]
SECRET = re.compile(r"(ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{30,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
BANNED = [r"^\s*(well|you see)\b", r"\bthat('s| is) why\b.*$", r"\b(honestly|crazy|insane|secret|you won't believe|nobody knows|literally|mind.?blowing)\b", r"\b(subscribe|follow|like and|next time|stay tuned)\b"]

def files():
    films = read(KIT / "7 Videos" / "films on github.csv")
    for root, dirs, names in os.walk(KIT):
        rel = Path(root).relative_to(KIT)
        dirs[:] = sorted(d for d in dirs if d not in SKIP_NAME and not (rel == Path(".") and d in SKIP_TOP))
        for n in sorted(names):
            if n in SKIP_NAME or n.endswith(".pyc"): continue
            p = Path(root) / n
            if p.suffix.lower() in NO_ZIP and rel == Path("7 Videos") and n in films: continue
            if p != MAN: yield p
def key(p): return p.relative_to(KIT).as_posix()
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def read(p):
    try: return Path(p).read_text(encoding="utf-8", errors="replace")
    except OSError: return ""

ENGINE = ["3 Engines/Shorts engine/export_v2/shorts_export/setup.py", "3 Engines/Shorts engine/export_v2/fox_kit/README.md", "3 Engines/Meowzzz engine/UNSTABLE_SMP_EDIT_ENGINE_ALL_IN_ONE.txt",
          "6 History/Guides/08_OWNER_ORDERS.md"]
def load_manifest():
    try: return json.loads(read(MAN) or "{}")
    except ValueError: return {"broken": True}

def problems():
    bad = [f"MISSING: {m}" for m in MUST if not (KIT / m).is_file()]
    for root, dirs, names in os.walk(KIT, followlinks=False):
        for name in dirs + names:
            p = Path(root) / name
            if p.is_symlink(): bad.append(f"UNSAFE LINK: {key(p)}")
    if bad: return bad
    for p in files():
        if p.suffix == ".py" and "2 Tools" in p.parts:
            with tempfile.TemporaryDirectory() as t:
                try: py_compile.compile(str(p), cfile=str(Path(t) / "x.pyc"), doraise=True)
                except py_compile.PyCompileError as e: bad.append(f"BROKEN TOOL: {key(p)}: {str(e).splitlines()[-1]}")
        if p.suffix.lower() in {".md", ".txt", ".json", ".csv", ".py", ".tsv"} and p.stat().st_size < 3_000_000 and SECRET.search(read(p)): bad.append(f"LOOKS LIKE A KEY OR PASSWORD: {key(p)}")
    return bad

def compare():
    old = load_manifest().get("files", {}); now, changed, new = {}, [], []
    for p in files():
        if p.is_symlink(): continue
        k = key(p); now[k] = [p.stat().st_size, sha(p)]
        if k not in old: new.append(k)
        elif old[k] != now[k]: changed.append(k)
    return old, now, changed, new, [k for k in old if k not in now]

def engine_gaps():
    # Inventory is NOT runtime acceptance. Reject missing/trivial placeholders;
    # a real engine still needs its own smoke test.
    gaps = []
    for e in ENGINE:
        p = KIT / e
        if not p.is_file() or p.is_symlink() or p.stat().st_size < 128:
            gaps.append(e)
    return gaps

def check():
    """exit codes: 0 = complete and saved, 1 = broken, 2 = rules and tools only (engines missing), 3 = fine but not saved yet"""
    bad = problems(); old, now, changed, new, lost = compare(); half = engine_gaps()
    if load_manifest().get("broken"): bad.append("The list of files (MANIFEST.json) cannot be read. Restore it from the newest backup")
    bad += [f"LOST since the last save: {k}" for k in lost]
    for title, L in (("changed since the last save", changed), ("new since the last save", new if old else [])):
        if L:
            print(f"{len(L)} {title}:"); [print("   ", k) for k in L[:15]]
            if len(L) > 15: print(f"    ... and {len(L) - 15} more")
    b = sorted((KIT / "Backups").glob("Channel Kit *.zip"), key=lambda p: p.stat().st_mtime) if (KIT / "Backups").is_dir() else []
    if b:
        days = (datetime.datetime.now().timestamp() - b[-1].stat().st_mtime) / 86400
        print(f"Newest backup: {b[-1].name}" + (f" ({days:.0f} days old: save again)" if days > 7 else ""))
    else: print("No backup in this folder yet.")
    print(f"{len(now)} files, {sum(v[0] for v in now.values()) / 1e6:.0f} MB")
    for x in bad: print("  !!", x)
    if bad: print(f"KIT HAS {len(bad)} PROBLEM(S)"); return 1
    if half:
        print("RULES AND TOOLS ONLY. This is not the full kit, it cannot make a video. Missing:"); [print("   ", e) for e in half]; return 2
    if changed or new or not old: print('NOT SAVED YET. Everything is here. Finish with: kit.py save "what changed"'); return 3
    if not b:
        print('NOT SAVED HERE YET. Everything is here and unchanged, only this folder has no backup. Double click "Save the kit" or: kit.py save "first copy on this computer"'); return 3
    try:
        with zipfile.ZipFile(b[-1]) as f:
            if f.read("Channel Kit/2 Tools/MANIFEST.json") != MAN.read_bytes():
                print("BACKUP MANIFEST MISMATCH"); return 3
    except (OSError, KeyError, zipfile.BadZipFile):
        print("BACKUP UNREADABLE"); return 3
    print("KIT OK. Every file is here, unchanged and in the newest backup. (That an engine RUNS is a separate test, see 3 Engines)"); return 0

def save(why, gone=False):
    if len(why.split()) < 3: sys.exit('Say what changed in at least three words: kit.py save "plug Short finished and posted"')
    bad = problems(); old, now, changed, new, lost = compare()
    bad += ["ENGINE FILE IS GONE OR EMPTY (--gone never covers an engine, take it from a backup): " + e for e in engine_gaps() if e in old]
    if bad: [print("  !!", x) for x in bad]; sys.exit("NOT SAVED. Fix these first.")
    if lost and not gone:
        print(f"{len(lost)} file(s) from the last save are gone:"); [print("   ", k) for k in lost[:20]]
        sys.exit('NOT SAVED. Bring them back from the newest backup. If the owner really wanted them gone: kit.py save --gone "why"')
    stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M"); log = KIT / "LOG.md"; head, _, rest = read(log).partition("\n---\n")
    text = f"{head}\n---\n- {stamp}: {why}" + (f" (gone on purpose: {', '.join(lost)})" if lost else "") + f"\n{rest}"
    raw = text.encode("utf-8"); now["LOG.md"] = [len(raw), hashlib.sha256(raw).hexdigest()]
    man = json.dumps({"saved": stamp, "files": now}, indent=0).encode("utf-8")
    d = KIT / "Backups"; d.mkdir(exist_ok=True); base = f"Channel Kit {stamp.replace(':', '')}"; z = d / f"{base}.zip"; n = 2
    while z.exists(): z = d / f"{base} {n}.zip"; n += 1
    part = z.with_suffix(".part")
    try:                                                   # nothing in the kit changes until the new zip is written, opened and compared
        with zipfile.ZipFile(part, "w", zipfile.ZIP_DEFLATED, allowZip64=True) as f:
            for k in now:
                if k == "LOG.md": f.writestr("Channel Kit/LOG.md", raw); continue
                f.write(KIT / k, "Channel Kit/" + k, zipfile.ZIP_STORED if Path(k).suffix.lower() in {".mp4", ".zip", ".mp3", ".png", ".jpg", ".ogg", ".jpeg"} else zipfile.ZIP_DEFLATED)
            f.writestr("Channel Kit/2 Tools/MANIFEST.json", man)
        with zipfile.ZipFile(part) as f:
            for k, (size, h) in now.items():
                x = hashlib.sha256()
                with f.open("Channel Kit/" + k) as q:
                    for c in iter(lambda: q.read(1 << 20), b""): x.update(c)
                if x.hexdigest() != h: raise OSError(f"{k} is different inside the zip")
        # Stage all bytes before exposing the ZIP; save prior bytes and restore
        # if a later rename fails. This is rollback, not multi-file atomicity.
        tmp = KIT / "2 Tools" / "MANIFEST.new"
        ltmp = KIT / "LOG.new"
        previous_log = log.read_bytes()
        previous_man = MAN.read_bytes() if MAN.exists() else None
        tmp.write_bytes(man); ltmp.write_bytes(raw)
        renamed_log = renamed_man = False
        try:
            ltmp.replace(log); renamed_log = True
            tmp.replace(MAN); renamed_man = True
            part.replace(z)
        except OSError:
            if renamed_log:
                ltmp.write_bytes(previous_log); ltmp.replace(log)
            if renamed_man:
                if previous_man is None: MAN.unlink()
                else: tmp.write_bytes(previous_man); tmp.replace(MAN)
            raise
    except (OSError, zipfile.BadZipFile, KeyError) as e:
        for own in (part, KIT / "2 Tools" / "MANIFEST.new", KIT / "LOG.new"):
            try: own.unlink(missing_ok=True)
            except OSError: pass
        sys.exit(f"NOT SAVED: {e}. Recheck live manifest against the previous backup.")
    total = sum(p.stat().st_size for p in d.glob("*.zip")) / 1e9
    print(f"SAVED. {z.name}, {z.stat().st_size / 1e6:.0f} MB. Every file inside was read back and compared. All backups: {total:.1f} GB")
    if total > 20: print("The Backups folder is over 20 GB. Ask the owner which old zips may go. Do not delete them yourself.")

# ------------------------------------------------------------------ jobs
LANES = {"shoebilly": "ShoeBilly", "ashen": "Ashen", "long": "Ashen long", "meowzzz": "Meowzzz"}
def new(lane, name):
    lane = lane.lower()
    if lane not in LANES: sys.exit("Lanes: " + ", ".join(LANES))
    safe = re.sub(r"[^\w .-]", "", name, flags=re.U).strip() or sys.exit("Give it a name with letters.")
    d = KIT / "5 Jobs" / f"{datetime.date.today()} {LANES[lane]} - {safe}"
    siblings = d.parent.glob("*") if d.parent.exists() else []
    if d.exists() or any(x.name.rstrip(" .").casefold() == d.name.rstrip(" .").casefold() for x in siblings):
        sys.exit(f"Already there (portable name): {d.name}")
    d.mkdir(parents=True); w = lambda n, t: (d / n).write_text(t, encoding="utf-8")
    w("job.json", json.dumps({"lane": lane, "name": name, "started": str(datetime.date.today())}, indent=1))
    w("1 facts.md", f"# Facts: {name}\nOne line per claim. Two links each, one of them an original record. If sources disagree, write how.\n\n| Claim | Link 1 | Link 2 | Checked on |\n|---|---|---|---|\n")
    w("2 script.txt", "")
    w("3 decisions.md", "# Decisions\n| What | Options (3 real ones) | Pick | Best case against it | What number would prove it wrong |\n|---|---|---|---|---|\n")
    w("NOTES.md", "# Notes\nJoke (which machine, which line):\nWhat happens in the first frame:\nWhat happens at second 3 to 7:\nThe one thing being tested:\n")
    print(f"Started: 5 Jobs/{d.name}"); job(str(d))

def find_job(s):
    p = Path(s)
    if p.is_dir() and (p / "job.json").is_file():
        root = (KIT / "5 Jobs").resolve(); resolved = p.resolve()
        if resolved.parent != root: sys.exit("Job must be inside 5 Jobs.")
        return resolved
    m = [d for d in (KIT / "5 Jobs").iterdir() if d.is_dir() and s.lower() in d.name.lower() and (d / "job.json").is_file()]
    if len(m) == 1: return m[0]
    sys.exit("No such job." if not m else "Which one? " + " | ".join(d.name for d in m))
def pick(d, *pats): return sorted((x for p in pats for x in d.glob(p) if x.stat().st_size > 0), key=lambda x: x.stat().st_mtime)
def code(*ps):
    h = hashlib.sha256()
    for p in ps: h.update(sha(p).encode())
    return h.hexdigest()[:10]
NO = re.compile(r"\b(no|not|don'?t|do not|never|stop|wait|later|cancel|nope)\b", re.I)
def probe(p):
    """what is really inside a media file. None = ffprobe is not installed, {} = not a media file"""
    try: r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration:stream=codec_type,width,height,r_frame_rate", "-of", "json", str(p)], capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired): return None
    try: j = json.loads(r.stdout or "{}"); st = j.get("streams", [])
    except ValueError: return {}
    v = next((x for x in st if x.get("codec_type") == "video"), {})
    try: sec = float(j.get("format", {}).get("duration", 0))
    except (TypeError, ValueError): sec = 0.0
    try:
        a,b = v.get("r_frame_rate","0/1").split("/"); fps = int(a)/int(b)
    except (ValueError, ZeroDivisionError): fps = 0
    return {"video": bool(v), "audio": any(x.get("codec_type") == "audio" for x in st), "w": v.get("width", 0), "h": v.get("height", 0), "sec": sec, "fps":fps} if st else {}
def real(p, kind, short=False):
    """(is it what it says it is, words)"""
    i = probe(p)
    if i is None: return False, f"{p.name}: install ffmpeg first, a file name proves nothing"
    if not i: return False, f"{p.name} is not a real media file"
    if kind == "voice": return i["audio"] and i["sec"] > 2, f"{p.name}, {i['sec']:.1f} s"
    if kind == "sheet": return i["video"] and i["w"] >= 600, f"{p.name}, {i['w']}x{i['h']}"
    ok = i["video"] and i["audio"] and i["sec"] > 5
    if short: ok = ok and i["w"] >= 1080 and abs(i["h"] / max(i["w"], 1) - 16 / 9) < .02 and abs(i["fps"] - 60) < .1 and 12 <= i["sec"] <= 35   # house limits
    return ok, f"{p.name}, {i['w']}x{i['h']}, {i['fps']:.3f} fps, {i['sec']:.1f} s"
def raw_media(path):
    """Independent local decode of every frame and PCM. No publishing or network."""
    cmd = ["ffmpeg","-hide_banner","-nostats","-xerror","-i",str(path),
           "-vf","blackframe=amount=98:threshold=20,freezedetect=n=0.003:d=0.6",
           "-af","ebur128=peak=true,silencedetect=n=-40dB:d=0.25","-f","null","-"]
    try:
        r=subprocess.run(cmd,capture_output=True,text=True,timeout=180)
    except (OSError,subprocess.TimeoutExpired) as e: return {"valid":False,"error":str(e)}
    log=r.stderr; summary=log[log.rfind("Summary:"):]
    def number(pat):
        m=re.search(pat,summary)
        return float(m.group(1)) if m else None
    I=number(r"I:\s+(-?[\d.]+) LUFS")
    tp=number(r"Peak:\s+(-?[\d.]+) dBFS")
    black=len(re.findall(r"\bpblack:",log))
    frozen=len(re.findall(r"\bfreeze_start:",log))
    return {"valid":r.returncode==0,"lufs":I,"true_peak_db":tp,"black":black,"frozen":frozen}
def site(u):
    q = u.lower().split(":")[0].split("."); return ".".join(q[-3:] if len(q) > 2 and len(q[-2]) <= 3 and len(q[-1]) == 2 else q[-2:])
NEED = ["G0", "G1", "G2", "G3", "G4a", "G4b", "G9a", "G9b", "G10 loudness", "G10 peak", "G15"]

def steps(d):
    """list of (step, state, words). state: True, False or "!" = a fault the owner accepted. Looks only at files."""
    lane = json.loads(read(d / "job.json"))["lane"]; short = lane in ("shoebilly", "ashen"); S = []; notes = read(d / "NOTES.md"); script = d / "2 script.txt"
    if lane != "meowzzz":
        rows = [r for r in read(d / "1 facts.md").splitlines() if r.count("|") >= 4 and "http" in r]
        thin = [r for r in rows if len({site(x) for x in re.findall(r"https?://([^/\s|)]+)", r) if "example" not in x and not x.endswith((".invalid", ".test"))}) < 2 or not re.search(r"\b20\d{2}-\d{2}-\d{2}\b",r)]
        S.append(("facts", bool(rows) and not thin, f"{len(rows)} claims" + (f", {len(thin)} without two different sources" if thin else ", each with two sites (open them yourself)") if rows else "no claim with links in '1 facts.md'"))
        t = read(script).strip(); L = [x.strip() for x in re.split(r"(?<=[.!?])\s+|\n+", t) if x.strip()]; n = len(t.split()); why = []
        if not t: why.append("'2 script.txt' is empty")
        elif short:
            c = [len(x.split()) for x in L]
            if c[0] > 8: why.append(f"first sentence has {c[0]} words, limit 8")
            if not 35 <= n <= 80: why.append(f"{n} words, a Short needs 35 to 80")
            if any(x > 12 for x in c): why.append("sentence exceeds 12 words")
            if len(L) > 1 and re.search(BANNED[0], L[1], re.I): why.append("second sentence starts with Well / You see")
            if re.search(BANNED[1], L[-1], re.I): why.append("last sentence is 'that is why...'")
            if any(x.endswith("?") for x in L[1:]): why.append("only the first sentence may be a question")
            for b in BANNED[2:]:
                m = re.search(b, t, re.I)
                if m: why.append(f"banned word: {m.group(0)}")
            if len(L) > 7 and max(c) - min(c) < 4: why.append("all sentences have the same length, it will sound like a list")
        S.append(("script", not why, "; ".join(why) or f"{n} words, {len(L)} sentences"))
        joke = re.search(r"Joke[^\n:]*:[ \t]*(\S[^\n]{7,})", notes); S.append(("joke named", bool(joke), joke.group(1)[:80] if joke else "write the joke in NOTES.md"))
        v = pick(d, "voice*.wav", "voice*.mp3")
        if not v: S.append(("voice", False, "save the finished voice as 'voice.wav'"))
        else:
            ok, w = real(v[-1], "voice")
            if ok and v[-1].stat().st_mtime < script.stat().st_mtime - 2: ok, w = False, f"{v[-1].name} is older than the script, make it again"
            S.append(("voice", ok, w))
    s = pick(d, "stills*.jpg", "stills*.png"); c = None
    if not s: S.append(("still sheet", False, "save the sheet as 'stills.jpg', 6 or more moments, no captions"))
    else: ok, w = real(s[-1], "sheet"); S.append(("still sheet", ok, w)); c = code(s[-1], *([script] if script.is_file() else []))
    r = read(d / "REVIEW stills.md"); ok = bool(c) and bool(re.search(rf"^\s*APPROVED\s+{c}\b", r, re.M))
    S.append(("stills approved", ok, f"for exactly this sheet and script ({c})" if ok else f"the reviewer (not the maker) writes the faults in 'REVIEW stills.md' and, when it is good, the line: APPROVED {c or '<code>'}" + (". An older approval does not count, the sheet or script changed" if re.search(r"^\s*APPROVED", r, re.M) and c else "")))
    v = pick(d, "final*.mp4"); vc = None
    if not v: S.append(("video", False, "save it as 'final.mp4'"))
    else: ok, w = real(v[-1], "film", short=short); vc = code(v[-1]); S.append(("video", ok, w))
    j = pick(d, "judge*.json"); st, why = False, "run judge.py on the final and save 'judge.json'"
    if j and v:
        try: o = json.loads(read(j[-1])); o = o[-1] if isinstance(o, list) else o; g = o.get("gates") or {}
        except (ValueError, IndexError, AttributeError): o, g = {}, {}
        def gate_id(x):
            m = re.match(r"^(G\d+[ab]?)(?:\s|$)",x)
            if not m: return None
            tag=m.group(1)
            if tag=="G10":
                return "G10 loudness" if x=="G10 loudness" else "G10 peak" if x=="G10 peak" else None
            return tag
        ids=[gate_id(x) for x in g] if isinstance(g,dict) else []
        miss=[k for k in NEED if ids.count(k)!=1]
        f=[k for k,x in g.items() if x!="PASS" and not (x == "LOOK" and k.startswith("G15") and re.search(r"^\s*LOOKED G15:\s*\S+", notes, re.M))] if isinstance(g,dict) else ["malformed gates"]
        must_metrics = ("seconds","width","height","fps","lufs","true_peak_db","first_change_s","hook_words","hook_end_s","words_per_s","max_pause_s","longest_still_s","black_share","tail_s")
        metrics_ok=all(isinstance(o.get(k),(int,float)) and not isinstance(o.get(k),bool) and math.isfinite(o[k]) for k in must_metrics)
        physical=probe(v[-1])
        receipt_ok=metrics_ok and physical and abs(o["seconds"]-physical["sec"])<.03 and o["width"]==physical["w"] and o["height"]==physical["h"] and abs(o["fps"]-physical["fps"])<.001
        if not o: why = "judge.json cannot be read"
        elif o.get("video_sha256") != sha(v[-1]): why = "judge.json belongs to another file, measure this final"
        elif miss: why = "judge.json is incomplete: " + ", ".join(miss)
        elif not receipt_ok: why = "missing or inconsistent actual measurement fields"
        elif not short: st, why = True, "measurement receipt present; lane-specific checks required"
        elif any(x == "NA" for x in g.values()): why = "not measured: " + ", ".join(k for k, x in g.items() if x == "NA") + ". Nobody can accept a number that does not exist"
        elif not f:
            q=raw_media(v[-1])
            consistent=q.get("valid") and q.get("black")==0 and q.get("frozen")==0 and q.get("lufs") is not None and q.get("true_peak_db") is not None and -17<=q["lufs"]<=-15 and q["true_peak_db"]<=-1.0 and abs(q["lufs"]-o["lufs"])<=.3 and abs(q["true_peak_db"]-o["true_peak_db"])<=.3
            st=bool(consistent)
            why=("independent byte decode and audio ranges PASS; speech and eyes still need independent check" if st else "independent raw media failed: "+str(q))
        else:
            w = {m.group(1): m.group(2) for m in re.finditer(r"^\s*OWNER ACCEPTS (G\d+[ab]?):\s*(.{4,})", notes, re.M) if not NO.search(m.group(2))}
            left = [x for x in f if x.split()[0] not in w or x.split()[0] in ("G0", "G9a", "G9b", "G10")]
            st = "!" if not left else False
            why = ("FAIL " + ", ".join(left)) if left else "FAIL, accepted by the owner: " + "; ".join(f"{x.split()[0]} ({w[x.split()[0]]})" for x in f)
    S.append(("measured", st, why))
    e = read(d / "eyes.md"); G = ["G5", "G6", "G7", "G8", "G11", "G12", "G13", "G14"] if short else ["G5", "G6", "G7", "G11", "G12"]
    bound = bool(v) and bool(re.search(r"^VIDEO_SHA256:\s*"+sha(v[-1])+r"\s*$",e,re.M))
    miss = [x for x in G if not bound or not re.search(rf"^\W*{x}\W+PASS\b.{{12,}}", e, re.M)]
    S.append(("judged by eye", not miss, "all" if not miss else f"'eyes.md': first line 'VIDEO_SHA256: {sha(v[-1]) if v else '(after the final)'}', then one line per gate, for example 'G13 PASS 3.9 s the blade hits the edge, readable without text'. Missing or failed: {', '.join(miss)}"))
    L = {re.sub(r"\W+", " ", re.sub(r"\d+(?:[.:]\d+)?\s*s?\b","<time>",x)).strip().lower() for x in re.findall(r"^\s*\d+[.)]\s+(.{25,})", read(d / "red team.md"), re.M) if re.search(r"\d+[.:]\d+|\d+\s*s\b", x)}
    S.append(("red team", len(L) >= 10, f"{len(L)} different reasons with times" if len(L) >= 10 else f"'red team.md' needs 10 different numbered reasons to swipe, each a full sentence with a time (now {len(L)})"))
    y = read(d / "OWNER YES.txt").strip()
    # This is a recorded note ONLY. It cannot authorize an action or replace
    # checking the real owner message / SWITCH outside this filesystem.
    words = re.sub(rf"\b{vc}\b", "", y).strip() if vc else ""
    m = re.search(r"(?im)^OWNER SAID:\s*(.+)$", y); when = re.search(r"(?im)^WHEN AND WHERE:\s*\S.{7,}$", y)
    ok = bool(vc) and vc in y and bool(m) and bool(re.search(r"\b(yes|yep|yeah|ok|okay|sure|post|upload|go|switch)\b", m.group(1), re.I)) and bool(when) and not NO.search(words)
    S.append(("owner's yes", ok, "written down for exactly this video. A file is a note, not proof: the maker must have read the yes himself" if ok else f"'OWNER YES.txt' needs three lines: 'OWNER SAID: (his exact words)', 'WHEN AND WHERE: (date, time, chat)', 'VIDEO: {vc or '(code after the final)'}'. Words like no, wait, not = no yes"))
    try: p = json.loads(read(d / "posted.json") or "{}")
    except ValueError: p = {}
    p = p if isinstance(p, dict) else {}
    try: dt=datetime.datetime.fromisoformat(str(p.get("when","")).replace("Z","+00:00")); dated=dt.tzinfo is not None
    except ValueError: dated=False
    expected="Ashen" if lane=="long" else LANES[lane]
    ok = bool(re.fullmatch(r"[A-Za-z0-9_-]{11}",str(p.get("id","")))) and p.get("channel")==expected and dated and p.get("video")==vc
    S.append(("posted", ok, f"{p.get('channel')} {p.get('id')}" if ok else f'after posting: posted.json = {{"id": "...", "channel": "...", "when": "...", "video": "{vc or "<code>"}"}}'))
    for n_ in ("3 days", "7 days"):
        r = read(d / f"result {n_}.md"); ok = bool(re.search(r"views\D{0,12}\d", r, re.I)) and bool(re.search(r"\d+(\.\d+)?\s*%", r)) and len(r) > 60
        S.append((f"result {n_}", ok, "read" if ok else f"write 'result {n_}.md': views: number, stayed: %, loss at the tested second: %"))
    return S
def job(s):
    """exit code 0 only when everything is done"""
    d = find_job(s); S = steps(d); print(f"\n{d.name}"); nxt = next(((n, m) for n, ok, m in S if not ok), None)
    for name, ok, msg in S: print(f"  [{'x' if ok is True else '!' if ok else ' '}] {name:16} {msg}")
    i = next((i for i, x in enumerate(S) if not x[1]), len(S)); late = [n for n, ok, _ in S[i:] if ok]
    if late: print(f"  Careful, done before its turn: {', '.join(late)}")
    if nxt: print(f"NEXT: {nxt[0]}. {nxt[1]}"); return 3
    print("FINISHED" + (" WITH ACCEPTED FAULTS" if any(x[1] == "!" for x in S) else "") + ". Is the lesson in '4 State/LESSONS.md' and the row in RESULTS.csv?"); return 0
def jobs():
    L = [d for d in sorted((KIT / "5 Jobs").iterdir()) if (d / "job.json").is_file()]
    for d in L:
        S = steps(d); n = next((x[0] for x in S if not x[1]), "finished"); print(f"{sum(bool(x[1]) for x in S):2}/{len(S)}  next: {n:16} {d.name}")
    print(f"{len(L)} jobs"); return 0
def moveoff():
    if check() in (1, 2): sys.exit("Fix this first.")
    save("move to another AI prepared"); z = max((KIT / "Backups").glob("Channel Kit *.zip"), key=lambda p: p.stat().st_mtime)
    print(f"""\nGive the new AI this file: {z}
and paste this:

Unzip this folder. Read "AI START HERE.md" and follow it.
Do the exam first. Change nothing and post nothing until I say SWITCH.

Turn off the old AI's scheduled jobs before you say SWITCH."""); return 0

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help", "help"): print(__doc__)
    elif a[0] == "check": sys.exit(check())
    elif a[0] == "save" and len(a) > 1: save(" ".join(x for x in a[1:] if x != "--gone"), "--gone" in a)
    elif a[0] == "new" and len(a) > 2: new(a[1], " ".join(a[2:]))
    elif a[0] == "job" and len(a) > 1: sys.exit(job(" ".join(a[1:])))
    elif a[0] == "jobs": jobs()
    elif a[0] == "moveoff": moveoff()
    else: sys.exit(__doc__)
