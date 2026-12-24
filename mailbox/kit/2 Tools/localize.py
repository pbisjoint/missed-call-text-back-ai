#!/usr/bin/env python3
"""Build a working copy of the video engine on ANY computer (Windows, macOS, Linux).
usage: python localize.py <channel-videos checkout> <engine folder> [--bpy-python PATH]
Copies export_v2 into <engine folder> and swaps the old machine's /home/claude/... paths for yours.
Use a NEW empty folder. It never overwrites a file, so running it on an old engine does NOT repair that engine.
       python localize.py --check <engine folder>     says which known fixes an engine has. Deletes nothing."""
import re, os, sys, pathlib, shutil
FIXES = [("FFmpeg 7 loudness text", "finish.py", 'r.rindex("}") + 1'), ("a stuck shot stops the run", "run_all.py", "BAD.append(n)"), ("wrong Python stops setup", "setup.py", 'x.startswith("STOP")'),
         ("no fade, the loop works", "cycle.py", 'setdefault("NOFADE", "1")'), ("caption timing", "align_words.py", 'w.start >= L["end"]')]
def verify(E):
    ok = True
    for what, name, mark in FIXES:
        L = [p for p in pathlib.Path(E).rglob(name) if not {"venv", "venv_tts"} & set(p.parts)]
        if name == "finish.py": L = [p for p in L if "loudnorm" in p.read_text(encoding="utf-8", errors="replace") and "json.loads(r[" in p.read_text(encoding="utf-8", errors="replace")]
        if name == "setup.py": L = [p for p in L if p.parent.name == "shorts_export"]
        bad = [p for p in L if mark not in p.read_text(encoding="utf-8", errors="replace")]
        good = bool(L) and not bad; ok &= good
        print(("  ok      " if good else "  MISSING ") + what + ("" if good else ": " + (", ".join(p.relative_to(E).as_posix() for p in bad) or f"no {name} found")))
    return ok
if len(sys.argv) == 3 and sys.argv[1] == "--check":
    good = verify(pathlib.Path(sys.argv[2]).resolve()); print("ENGINE HAS ALL FIXES" if good else "OLD ENGINE. Build a new one in an empty folder and bring only your scene files over."); sys.exit(0 if good else 1)
if len(sys.argv) < 3: sys.exit(__doc__)
repo, E = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve()
X = repo / "export_v2"
if not (X / "fox_kit").is_dir(): sys.exit(f"no export_v2/fox_kit under {repo}")
py = sys.argv[sys.argv.index("--bpy-python") + 1] if "--bpy-python" in sys.argv else str(E / "shorts_export" / "venv" / ("Scripts/python.exe" if os.name == "nt" else "bin/python"))
RULES = [("/home/claude/work/venv/bin/python", pathlib.Path(py).absolute().as_posix()),
         ("/home/claude/export_v2/shorts_export", (E / "shorts_export").as_posix()),
         ("/home/claude/fox_kit", (E / "fox_kit").as_posix()), ("/home/claude/shoe", (E / "shoe").as_posix())]
new = []
def put(src, dst):
    if src.is_dir():
        for c in sorted(src.iterdir()):
            if c.name != "__pycache__": put(c, dst / c.name)
    elif not dst.exists():
        dst.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(src, dst); new.append(dst)
put(X / "shorts_export", E / "shorts_export")
WT = pathlib.Path(__file__).resolve().parent / "word_times.py"
if WT.is_file(): put(WT, E / "shorts_export" / "tools" / "word_times.py")
put(X / "fox_kit", E / "fox_kit")
for f in sorted((X / "fox_kit" / "example").iterdir()):
    if f.is_file(): put(f, E / "fox_kit" / f.name)
put(X / "rerender" / "shoe", E / "shoe")
for d in ("gen4", "dl"): put(X / "fox_kit" / d, E / "shoe" / d)
for v in sorted((X / "rerender").glob("*_vo")): put(v, E / "shorts_export" / v.name)
n = 0
for p in new:
    if p.suffix != ".py": continue
    t = p.read_text(encoding="utf-8"); u = t
    if p.name == "run_all.py":                  # FOX_SCRIPT picks the scene file in both runners; a stuck shot must fail loudly
        u = re.sub(r'"(/home/claude/(?:fox_kit|shoe)/shoefox\.py)"', r'os.environ.get("FOX_SCRIPT", "\1")', u)
        u = u.replace('log.write("STUCK " + n + "\\n"); break', 'log.write("STUCK " + n + "\\n"); BAD.append(n); break')
        u = u.replace('log.write("ALLDONE\\n")', 'log.write(("FAILED " + ",".join(BAD) if BAD else "ALLDONE") + "\\n"); sys.exit(1 if BAD else 0)')
        u = u.replace('def miss(n, h):', 'BAD = []\ndef miss(n, h):')
    if p.name == "finish.py":                   # FFmpeg 7+ prints a summary after the loudnorm JSON (found by ChatGPT, E3)
        u = u.replace('json.loads(r[r.rindex("{"):])', 'json.loads(r[r.rindex("{"):r.rindex("}") + 1])')
    if p.name == "setup.py":                    # wrong Python must stop before anything is installed
        u = u.replace('run([sys.executable, "-m", "pip", "install", "-q", "--upgrade", "pip"], check=False)', 'if any(x.startswith("STOP") for x in notes): sys.exit("\\n".join(notes))\nrun([sys.executable, "-m", "pip", "install", "-q", "--upgrade", "pip"], check=False)')
    if p.name == "cycle.py":                    # without NOFADE the last 0.15 s fades to dark and the loop breaks (measured 72 vs 13 loop difference)
        u = u.replace("env = dict(os.environ, ", 'os.environ.setdefault("NOFADE", "1")\nenv = dict(os.environ, ', 1)
    if p.name == "cycle.py" and WT.is_file():   # Whisper hears WHICH words, not exactly WHEN (up to 0.3 s off). This pass measures the sound and changes only the times
        u = u.replace('    run([PY, "mc/align_robust.py", VO])', '    run([PY, "mc/align_robust.py", VO]); subprocess.run([PY, "tools/word_times.py", "--fix", VO], env=env)\n    #', 1)
    if p.name == "align_words.py":              # a word heard after the line's end got end < start and killed the whole alignment (random, about 1 run in 4)
        u = u.replace('            if not w.word.strip(): continue\n', '            if not w.word.strip() or st / 16000 + w.start >= L["end"]: continue\n')
    for a, b in RULES: u = u.replace(a, b)
    if u != t: p.write_text(u, encoding="utf-8", newline=""); n += 1
left = [str(p) for p in new if p.suffix == ".py" and "/home/claude/" in p.read_text(encoding="utf-8") and E.as_posix().find("/home/claude/") < 0 and "fox_kit" in p.parts]
print(f"copied {len(new)} files, rewrote paths in {n}. engine={E}\nbpy python: {py}")
if left: print("still mentions old paths (check before use):", *left, sep="\n  ")
if not new: print("Nothing was copied: this folder already has an engine, and it was NOT changed.")
good = verify(E); print("ENGINE HAS ALL FIXES" if good else "SOME FIXES ARE MISSING. Use a new empty folder."); sys.exit(0 if good else 1)
