#!/usr/bin/env python3
"""get_videos.py [word]  -  download the finished films listed in '7 Videos/films on github.csv' and check every file.
With a word it takes only films whose name contains it. Only Python is needed. It never overwrites a good file."""
import csv, hashlib, sys, urllib.parse, urllib.request
from pathlib import Path
if hasattr(sys.stdout, "reconfigure"): sys.stdout.reconfigure(encoding="utf-8", errors="replace")
D = Path(__file__).resolve().parent.parent / "7 Videos"; BASE = "https://raw.githubusercontent.com/pbisjoint/missed-call-text-back-ai/17d0dfd5fe88151f126b9af9af665f3782de9883/"   # one fixed version, so nobody can swap a file
def good(p, size, sha):
    if not p.is_file() or p.stat().st_size != size: return False
    h = hashlib.sha1(f"blob {size}\0".encode())
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest() == sha
bad = 0
for r in csv.DictReader(open(D / "films on github.csv", encoding="utf-8")):
    if len(sys.argv) > 1 and sys.argv[1].lower() not in r["file"].lower(): continue
    p = D / Path(r["file"]).name; size = int(r["bytes"])
    if good(p, size, r["git_sha1"]): print("have  ", p.name); continue
    t = p.with_suffix(".part")
    try:
        with urllib.request.urlopen(BASE + urllib.parse.quote(r["file"]), timeout=120) as u, open(t, "wb") as f:
            while b := u.read(1 << 20): f.write(b)
    except OSError as e: print("FAILED", p.name, e); bad += 1; continue
    if good(t, size, r["git_sha1"]): t.replace(p); print("got   ", p.name)
    else: print("DAMAGED", p.name, "try again"); bad += 1
print("ALL GOOD" if not bad else f"{bad} film(s) missing, run it again"); sys.exit(1 if bad else 0)
