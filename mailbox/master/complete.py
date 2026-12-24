#!/usr/bin/env python3
"""Puts the MASTER together from the file list, by content, and says DONE only when not one file is missing.
  python complete.py MASTER_LIST.csv <out folder> <source> [<source> ...]
Sources: any folders. Zips inside them are opened too. Files cut in pieces ("Big name.001", "Big name.002", "name.part01") are joined by themselves.
Every file is recognised by its SHA-256, so names, folders and zip numbers do not matter. Sources are only read. Can be started again: what is there and right stays.
Result: COMPLETE <n> of <n> and exit code 0, or the list of what is missing (MISSING.csv) and exit code 1."""
import collections, csv, hashlib, pathlib, re, sys, zipfile
if len(sys.argv) < 4: sys.exit(__doc__)
def sha(b): return hashlib.sha256(b).hexdigest()
def shaf(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
L = list(csv.DictReader(open(sys.argv[1], encoding="utf-8"))); O = pathlib.Path(sys.argv[2]).resolve(); want = collections.defaultdict(list); have = 0
for r in L:
    q = (O / r["file"]).resolve()
    if not q.is_relative_to(O): sys.exit("bad path in the list: " + r["file"])
    if q.is_file() and q.stat().st_size == int(r["bytes"]) and shaf(q) == r["sha256"]: have += 1
    else: want[r["sha256"]].append(q)
size = {int(r["bytes"]) for r in L}; print(len(L), "files wanted,", have, "already there")
def give(h, data):
    for q in want.pop(h, []): q.parent.mkdir(parents=True, exist_ok=True); q.write_bytes(data)
def openzip(z, name, depth=0):
    for i in z.infolist():
        if i.is_dir() or not want: continue
        nested = i.filename.lower().endswith(".zip") and depth < 2
        if i.file_size not in size and not nested: continue
        b = z.read(i); h = sha(b)
        if h in want: give(h, b)
        if nested:
            import io
            try: openzip(zipfile.ZipFile(io.BytesIO(b)), i.filename, depth + 1)
            except zipfile.BadZipFile: print("  damaged zip:", name, i.filename)
big = collections.defaultdict(dict)
for s in sys.argv[3:]:
    s = pathlib.Path(s)
    if not s.exists(): print("  source not found:", s); continue
    for p in sorted(s.rglob("*") if s.is_dir() else [s]):
        if not p.is_file() or ".git" in p.parts or p.resolve().is_relative_to(O): continue
        m = re.fullmatch(r"(?:Big )?(.+)\.(?:part)?(\d{2,3})", p.name)
        if m: big[(p.parent, m[1])][int(m[2])] = p
        if p.stat().st_size in size:
            h = shaf(p)
            if h in want: give(h, p.read_bytes())
        if p.suffix.lower() == ".zip":
            try: openzip(zipfile.ZipFile(p), p.name)
            except zipfile.BadZipFile: print("  damaged zip:", p)
    print(f"  after {s}: {sum(len(v) for v in want.values())} missing")
for (d, n), ps in big.items():
    if sorted(ps) != list(range(1, len(ps) + 1)): print("  a piece is missing:", n, sorted(ps)); continue
    b = b"".join(ps[k].read_bytes() for k in sorted(ps)); h = sha(b)
    if h in want: give(h, b); print("  joined", n, "from", len(ps), "pieces")
miss = [r for r in L if r["sha256"] in want]
with open(O.parent / "MISSING.csv", "w", newline="", encoding="utf-8") as f: w = csv.writer(f); w.writerow(["file", "bytes", "sha256"]); w.writerows([r["file"], r["bytes"], r["sha256"]] for r in miss)
import shutil; O.mkdir(parents=True, exist_ok=True); shutil.copy2(sys.argv[1], O / "MASTER_LIST.csv")
print(("COMPLETE" if not miss else "NOT COMPLETE") + f" {len(L) - len(miss)} of {len(L)}"); [print("  MISSING", r["bytes"], r["file"]) for r in miss[:40]]; sys.exit(1 if miss else 0)
