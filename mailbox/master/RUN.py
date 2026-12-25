#!/usr/bin/env python3
"""One door to every tool in the MASTER. Windows, Mac and Linux. Python 3.10 or newer.
  python RUN.py readiness <minecraft|ashen|shoebilly|edit>   read-only preflight, not production acceptance
  python RUN.py check                                   files whole? what can this computer do?
  python RUN.py read [minecraft|ashen|shoebilly|edit]   what you must read, what is still open
  python RUN.py read done "<file>" "<what you learned>" tick one off, in your own words
  python RUN.py minecraft setup | start | enter | film <script.py> | photo <clip> <second> <out.jpg> | cut <script.py> <out.mp4> | fresh | stop
  python RUN.py minecraft soundfiles [<.minecraft/assets/objects>]   the game films silently without its sound files and says nothing. This counts and loads them
  python RUN.py tuffest setup "<raw recording>" | part <from> <to> | render [workers] | stills <second> ...
  python RUN.py ashen setup | cycle <name> <step>       Ashen Shorts
  python RUN.py shoebilly setup | cycle <name> <step>   ShoeBilly Shorts (same engine)
  python RUN.py edit setup "<footage folder>" "<songs folder>" | go [engine options]
  python RUN.py edit fix [--look] [--learn old_plan.json ...] [--pin place:moment:second ...] [--colours [all] [place:colour ...]]   after the first look at the shots: keeps every approved shot, swaps only the bad ones
  python RUN.py edit add <clip.mp4> <marks.json>        a new clip joins an edit that is being repaired, nothing is planned anew. Then edit fix --pin
  python RUN.py job new <shoebilly|ashen|long|meowzzz> "<name>" | job <folder> | jobs
  python RUN.py words <voice.wav> <script.txt> <out>    exact second of every spoken word. Cut the pictures to THESE times, not to Whisper's
  python RUN.py words --fix <voice folder>             the same for a voice folder of the Shorts engine. New engines do it by themselves in the step "words"
  python RUN.py typed "<object>" [...]                 what people really type about it, from Google and YouTube. Before every title and every topic
  python RUN.py judge <video.mp4>
  python RUN.py where <part of a name>                  finds any file, also one that is stored under another name
  python RUN.py ask <word> [<word> ...]                 searches every rule, log, chat and script for lines with all these words
  python RUN.py save "<what changed>"                   new MASTER zip next to this folder
Work happens in the folder ChannelWork in your home folder (other place: set CHANNEL_WORK). This folder stays clean."""
import csv, hashlib, json, os, pathlib, platform, shutil, subprocess, sys, time, zipfile
H = pathlib.Path(__file__).resolve().parent; W = pathlib.Path(os.environ.get("CHANNEL_WORK") or pathlib.Path.home() / "ChannelWork"); K = H / "Kit"; T = H / "mailbox/tools"; PY = sys.executable
def space():      # free bytes on the disk where the work goes (CHANNEL_WORK), not where the home folder is
    p = W.resolve()
    while not p.exists() and p != p.parent: p = p.parent
    return shutil.disk_usage(p).free
def die(t): sys.exit("STOP: " + t)
def go(*a, cwd=None, env=None): r = subprocess.run([str(x) for x in a], cwd=cwd, env={**os.environ, **(env or {})}); return r.returncode
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
GUIDE = {"minecraft": "1 ASHEN MINECRAFT VIDEO.md", "ashen": "2 ASHEN SHORT.md", "shoebilly": "3 SHOEBILLY SHORT.md", "edit": "4 MEOWZZZ EDIT.md"}
R = "Kit/1 Rules/"; S = "Kit/4 State/"
NEWEST = "Port/Newest 24 December/"
ALL = ["AI START HERE.md", "5 BETTER THAN US.md", R + "00 Rules for every video.md", R + "05 Voice words and humor.md", R + "06 Pixels sound and export.md", R + "07 What we know and how sure.md", R + "08 Owner orders.md", R + "09 Never do this.md", R + "11 The bar keeps rising.md", R + "12 Every part has a minimum.md", S + "HIS THREE ACCOUNTS.md", S + "LESSONS.md", S + "NOW.md", S + "RESULTS.csv", "Kit/LOG.md", "Chats/HIS WORDS.md", NEWEST + "His words/HIS WORDS IN EVERY CHAT.md", NEWEST + "Notes/CLAUDE NOTES not in the first memory file.md", NEWEST + "Notes/THE OLD JOBS.md"]
Z = next((z for z in ("Kit/6 History/Zach chat relay 24 Dec/", "Port/relay/") if (H / z / "20_DECISIONS_AND_REASONS.md").is_file()), "Port/relay/")
ALL += [f for f in (S + "VIDEO PLANS.md", S + "VIDEO PLANS.txt") if (H / f).is_file()][:1]      # newer than the finished MASTER, so it may be missing. Chrome saved it as .txt on his computer
LANE = {"minecraft": [GUIDE["minecraft"], "mailbox/myth/14_newest_24_December/READ FIRST.md", "mailbox/myth/14_newest_24_December/HUMAN MOVEMENT.md", "mailbox/myth/14_newest_24_December/HOW BIG MINECRAFT CHANNELS REACH VIEWERS.md", R + "03 Ashen long Minecraft videos.md", R + "13 Thumbnails and titles for long videos.md", S + "MC_THUMBNAIL_PLAYBOOK.md", "mailbox/myth/MACE_DEEP_HANDOFF.md", "mailbox/myth/05_tuffest_edit/v6/edl.py", "mailbox/myth/05_tuffest_edit/v6/script.py", "mailbox/myth/14_newest_24_December/film_rig/act.py", "mailbox/myth/11_film_rig/ep1.py", "mailbox/myth/14_newest_24_December/film_rig/cut/eng.py"],
        "ashen": [GUIDE["ashen"], R + "02 Ashen Shorts.md", R + "10 Models faces light and picture.md", S + "topic_queue.md", S + "word_sheets.md", S + "script_packs.md", S + "OPENINGS THAT WORK.md", "Kit/3 Engines/READ ME.md", Z + "20_DECISIONS_AND_REASONS.md", Z + "21_GOING_FURTHER.md"],
        "shoebilly": [GUIDE["shoebilly"], R + "01 ShoeBilly Shorts.md", R + "10 Models faces light and picture.md", S + "topic_queue.md", S + "OPENINGS THAT WORK.md", "Kit/3 Engines/READ ME.md", "Kit/3 Engines/New film maker/READ ME.md", Z + "20_DECISIONS_AND_REASONS.md", Z + "21_GOING_FURTHER.md"],
        "edit": [GUIDE["edit"], R + "04 Meowzzz edits.md", NEWEST + "Edits analysis/SHORTS ANALYSIS COMPLETE METHOD.txt", NEWEST + "Edits analysis/FEED RECORDING ANALYSIS TITLES TAGS PLOTS.txt"]}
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
    print("\nTHIS COMPUTER:", platform.system(), platform.release(), "|", os.cpu_count(), "cores | Python", platform.python_version()); f = space() / 2**30; print(f"  free space {f:.0f} GB", "" if f > 20 else "  (Shorts need about 20)")
    for c, why in ((["ffmpeg", "-version"], "needed for everything"), (["java", "-version"], "Minecraft. His launcher's own Java 21 is found by rig.py on Windows"), (["git", "--version"], "only to fetch news from GitHub")): print("  " + c[0].ljust(8), "ok" if shutil.which(c[0]) else "NOT FOUND", " ", why)
    for m, why in (("numpy", "all"), ("cv2", "Minecraft cut, Tuffest, edits. pip name: opencv-python"), ("PIL", "pip name: pillow"), ("scipy", "sound"), ("soundfile", "sound"), ("librosa", "beats of the songs, edits only. edit setup installs it")):
        try: __import__(m); s = "ok"
        except Exception: s = "NOT FOUND"
        print("  " + m.ljust(8), s, " ", why)
    if platform.system() == "Linux" and not os.environ.get("DISPLAY") and not shutil.which("Xvfb"): print("  no screen: Minecraft runs without one here (RIG_NOSCREEN is set by itself)")
    print("\nINTEGRITY RESULT:", "OK" if not bad and not ch else "NOT OK"); return 1 if bad or ch else 0
def noscreen(): return {"RIG_NOSCREEN": "1"} if platform.system() == "Linux" and "RIG_NOSCREEN" not in os.environ and not os.environ.get("REAL_SCREEN") else {}
# Isolated edit input staging; no deletion or replacement.
EDIT_EXT = {"input": {".mp4",".mov",".mkv",".webm"}, "songs": {".mp3",".wav",".m4a",".flac",".ogg",".opus",".aac"}}

def regular_path(p):
    # Reject every symlink/junction component, including the source root.
    p = pathlib.Path(os.path.abspath(p))
    for q in [*reversed(p.parents),p]:
        if not os.path.lexists(q): continue
        st=q.lstat()
        if q.is_symlink() or getattr(st,"st_file_attributes",0)&0x400:
            die("symlink or reparse point: "+str(q))
    return p

def source_plan(root, kind):
    root=regular_path(root)
    if not root.is_dir(): die("missing source directory: "+kind)
    rows=[]; chosen={}
    for p in sorted(root.rglob("*")):
        regular_path(p)
        if not p.is_file() or p.suffix.lower() not in EDIT_EXT[kind]: continue
        digest=sha(p); key=p.name.casefold(); old=chosen.get(key)
        if old and (old[0].name!=p.name or old[1]!=digest):
            die("ambiguous duplicate basename: "+p.name)
        chosen.setdefault(key,(p,digest))
        rows.append({"relative":p.relative_to(root).as_posix(),"name":p.name,"sha256":digest})
    if not chosen: die("no usable files: "+kind)
    return rows,{p.name:(p,digest) for p,digest in chosen.values()}

def staged_files(directory):
    regular_path(directory)
    if not directory.exists(): return {}
    if not directory.is_dir(): die("unexpected input destination")
    found={}
    for p in directory.iterdir():
        regular_path(p)
        if not p.is_file(): die("nested or nonregular staged input")
        found[p.name]=sha(p)
    return found

def expected_files(requested):
    if set(requested)!=set(EDIT_EXT): die("invalid staged receipt")
    expected={}
    for kind,rows in requested.items():
        found={}
        if not isinstance(rows,list) or not rows: die("invalid staged receipt")
        for row in rows:
            name=row["name"]; digest=row["sha256"]
            if (not isinstance(name,str) or pathlib.PurePath(name).name!=name or
                pathlib.PureWindowsPath(name).name!=name or name in (".","..") or
                not isinstance(digest,str) or len(digest)!=64 or
                any(c not in "0123456789abcdef" for c in digest)):
                die("invalid staged receipt")
            k=name.casefold()
            if k in found and found[k]!=(name,digest): die("invalid staged receipt collision")
            found[k]=(name,digest)
        expected[kind]=dict(found.values())
    return expected

def input_receipt(E):
    p=regular_path(E/"INPUT_SOURCE_MANIFEST.json")
    if not p.is_file(): die("no verified staged input; use edit setup in a fresh job")
    try:
        requested=json.loads(p.read_text(encoding="utf-8"))
        expected=expected_files(requested)
    except (KeyError,TypeError,ValueError):
        die("invalid staged receipt")
    if any(staged_files(E/kind)!=files for kind,files in expected.items()):
        die("stale or changed staged input; use a fresh EDIT_JOB")
    return requested

def input_preflight(E, footage, songs):
    regular_path(E)
    pairs={kind:source_plan(root,kind) for kind,root in (("input",footage),("songs",songs))}
    requested={kind:rows for kind,(rows,_) in pairs.items()}
    actual={kind:staged_files(E/kind) for kind in pairs}
    receipt=regular_path(E/"INPUT_SOURCE_MANIFEST.json")
    if receipt.exists():
        if input_receipt(E)!=requested: die("stale or different input; use a fresh EDIT_JOB")
        return pairs,requested,True
    if any(actual.values()): die("unverified existing input; use a fresh EDIT_JOB")
    return pairs,requested,False

def stage_inputs(E,pairs,requested,reuse):
    if reuse:
        input_receipt(E)
        print("verified staged input reused; zero copies")
        return
    expected=expected_files(requested)
    for kind,(_,chosen) in pairs.items():
        regular_path(E/kind)
        (E/kind).mkdir(parents=True,exist_ok=True)
        for name,(source,digest) in chosen.items():
            regular_path(source)
            dst=regular_path(E/kind/name)
            with source.open("rb") as original,dst.open("xb") as out:
                shutil.copyfileobj(original,out,1024*1024)
            if sha(dst)!=digest: die("source changed during copy; use a fresh EDIT_JOB")
        if staged_files(E/kind)!=expected[kind]: die("staged input changed; use a fresh EDIT_JOB")
        print(len(chosen),"unique files into",kind,";",len(requested[kind])-len(chosen),"byte-identical duplicates skipped")
    # Verify both directories again before committing the receipt.
    if any(staged_files(E/kind)!=files for kind,files in expected.items()):
        die("staged input changed; use a fresh EDIT_JOB")
    with regular_path(E/"INPUT_SOURCE_MANIFEST.json").open("x",encoding="utf-8") as out:
        json.dump(requested,out,sort_keys=True)

def edit_add_transaction(E, clip_arg, marks_arg):
    """RUN owns the receipt and therefore owns the add transaction.
    Retain every rollback artifact outside input/work; never remove the source.
    A process interruption leaves an ACTIVE marker and blocks other edit commands.
    """
    old = input_receipt(E)
    clip, marks = regular_path(clip_arg), regular_path(marks_arg)
    if not clip.is_file() or not marks.is_file(): die("clip or marks not found")
    if clip.suffix.lower() not in EDIT_EXT["input"]: die("unsupported clip format")
    new = regular_path(E/"input"/clip.name)
    digest = sha(clip)
    current = expected_files(old)["input"]
    for name, oldhash in current.items():
        if name.casefold() == clip.name.casefold() and (name != clip.name or oldhash != digest):
            die("ambiguous or different destination; choose a fresh name")
    receipt = regular_path(E/"INPUT_SOURCE_MANIFEST.json")
    work = regular_path(E/"work")
    # The current ingestion code touches one feature file and three JSON files.
    # Snapshot the feature slot even when a stale feature file already occupies it.
    try:
        foot = json.loads((work/"footage.json").read_text(encoding="utf-8"))
        idx = max(f["idx"] for f in foot)+1
    except (OSError, ValueError, KeyError, TypeError):
        die("verified footage metadata required before adding")
    paths = [new, receipt, *(work/n for n in ("footage.json","moments.json","cutouts.json","footage.json.tmp","moments.json.tmp","cutouts.json.tmp",f"features_{idx}.npz"))]
    paths = [regular_path(path) for path in paths]
    for path in paths:
        if path.exists() and not path.is_file(): die("unexpected transaction path: "+str(path))
    txroot = regular_path(E/".add_transactions")
    txroot.mkdir(exist_ok=True)
    marker = regular_path(txroot/"ACTIVE")
    tx = regular_path(txroot/("add_"+str(time.time_ns())))
    tx.mkdir()
    # Exclusive marker prevents another add from opening an overlapping journal.
    with marker.open("x",encoding="utf-8") as f: f.write(tx.name)
    journal = {}
    mutating = False
    try:
        for i,path in enumerate(paths):
            entry = {"path":path.relative_to(E).as_posix(),"existed":path.exists()}
            if entry["existed"]:
                entry["sha256"] = sha(path)
                # Existing input media is verified but never intentionally rewritten.
                if path != new:
                    backup = tx/("before_"+str(i))
                    shutil.copy2(path,backup)
                    if sha(backup)!=entry["sha256"]: die("transaction backup mismatch")
                    entry["backup"]=backup.name
            journal[str(i)]=entry
        (tx/"journal.json").write_text(json.dumps(journal,indent=2),encoding="utf-8")
        mutating = True
        code = go(PY,K/"2 Tools/add_footage.py",E,clip,marks,cwd=E,env={"EDIT_ADD_TRANSACTION":tx.name})
        if code:
            print("add failed; restoring the prior edit and receipt")
            return code
        if not new.is_file() or sha(new)!=digest or sha(clip)!=digest:
            die("source changed during add; restoring prior edit")
        requested = json.loads(json.dumps(old))
        if clip.name not in current:
            requested["input"].append({"relative":clip.name,"name":clip.name,"sha256":digest})
        expected = expected_files(requested)
        if any(staged_files(E/kind)!=files for kind,files in expected.items()):
            die("unexpected staged input; restoring prior edit")
        tmp = tx/"receipt.new"
        tmp.write_text(json.dumps(requested,sort_keys=True),encoding="utf-8")
        os.replace(tmp,receipt)
        input_receipt(E)
        # Mark committed only after the receipt and staged directories agree.
        (tx/"COMMITTED").write_text("verified",encoding="utf-8")
        mutating = False
        return 0
    finally:
        if mutating:
            # Quarantine changed files first, then atomically restore backups.
            # No user file is deleted; failure artifacts remain outside engine input/work.
            for i,path in enumerate(paths):
                ent=journal[str(i)]
                if ent["existed"] and path.is_file() and sha(path)==ent["sha256"]: continue
                if ent["existed"] and "backup" not in ent:
                    raise RuntimeError("existing clip unexpectedly changed; transaction remains ACTIVE")
                if path.exists():
                    os.replace(path,tx/("quarantine_"+str(i)))
                if ent["existed"]:
                    restore=tx/("restore_"+str(i))
                    shutil.copy2(tx/ent["backup"],restore)
                    os.replace(restore,path)
                    if sha(path)!=ent["sha256"]: raise RuntimeError("transaction restore hash mismatch")
            input_receipt(E)
            (tx/"ROLLED_BACK").write_text("verified",encoding="utf-8")
        # Move the temporary lock into the journal; never delete user data.
        os.replace(marker,tx/"FINISHED")

def edit_workspace():
    job=os.environ.get("EDIT_JOB")
    if not job: return W/"edit"
    import re
    if (not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}",job) or
        re.fullmatch(r"(?i)(?:CON|PRN|AUX|NUL|COM[1-9]|LPT[1-9])",job)):
        die("invalid EDIT_JOB; choose a simple unique name")
    return regular_path(W/"edit_jobs"/job)

def readiness(lane):
    import importlib.util,struct
    if lane not in GUIDE: die("minecraft, ashen, shoebilly or edit")
    failures=[]
    def need(ok,why):
        print(("OK " if ok else "MISSING ")+why)
        if not ok: failures.append(why)
    for cmd in ("ffmpeg","ffprobe"): need(bool(shutil.which(cmd)),cmd)
    if lane in ("ashen","shoebilly"):
        need(sys.version_info[:2]==(3,13) and struct.calcsize("P")==8,"64-bit Python 3.13")
        need(space()>=20*2**30,f"20 GiB free where the work goes ({W}): {space()/2**30:.0f}")
        modules=("numpy","cv2","PIL","psutil","tzdata","googleapiclient","google_auth_oauthlib")
        X=W/"shorts"/"shorts_export"
        for name in ("venv","venv_tts"):
            need((X/name/("Scripts/python.exe" if os.name=="nt" else "bin/python")).is_file(),name+" interpreter")
    elif lane=="minecraft":
        modules=("numpy","cv2","PIL")
        need(bool(shutil.which("java") or os.environ.get("RIG_JAVA")),"Java candidate (version not verified)")
        if platform.system()=="Linux" and (noscreen().get("RIG_NOSCREEN")=="1" or os.environ.get("RIG_NOSCREEN")=="1"):
            need((T/"noscreen/libglfw_noscreen.so").is_file(),"headless library")
    else: modules=("numpy","cv2","PIL","scipy","soundfile","librosa")   # edit setup installs librosa by itself
    for module in modules:
        try: present=importlib.util.find_spec(module) is not None
        except (ImportError,ValueError): present=False
        need(present,module)
    print("READINESS PREFLIGHT:","FAIL" if failures else "PASS (not production acceptance)")
    return int(bool(failures))


def main(a):
    if not a: print(__doc__); return 0
    if a[0]=="readiness": return readiness(a[1]) if len(a)==2 else 1
    c, a = a[0], a[1:]; mc = W / "minecraft"; tf = W / "tuffest"; sh = W / "shorts"; ed = edit_workspace() if c=="edit" else W / "edit"; W.mkdir(parents=True, exist_ok=True)
    if c == "check": return check()
    if c == "read": read(a); return 0
    if c == "minecraft" and a:
        gate("minecraft"); rig = T / "rig.py"
        if a[0] == "setup": return go(PY, rig, "setup", H / "mailbox", mc) or go(PY, rig, "sounds", mc, H)
        if a[0] in ("start", "enter", "fresh", "stop"): return go(PY, rig, a[0], mc, *a[1:], env=noscreen())
        if a[0] in ("film", "photo", "cut", "own", "soundfiles"): return go(PY, rig, a[0], mc, *a[1:])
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
        if regular_path(E/".add_transactions"/"ACTIVE").exists():
            die("interrupted/in-progress add transaction: preserve the job and inspect .add_transactions/ACTIVE before editing")
        if a[0] == "setup" and len(a) == 3:
            pairs,requested,reuse=input_preflight(E,a[1],a[2])
            ed.mkdir(parents=True,exist_ok=True)
            pack=K / "3 Engines/Meowzzz engine" / N; local=regular_path(ed/N)
            if local.exists():
                if not local.is_file() or sha(local)!=sha(pack): die("different engine source; use a fresh EDIT_JOB")
            else:
                with pack.open("rb") as old, local.open("xb") as out: shutil.copyfileobj(old,out,1024*1024)
            if not (E / "scripts").is_dir():
                t = (ed / N).read_text(encoding="utf-8"); boot=regular_path(ed/"boot.py"); code=t.split("#<<" + "BOOTSTRAP>>")[1].split("#<</" + "BOOTSTRAP>>")[0]
                if boot.exists():
                    if not boot.is_file() or boot.read_text(encoding="utf-8")!=code: die("different bootstrap; use a fresh EDIT_JOB")
                else:
                    with boot.open("x",encoding="utf-8") as out: out.write(code)
                if go(PY, "boot.py", N, "unstable_engine", cwd=ed): return 1
            stage_inputs(E,pairs,requested,reuse)
            return go(PY, "scripts/doctor.py", cwd=E)
        if a[0] == "go":
            input_receipt(E)
            if (E / "work/good_shots.json").is_file() and "--new-plan" not in a: die("this edit is already being repaired: use  edit fix . (edit go would throw the approved shots away. A completely new plan: edit go --new-plan)")
            return go(PY, "scripts/auto.py", *([x for x in a[1:] if x != "--new-plan"] or ["--watermark", "meowzzz"]), cwd=E)
        if a[0] == "fix":
            input_receipt(E)
            return go(PY, K / "2 Tools/keep_good.py", E, *a[1:], cwd=E)
        if a[0] == "add" and len(a) == 3:
            return edit_add_transaction(E,a[1],a[2])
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
    if c == "typed" and a: return go(PY, K / "2 Tools/what_people_type.py", *a)
    if c == "words" and (len(a) == 3 or len(a) == 2 and a[0] == "--fix"):
        try: __import__("pocketsphinx")
        except ImportError:
            if go(PY, "-m", "pip", "install", "-q", "pocketsphinx") and go(PY, "-m", "pip", "install", "-q", "--break-system-packages", "pocketsphinx"): die("pocketsphinx could not be installed. pip install pocketsphinx")
        return go(PY, K / "2 Tools/word_times.py", *a)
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
