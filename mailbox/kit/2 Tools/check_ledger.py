#!/usr/bin/env python3
"""Form check for a decision ledger (see loop/claude/CRITIC.md).  usage: python check_ledger.py ledger.jsonl   exit 1 = FAIL
It cannot judge whether the thinking is good; it only rejects missing or hollow fields."""
import json, re, sys
MIN = {"nano": 30, "micro": 12, "mid": 6, "massive": 2}
KEYS = ("id", "level", "decision", "options", "evidence", "chosen", "why_not", "attack", "proves_wrong", "check_by")
bad, rows, ids, seen, urls = [], [], set(), set(), set()
if len(sys.argv) != 2: sys.exit(__doc__)
for n, line in enumerate(open(sys.argv[1], encoding="utf-8"), 1):
    if not line.strip(): continue
    try: r = json.loads(line)
    except ValueError: bad.append(f"line {n}: not JSON"); continue
    miss = [k for k in KEYS if not r.get(k)]
    if miss: bad.append(f"line {n}: missing {','.join(miss)}"); continue
    rows.append(r); tag = f"{r['id']}"
    if r["id"] in ids: bad.append(f"{tag}: id used twice")
    ids.add(r["id"])
    d = re.sub(r"\W+", "", str(r["decision"]).lower())
    if d in seen: bad.append(f"{tag}: same decision logged twice")
    seen.add(d)
    if r["level"] not in MIN: bad.append(f"{tag}: level must be one of {list(MIN)}")
    if len({str(o).strip().lower() for o in r["options"]}) < 3: bad.append(f"{tag}: needs 3 different options")
    if r["chosen"] not in r["options"]: bad.append(f"{tag}: chosen is not one of the options")
    if len(str(r["attack"]).split()) < 8: bad.append(f"{tag}: attack is too thin")
    if not re.search(r"\d", str(r["proves_wrong"])): bad.append(f"{tag}: proves_wrong has no number")
    ev = [e for e in r["evidence"] if isinstance(e, dict) and e.get("type") in ("url", "measured", "judgment") and e.get("ref")]
    if not ev: bad.append(f"{tag}: no usable evidence")
    if r["level"] in ("mid", "massive") and all(e["type"] == "judgment" for e in ev): bad.append(f"{tag}: {r['level']} cannot rest on judgment alone")
    for e in ev:
        if e["type"] == "url":
            if not str(e["ref"]).startswith("http") or not e.get("accessed"): bad.append(f"{tag}: url evidence needs http link and accessed date")
            urls.add(e["ref"])
for lvl, k in MIN.items():
    have = sum(r["level"] == lvl for r in rows)
    if have < k: bad.append(f"only {have} {lvl} decisions, need {k}")
if len(urls) < 8: bad.append(f"only {len(urls)} different sources, need 8")
print("\n".join(bad[:60])); print(f"{'FAIL' if bad else 'FORM ONLY, substance not checked'}: {len(rows)} decisions, {len(urls)} sources, {len(bad)} problems")
sys.exit(1 if bad else 0)
