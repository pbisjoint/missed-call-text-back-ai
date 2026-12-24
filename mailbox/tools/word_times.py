"""word_times.py <voice.wav or film.mp4> <script.txt | timings.json | words.json> <out folder>     exact word times. Runs offline, needs: pip install pocketsphinx
word_times.py --fix <voice folder of the Shorts engine>     the same for an engine folder, only the times in words.json change
Whisper is good at WHICH words are spoken and weak at WHEN: in the staple Short (24 Dec 2026) it put 'slides' 0.23 s too early, the whole last scene was cut to that wrong time,
and the picture was already gone when the voice said it. This tool knows the script and only looks for WHEN (forced alignment). Writes words.json [{w,s,e}] and timings.json for captions.py.
Tested on 24 Dec 2026 with 36 clean lines of 11 voices joined in ten different orders at known times: 356 of 360 line starts within 50 ms, middle error 5 ms, the worst 0.54 s.
So look at the film once anyway. In a finished film with effects it is less sure: give it the voice alone.
Check of the result: it stops if a word is missing or if the script does not fit the voice, and prints words that start in silence."""
import sys, os, re, json, subprocess
import numpy as np
LETTER = {"0": "zero", "1": "one", "2": "two", "3": "three", "4": "four", "5": "five", "6": "six", "7": "seven", "8": "eight", "9": "nine"}
def number(n):
    one = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); ten = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()
    if n < 20: return [one[n]]
    if n < 100: return [ten[n // 10]] + ([one[n % 10]] if n % 10 else [])
    if 1100 <= n < 2100 and n % 1000 >= 10: return number(n // 100) + (["hundred"] if n % 100 == 0 else (["oh"] if n % 100 < 10 else []) + number(n % 100))
    if n < 1000: return [one[n // 100], "hundred"] + (number(n % 100) if n % 100 else [])
    if n < 1000000: return number(n // 1000) + ["thousand"] + (number(n % 1000) if n % 1000 else [])
    return [LETTER[c] for c in str(n)]
def spoken(w):
    w = w.replace("’", "'"); out = []
    for p in re.findall(r"[A-Za-z']+|\d[\d,]*", w): out += number(int(p.replace(",", ""))) if p[0].isdigit() else [p.lower().strip("'")]
    return [p for p in out if p]
def guess(w):                                                   # rough sounds for a word the dictionary does not know. Only its place matters, not its beauty
    T = [("tion", "SH AH N"), ("sch", "SH"), ("tch", "CH"), ("igh", "AY"), ("sh", "SH"), ("ch", "CH"), ("th", "TH"), ("ph", "F"), ("ck", "K"), ("ng", "NG"), ("qu", "K W"), ("wh", "W"), ("ee", "IY"), ("ea", "IY"), ("oo", "UW"), ("ou", "AW"), ("ow", "OW"), ("ai", "EY"), ("ay", "EY"), ("oa", "OW"), ("er", "ER"), ("ar", "AA R"), ("or", "AO R"), ("a", "AE"), ("b", "B"), ("c", "K"), ("d", "D"), ("e", "EH"), ("f", "F"), ("g", "G"), ("h", "HH"), ("i", "IH"), ("j", "JH"), ("k", "K"), ("l", "L"), ("m", "M"), ("n", "N"), ("o", "AA"), ("p", "P"), ("r", "R"), ("s", "S"), ("t", "T"), ("u", "AH"), ("v", "V"), ("w", "W"), ("x", "K S"), ("y", "IY"), ("z", "Z")]
    w = re.sub(r"(.)\1", r"\1", re.sub("[^a-z]", "", w)); w = w[:-1] if len(w) > 3 and w[-1] == "e" else w; o = []
    while w: k, p = next((k, p) for k, p in T if w.startswith(k)); o.append(p); w = w[len(k):]
    return " ".join(o)
def load_text(p):
    if p.endswith(".json"):
        J = json.load(open(p, encoding="utf-8")); return [x["text"] for x in J] if "text" in J[0] else [" ".join(x["w"] for x in J)]
    return [l.strip() for l in open(p, encoding="utf-8") if l.strip()]
def align(audio, lines):
    from pocketsphinx import Decoder
    a = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", audio, "-ac", "1", "-ar", "16000", "-f", "s16le", "-"]), np.int16)
    W = [{"w": w, "line": i, "p": spoken(w)} for i, l in enumerate(lines) for w in l.split()]
    for x in W[:]:
        if not x["p"]: W[W.index(x) - 1]["w"] += " " + x["w"]; W.remove(x)      # a lonely dash belongs to the word before it
    PAD = 4800; b = np.concatenate([np.zeros(PAD), a, np.zeros(PAD)]) + np.random.default_rng(1).normal(0, 6, len(a) + 2 * PAD); b = np.clip(b, -32768, 32767).astype(np.int16)      # perfect digital silence confuses it: add noise nobody hears
    need = sum(len(x["p"]) for x in W)
    for opt in ({}, {"beam": 1e-60, "pbeam": 1e-60, "wbeam": 1e-40}, {"beam": 1e-80, "pbeam": 1e-80, "wbeam": 1e-60}, {"lw": 2.0}, {"beam": 1e-100, "pbeam": 1e-100, "wbeam": 1e-80}):
        d = Decoder(samprate=16000, loglevel="FATAL", **opt); new = [p for x in W for p in x["p"] if d.lookup_word(p) is None]
        for p in dict.fromkeys(new): d.add_word(p, guess(p), True)
        d.set_align_text(" ".join(p for x in W for p in x["p"])); d.start_utt(); d.process_raw(b.tobytes(), full_utt=True); d.end_utt()
        G = [s for s in (d.seg() or []) if not re.match(r"^(<|\(NULL|\[|\+)", s.word)]
        if len(G) == need: break
    else: sys.exit(f"only {len(G)} of {need} words found. Is the script exactly what the voice says?")
    k = 0
    for x in W: q = G[k:k + len(x["p"])]; k += len(x["p"]); x["s"], x["e"] = round(max(0, q[0].start_frame / 100 - PAD / 16000), 3), round(min(len(a) / 16000, (q[-1].end_frame + 1) / 100 - PAD / 16000), 3)
    x = a.astype(float); e = np.sqrt(np.convolve(x * x, np.ones(160) / 160, "same")[::80]); db = 20 * np.log10(e + 1); quiet = db < np.percentile(db, 90) - 32       # every 5 ms: is it silent?
    last = 0
    for k, (p, q) in enumerate(zip(W, W[1:])):                  # a real pause is visible in the sound: the word before ends where it begins, the next word starts where it ends
        lo, hi = int((p["s"] + p["e"]) / 2 * 200), int((q["s"] + q["e"]) / 2 * 200) + 1; best = (0, 0); st = None
        for i in range(lo, min(hi, len(quiet)) + 1):
            if i < min(hi, len(quiet)) and quiet[i]: st = i if st is None else st
            elif st is not None: best = max(best, (i - st, st)); st = None
        n, a0 = best
        if n < 24 or a0 <= lo or a0 + n >= hi: continue
        p["e"], q["s"] = round(a0 / 200, 3), round((a0 + n) / 200, 3); before = W[k - 1] if k else None
        glued = before and last != k and (p["e"] - p["s"] < .045 or before["w"][-1] in ".!?" and p["w"][-1] not in ".!?,;:")     # a pause sits at the full stop, not after the first word of a sentence
        last = k + 1
        if glued and q["e"] - q["s"] > .1: before["e"] = p["e"]; p["s"] = q["s"]; p["e"] = q["s"] = round(p["s"] + max(.04, min(.12, .35 * (q["e"] - q["s"]))), 3)
    return W, a, list(dict.fromkeys(new))
def fix(vo):
    """engine folder with vo.wav, words.json, lines.json, timings.json: only the times in words.json change. Any doubt: nothing changes, and the reason is printed. Never stops the engine"""
    f = os.path.join(vo, "words.json"); J = json.load(open(f, encoding="utf-8"))
    try:
        try: import pocketsphinx
        except ImportError: subprocess.run([sys.executable, "-m", "pip", "install", "-q", "pocketsphinx"], check=True)
        W, a, new = align(os.path.join(vo, "vo.wav"), [" ".join(x["w"] for x in J)])
        if [x["w"] for x in W] != [x["w"] for x in J]: raise ValueError("the words do not fit together")
        T = json.load(open(os.path.join(vo, "timings.json"), encoding="utf-8")); L = [(t["start"] - .15, t["end"] + .15) for t in T]
        n = 0; far = []; out = [dict(x) for x in J]
        for o, w in zip(out, W):
            home = next((l for l in L if l[0] <= (o["s"] + o["e"]) / 2 <= l[1]), None)
            if home and home[0] <= w["s"] and w["e"] <= home[1]: far.append(abs(w["s"] - o["s"])); o["s"], o["e"] = w["s"], w["e"]; o.update({k: o[v] for k, v in (("start", "s"), ("end", "e")) if k in o})
            else: n += 1
        if n > len(J) * .2 or any(b["s"] < a_["s"] for a_, b in zip(out, out[1:])): raise ValueError(f"{n} words fall out of their line")
    except Exception as e: print("word times stay as Whisper heard them:", e); return
    json.dump(J, open(os.path.join(vo, "words_whisper.json"), "w", encoding="utf-8"), indent=1); json.dump(out, open(f, "w", encoding="utf-8"), indent=1)
    print(f"exact word times: {len(far)} of {len(J)} words measured in the sound, moved by {1000 * float(np.median(far)):.0f} ms in the middle, {1000 * max(far):.0f} ms at most")
if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "--fix": fix(sys.argv[2]); sys.exit(0)
    if len(sys.argv) < 4: sys.exit(__doc__)
    lines = load_text(sys.argv[2]); lines = [s for l in lines for s in re.split(r"(?<=[.!?])\s+", l) if s]; W, a, new = align(sys.argv[1], lines); out = sys.argv[3]; os.makedirs(out, exist_ok=True)
    bad = [x["w"] for x in W if x["e"] - x["s"] < .025]; pace = len(W) / (len(a) / 16000)
    if not .8 < pace < 6: sys.exit(f"{pace:.1f} words a second: this script does not belong to this voice. Nothing written")
    rms = lambda s, e: 20 * np.log10(np.sqrt((a[int(s * 16000):max(int(e * 16000), int(s * 16000) + 160)].astype(float) ** 2).mean()) + 1); top = np.percentile([rms(x["s"], x["e"]) for x in W], 80)
    quiet = [(x["w"], x["s"]) for x in W if rms(x["s"], x["e"]) < top - 30]
    json.dump([{"w": x["w"], "s": x["s"], "e": x["e"]} for x in W], open(os.path.join(out, "words.json"), "w"), indent=1)
    json.dump([{"text": l, "start": min(x["s"] for x in W if x["line"] == i), "end": max(x["e"] for x in W if x["line"] == i)} for i, l in enumerate(lines)], open(os.path.join(out, "timings.json"), "w"), indent=1)
    print(len(W), "words.", "Not in the dictionary, place is less exact:" if new else "", ", ".join(new), "| in silence:", quiet or "none"); bad and print("very short, look at them:", bad)
