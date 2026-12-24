# Meowzzz engine reference (my Linux run of the owner's E7 TXT, sha256 77a3f4a8..., 2026-12-24)
- bootstrap: 29 files. doctor: PASS (21 protected files unchanged).
- `python tests/selftest.py`: **SELFTEST PASS** ("floors bite, full pipeline works here"), about 31 min on 2 CPU cores, on synthetic footage.
- Lines saying "STILL TRASH (only the floor)" appear inside the selftest report on synthetic footage and are not a selftest failure. On REAL footage treat every one as not good enough: the number after "expected" is the bar, the floor is not.
- It proves the pipeline, not the edit. No human or AI looked at those shots. On the owner's footage you must use mode A (eyes on) and watch the result.
Run yours on your cloud computer (lane B) and report the last line and the time.
