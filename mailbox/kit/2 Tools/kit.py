#!/usr/bin/env python3
"""kit.py - keeps the Channel Kit whole. Needs only Python 3.9 or newer, no extra packages. Works on Windows, Mac and Linux.

  python kit.py check                       is anything missing, changed or broken?
  python kit.py save "what changed"         log it, update the list of files, make a dated zip in Backups
  python kit.py new <lane> "<name>"         start a video (lanes: shoebilly, ashen, long, meowzzz)
  python kit.py job "<job folder or name>"  look at the files of a video and name the next step
  python kit.py jobs                        all videos and where they stand
  python kit.py moveoff                     zip everything and print the text for the next AI

It never deletes anything and never goes online."""
import csv, datetime, hashlib, json, os, py_compile, re, sys, tempfile, zipfile
from pathlib import Path
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")
KIT = Path(__file__).resolve().parent.parent
MAN = KIT / "2 Tools" / "MANIFEST.json"
SKIP_TOP = {"Backups"}
NO_ZIP = {".mp4"}   # finished films in "7 Videos" are not listed or zipped: get_videos.py checks them and brings them back
SKIP_NAME = {"__pycache__", ".git", ".DS_Store", "Thumbs.db", "desktop.ini", "venv", "venv_tts", "node_modules"}
MUST = ["START HERE.txt", "AI START HERE.md", "LOG.md", "1 Rules/00 Rules for every video.md", "1 Rules/01 ShoeBilly Shorts.md", "1 Rules/02 Ashen Shorts.md",
        "1 Rules/03 Ashen long Minecraft videos.md", "1 Rules/04 Meowzzz edits.md", "1 Rules/05 Voice words and humor.md", "1 Rules/06 Pixels sound and export.md",
        "1 Rules/07 What we know and how sure.md", "1 Rules/08 Owner orders.md", "1 Rules/09 Never do this.md", "2 Tools/kit.py", "2 Tools/judge.py",
        "2 Tools/localize.py", "2 Tools/check_ledger.py", "2 Tools/get_videos.py", "3 Engines/READ ME.md", "4 State/NOW.md", "4 State/RESULTS.csv", "4 State/LESSONS.md"]
SECRET = re.compile(r"(ghp_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,}|(?<![A-Za-z0-9])sk-[A-Za-z0-9_-]{30,}|AKIA[0-9A-Z]{16}|AIza[0-9A-Za-z_-]{35}|-----BEGIN [A-Z ]*PRIVATE KEY-----)")
BANNED = [r"^\s*(well|you see)\b", r"\bthat('s| is) why\b.*$", r"\b(honestly|crazy|insane|you won't believe|nobody knows)\b", r"\bsubscribe\b"]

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

def problems():
    bad = [f"MISSING: {m}" for m in MUST if not (KIT / m).is_file()]
    for p in files():
        if p.suffix == ".py" and "2 Tools" in p.parts:
            with tempfile.TemporaryDirectory() as t:
                try: py_compile.compile(str(p), cfile=str(Path(t) / "x.pyc"), doraise=True)
                except py_compile.PyCompileError as e: bad.append(f"BROKEN TOOL: {key(p)}: {str(e).splitlines()[-1]}")
        if p.suffix.lower() in {".md", ".txt", ".json", ".csv", ".py", ".tsv"} and p.stat().st_size < 3_000_000 and SECRET.search(read(p)): bad.append(f"LOOKS LIKE A KEY OR PASSWORD: {key(p)}")
    return bad

def check(quiet=False):
    bad = problems(); old = json.loads(read(MAN) or "{}").get("files", {}); now = {}; changed = []; new = []
    for p in files():
        k = key(p); s = p.stat().st_size
        if k not in old: new.append(k)
        elif old[k][0] != s or old[k][1] != sha(p): changed.append(k)
        now[k] = s
    lost = [k for k in old if k not in now]
    bad += [f"LOST since the last save: {k}" for k in lost]
    for title, L in (("changed since the last save", changed), ("new since the last save", new)):
        if L and not quiet:
            print(f"{len(L)} {title}:"); [print("   ", k) for k in L[:15]]
            if len(L) > 15: print(f"    ... and {len(L) - 15} more")
    b = sorted((KIT / "Backups").glob("*.zip"), key=lambda p: p.stat().st_mtime) if (KIT / "Backups").is_dir() else []
    if b:
        days = (datetime.datetime.now().timestamp() - b[-1].stat().st_mtime) / 86400
        print(f"Newest backup: {b[-1].name}" + (f" ({days:.0f} days old: save again)" if days > 7 else ""))
    else: print("No backup yet. Run: kit.py save \"first save\"")
    print(f"{len(now)} files, {sum(now.values()) / 1e6:.0f} MB")
    for x in bad: print("  !!", x)
    print("KIT OK" if not bad else f"KIT HAS {len(bad)} PROBLEM(S)")
    if (changed or new) and not bad: print("Unsaved work. Finish with: kit.py save \"what changed\"")
    return not bad

def make_zip(why):
    d = KIT / "Backups"; d.mkdir(exist_ok=True); stamp = datetime.datetime.now().strftime("%Y-%m-%d %H%M")
    z = d / f"Channel Kit {stamp}.zip"; n = 2
    while z.exists(): z = d / f"Channel Kit {stamp} {n}.zip"; n += 1
    part = z.with_suffix(".part")
    with zipfile.ZipFile(part, "w", zipfile.ZIP_DEFLATED, allowZip64=True) as f:
        for p in list(files()) + ([MAN] if MAN.exists() else []):
            store = p.suffix.lower() in {".mp4", ".zip", ".mp3", ".png", ".jpg", ".ogg", ".jpeg"}
            f.write(p, "Channel Kit/" + key(p), zipfile.ZIP_STORED if store else zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(part) as f:
        if f.testzip(): sys.exit("The backup came out damaged. Nothing was replaced. Try again.")
    part.replace(z); return z

def save(why):
    if len(why.split()) < 3: sys.exit('Say what changed in at least three words: kit.py save "plug Short finished and posted"')
    bad = problems()
    old = json.loads(read(MAN) or "{}").get("files", {}); lost = [k for k in old if not (KIT / k).is_file()]
    if bad: [print("  !!", x) for x in bad]; sys.exit("NOT SAVED. Fix these first.")
    log = KIT / "LOG.md"; t = read(log); stamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
    head, _, rest = t.partition("\n---\n"); extra = f" (files gone: {', '.join(lost[:5])}{'...' if len(lost) > 5 else ''})" if lost else ""
    log.write_text(f"{head}\n---\n- {stamp}: {why}{extra}\n{rest}", encoding="utf-8")
    MAN.write_text(json.dumps({"saved": stamp, "files": {key(p): [p.stat().st_size, sha(p)] for p in files()}}, indent=0), encoding="utf-8")
    z = make_zip(why); total = sum(p.stat().st_size for p in (KIT / "Backups").glob("*.zip")) / 1e9
    print(f"SAVED. {z.name}, {z.stat().st_size / 1e6:.0f} MB, opened and tested. All backups: {total:.1f} GB")
    if total > 20: print("The Backups folder is over 20 GB. Ask the owner which old zips may go. Do not delete them yourself.")

# ------------------------------------------------------------------ jobs
LANES = {"shoebilly": "ShoeBilly", "ashen": "Ashen", "long": "Ashen long", "meowzzz": "Meowzzz"}
def new(lane, name):
    lane = lane.lower()
    if lane not in LANES: sys.exit("Lanes: " + ", ".join(LANES))
    safe = re.sub(r"[^\w .-]", "", name, flags=re.U).strip() or sys.exit("Give it a name with letters.")
    d = KIT / "5 Jobs" / f"{datetime.date.today()} {LANES[lane]} - {safe}"
    if d.exists(): sys.exit(f"Already there: {d.name}")
    d.mkdir(parents=True); w = lambda n, t: (d / n).write_text(t, encoding="utf-8")
    w("job.json", json.dumps({"lane": lane, "name": name, "started": str(datetime.date.today())}, indent=1))
    w("1 facts.md", f"# Facts: {name}\nOne line per claim. Two links each, one of them an original record. If sources disagree, write how.\n\n| Claim | Link 1 | Link 2 | Checked on |\n|---|---|---|---|\n")
    w("2 script.txt", "")
    w("3 decisions.md", "# Decisions\n| What | Options (3 real ones) | Pick | Best case against it | What number would prove it wrong |\n|---|---|---|---|---|\n")
    w("NOTES.md", "# Notes\nJoke (which machine, which line):\nWhat happens in the first frame:\nWhat happens at second 3 to 7:\nThe one thing being tested:\n")
    print(f"Started: 5 Jobs/{d.name}"); job(str(d))

def find_job(s):
    p = Path(s)
    if p.is_dir() and (p / "job.json").is_file(): return p
    m = [d for d in (KIT / "5 Jobs").iterdir() if d.is_dir() and s.lower() in d.name.lower() and (d / "job.json").is_file()]
    if len(m) == 1: return m[0]
    sys.exit("No such job." if not m else "Which one? " + " | ".join(d.name for d in m))
def pick(d, *pats): return sorted(x for p in pats for x in d.glob(p) if x.stat().st_size > 0)

def steps(d):
    """list of (step, ok, what is wrong or found). Looks only at files."""
    lane = json.loads(read(d / "job.json"))["lane"]; short = lane in ("shoebilly", "ashen"); S = []
    facts = read(d / "1 facts.md"); rows = [r for r in facts.splitlines() if r.count("|") >= 4 and "http" in r]
    if lane != "meowzzz":
        thin = [r for r in rows if len(set(re.findall(r"https?://([^/\s|)]+)", r))) < 2]
        S.append(("facts", bool(rows) and not thin, f"{len(rows)} claims" + (f", {len(thin)} without two different sources" if thin else "") if rows else "no claim with links in '1 facts.md'"))
    if lane != "meowzzz":
        t = read(d / "2 script.txt").strip(); L = [x.strip() for x in re.split(r"(?<=[.!?])\s+|\n+", t) if x.strip()]; n = len(t.split()); why = []
        if not t: why.append("'2 script.txt' is empty")
        elif short:
            if len(L[0].split()) > 8: why.append(f"first sentence has {len(L[0].split())} words, limit 8")
            if n > 75: why.append(f"{n} words, too long for 25 s")
            if len(L) > 1 and re.search(BANNED[0], L[1], re.I): why.append("second sentence starts with Well / You see")
            if re.search(BANNED[1], L[-1], re.I): why.append("last sentence is 'that is why...'")
            for b in BANNED[2:]:
                m = re.search(b, t, re.I)
                if m: why.append(f"banned word: {m.group(0)}")
            if len(L) > 4 and max(len(x.split()) for x in L) - min(len(x.split()) for x in L) < 4: why.append("all sentences are the same length")
        S.append(("script", not why, "; ".join(why) or f"{n} words, {len(L)} sentences"))
        joke = re.search(r"Joke[^\n:]*:[ \t]*(\S[^\n]*)", read(d / "NOTES.md")); S.append(("joke named", bool(joke), joke.group(1)[:80] if joke else "write the joke in NOTES.md"))
        v = pick(d, "voice*.wav", "voice*.mp3"); S.append(("voice", bool(v), v[-1].name if v else "save the finished voice as 'voice.wav'"))
    s = pick(d, "stills*.jpg", "stills*.png"); S.append(("still sheet", bool(s), s[-1].name if s else "save the sheet as 'stills.jpg', 6 or more moments, no captions"))
    r = read(d / "REVIEW stills.md"); ok = bool(re.search(r"^\s*APPROVED\b", r, re.M)) and not re.search(r"^\s*NOT APPROVED\b", r, re.M)
    S.append(("stills approved", ok, "yes" if ok else "a reviewer writes 'REVIEW stills.md' with faults, and the line APPROVED when it is good. Best is another AI or the owner"))
    v = pick(d, "final*.mp4"); S.append(("video", bool(v), v[-1].name if v else "save it as 'final.mp4'"))
    j = pick(d, "judge*.json"); why = "run judge.py on the final and save 'judge.json'"; ok = False
    if j and v:
        try:
            o = json.loads(read(j[-1])); o = o[-1] if isinstance(o, list) else o; g = o.get("gates", {}); f = [k for k, x in g.items() if x != "PASS"]
            stale = j[-1].stat().st_mtime < v[-1].stat().st_mtime - 2
            if stale: why = "judge.json is older than the video, measure again"
            elif not g: why = "no gates in judge.json"
            elif short and f:
                w = re.search(r"^\s*OWNER ACCEPTS:\s*(.+)", read(d / "NOTES.md"), re.M); ok = bool(w); why = "FAIL " + ", ".join(f) + (f" (owner accepts: {w.group(1)})" if w else "")
            else: ok = True; why = "all measured gates PASS" if not f else "measured, Short gates do not apply: " + ", ".join(f)
        except (ValueError, IndexError, AttributeError): why = "judge.json cannot be read"
    S.append(("measured", ok, why))
    q = read(d / "red team.md"); n = len(re.findall(r"^\s*\d+[.)]\s+\S", q, re.M)); tm = len(re.findall(r"\d+[.:]\d+|\d+\s*s\b", q))
    S.append(("red team", n >= 10 and tm >= 10, f"{n} reasons" if n >= 10 and tm >= 10 else f"'red team.md' needs 10 numbered reasons to swipe, each with a time (now {n})"))
    y = read(d / "OWNER YES.txt").strip(); S.append(("owner's yes", bool(y), y[:80] if y else "his exact words and the date in 'OWNER YES.txt'. Nobody else may write a yes"))
    p = read(d / "posted.json"); S.append(("posted", '"id"' in p, "yes" if '"id"' in p else 'after posting: posted.json with {"id": "...", "when": "..."}'))
    for n_ in ("3 days", "7 days"):
        r = read(d / f"result {n_}.md"); S.append((f"result {n_}", len(r) > 40, "read" if len(r) > 40 else f"write 'result {n_}.md': views, stayed, loss at the tested second"))
    return S
def job(s):
    d = find_job(s); S = steps(d); print(f"\n{d.name}"); nxt = None
    for name, ok, msg in S:
        if not ok and nxt is None: nxt = (name, msg)
        print(f"  [{'x' if ok else ' '}] {name:16} {msg}")
    late = [n for n, ok, _ in S[[x[1] for x in S].index(False):] if ok] if nxt else []
    if late: print(f"  Careful: done out of order: {', '.join(late)}")
    print(f"NEXT: {nxt[0]}. {nxt[1]}" if nxt else "FINISHED. Is the lesson in '4 State/LESSONS.md' and the row in RESULTS.csv?")
def jobs():
    L = [d for d in sorted((KIT / "5 Jobs").iterdir()) if (d / "job.json").is_file()]
    for d in L:
        S = steps(d); n = next((x[0] for x in S if not x[1]), "finished"); print(f"{sum(x[1] for x in S):2}/{len(S)}  next: {n:16} {d.name}")
    print(f"{len(L)} jobs")
def moveoff():
    if not check(quiet=True): sys.exit("Fix the problems first.")
    save("move to another AI prepared"); z = max((KIT / "Backups").glob("*.zip"), key=lambda p: p.stat().st_mtime)
    print(f"""\nGive the new AI this file: {z}
and paste this:

Unzip this folder. Read "AI START HERE.md" and follow it.
Do the exam first. Change nothing and post nothing until I say SWITCH.

Turn off the old AI's scheduled jobs before you say SWITCH.""")

if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] in ("-h", "--help", "help"): print(__doc__)
    elif a[0] == "check": sys.exit(0 if check() else 1)
    elif a[0] == "save" and len(a) > 1: save(" ".join(a[1:]))
    elif a[0] == "new" and len(a) > 2: new(a[1], " ".join(a[2:]))
    elif a[0] == "job" and len(a) > 1: job(" ".join(a[1:]))
    elif a[0] == "jobs": jobs()
    elif a[0] == "moveoff": moveoff()
    else: sys.exit(__doc__)
