#!/usr/bin/env python3
"""Puts the one MASTER folder and zip together.
  python build_master.py <out folder> --kit <Channel Kit> --repo <mailbox folder> --port <folder> [<folder> ...] [--chats <folder>] [--private <folder>]
Same content is stored once. What was left out because it is already there is listed in "Port/ALREADY THERE.csv". Never deletes a source."""
import argparse, csv, hashlib, pathlib, shutil, sys
a = argparse.ArgumentParser(); a.add_argument("out"); a.add_argument("--kit", required=True); a.add_argument("--repo", required=True); a.add_argument("--port", nargs="*", default=[]); a.add_argument("--chats"); a.add_argument("--films"); a.add_argument("--private"); a = a.parse_args()
O = pathlib.Path(a.out).resolve() / "MASTER"; O.exists() and sys.exit(f"{O} exists already. Take a new folder")
SKIP = {"__pycache__", "Backups", ".git"}; seen = {}; dup = []
if len({pathlib.Path(p).name for p in a.port}) != len(a.port): sys.exit("two --port folders have the same name, one would write over the other. Rename one")
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def put(src, dst, once=False):
    n = 0
    for p in sorted(pathlib.Path(src).rglob("*")):
        if not p.is_file() or SKIP & set(p.relative_to(src).parts) or p.name == "PUT THE BIG ZIPS HERE.txt" or ".mp4.part" in p.name: continue
        if p.is_symlink() and not p.resolve().is_relative_to(pathlib.Path(src).resolve()): print("  link to the outside, left out:", p); continue
        h = sha(p); q = dst / p.relative_to(src)
        if once and h in seen: dup.append([q.relative_to(O).as_posix(), seen[h]]); continue
        q.parent.mkdir(parents=True, exist_ok=True); shutil.copy2(p, q); seen.setdefault(h, q.relative_to(O).as_posix()); n += 1
    print(f"{n:6} files  {dst.relative_to(O).as_posix()}")
R = pathlib.Path(a.repo); O.mkdir(parents=True)
for f in (R / "master").rglob("*"):
    if f.is_file() and "__pycache__" not in f.parts: q = O / f.relative_to(R / "master"); q.parent.mkdir(exist_ok=True); shutil.copy2(f, q)
put(a.kit, O / "Kit"); put(R / "myth", O / "mailbox/myth"); put(R / "tools", O / "mailbox/tools")
for p in a.port: put(p, O / "Port" / pathlib.Path(p).name, True)
if a.films: put(a.films, O / "Films")
if a.chats: put(a.chats, O / "Chats")
if a.private: put(a.private, O / "Private")
(O / "Port").mkdir(exist_ok=True)
with open(O / "Port/ALREADY THERE.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f); w.writerow(["left out", "is here"]); w.writerows(dup)
sys.path.insert(0, str(O)); import RUN
RUN.save(O, O.parent / "MASTER.zip")
