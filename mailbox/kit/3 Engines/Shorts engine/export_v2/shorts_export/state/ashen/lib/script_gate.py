"""SCRIPT GATE v4, 25 December 2026. python script_gate.py <script module, or a script.txt with one line per sentence or plain text>
FAIL only for what is really wrong: length, a call to subscribe, a question as the last line, the same words as an older script.
Everything else is a NOTE: the goat Short (his "insane quality", 64 words) has no "But" as its second sentence and would have failed the old gate.
Standard now: 24 s, 50 to 80 words, hook 5 to 18 words. GATE_LEN=long: the old 80 to 95 words. GATE_WORDS=60-70, GATE_HOOK=5 change it."""
import sys, re, importlib, glob, os
if len(sys.argv) < 2: sys.exit(__doc__)
HERE = os.path.dirname(os.path.abspath(__file__)); X = HERE if os.path.basename(HERE) == 'mc' else os.path.abspath(os.path.join(HERE, '..', '..', '..', 'mc')); sys.path.insert(0, X); name = sys.argv[1]
if name.endswith('.txt'): sents = [x.strip() for x in re.split(r'(?<=[.!?])\s+', open(name, encoding='utf-8').read().strip()) if x.strip()]
else: S = importlib.import_module(name); sents = [' '.join(p) for _, p in S.SCRIPT]
words = ' '.join(sents).split(); ok = True
def chk(c, msg):
    global ok
    print(('PASS ' if c else 'FAIL ') + msg); ok = ok and c
def note(c, msg): print(('PASS ' if c else 'NOTE ') + msg)
L24 = os.environ.get('GATE_LEN', '24') != 'long'  # 2026-12-16 compare report: ~24 s target, 27 s cap -> 58-80 words, hook 5-18 words
lo, hi = (50, 80) if L24 else (80, 95); hlo = 5 if L24 else 11
if os.environ.get('GATE_WORDS'): lo, hi = (int(x) for x in os.environ['GATE_WORDS'].split('-'))
hhi = 18
if os.environ.get('GATE_HOOK'): q = [int(x) for x in os.environ['GATE_HOOK'].split('-')]; hlo, hhi = q[0], q[-1] if len(q) > 1 else 18
if lo > hi or hlo > hhi: sys.exit('GATE_WORDS and GATE_HOOK: the small number first')
if len(sents) < 2: sys.exit('this script has fewer than two sentences')
chk(lo <= len(words) <= hi, f'words {len(words)} ({lo}-{hi})')
hook = len(sents[0].split()); chk(hlo <= hook <= hhi, f'hook {hook} words ({hlo}-{hhi})')
note(re.match(r"(but|you see|well|now|then|so)\b", sents[1].lower()) is not None, f'pivot sentence starts with a pivot word: "{sents[1]}"')
t_piv = len(sents[0].split()) / 2.9; plo = 1.5 if (L24 or os.environ.get('GATE_PIVOT')) else 4.5
note(plo <= t_piv <= 7.2, f'pivot lands at ~{t_piv:.1f}s ({plo}-7.2)')
txt = ' '.join(sents).lower()
chk(not re.search(r'in this town|\bsubscribe\b|\bfollow (me|us|for|this|the channel)\b|\blike and\b|comment below|watch till|\bpart 2\b', txt), 'no CTA / banned openers')
chk(not sents[-1].strip().endswith('?'), 'last line is a statement (payoff), not a question')
nums = [len(re.findall(r'\b(zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion|nineteen|\d+)\b', s.lower())) for s in sents]
note(sum(1 for n in nums if n) >= 1, f'has at least one hard number (sentences with numbers: {sum(1 for n in nums if n)})')
def grams(t):
    w = re.findall(r"[a-z0-9']+", t.lower()); return {tuple(w[i:i + 3]) for i in range(len(w) - 2)}
mine = grams(txt); worst = (0, '')
for f in glob.glob(os.path.join(X, '*_script.py')) + glob.glob(os.path.join(X, '..', 'pipeline', '*.py')):
    if os.path.basename(f).startswith(name) or 'script_gate' in f: continue
    try: o = grams(open(f, encoding='utf-8').read())
    except Exception: continue
    ov = len(mine & o) / max(1, len(mine))
    if ov > worst[0]: worst = (ov, os.path.basename(f))
chk(worst[0] < .05, f'3-gram overlap {worst[0]*100:.1f}% vs {worst[1]} (<5%)')
print('RESULT:', 'PASS' if ok else 'FAIL'); sys.exit(0 if ok else 1)
