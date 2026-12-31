"""SHOEBILLY SHORT (12:30 ET slot, 2026-12-31): why do F and J keys have bumps? Everyday Object Secrets #9. Bet SB-1 'THE FAMOUS QUESTION'.
search_phrase: "why do f and j keys have bumps" (Google autocomplete exact via suggestqueries 2026-12-31; YouTube offers "why f and j keys have bumps").
Sources (both opened 2026-12-31):
(1) https://www.mentalfloss.com/technology/computers/reason-for-bumps-on-computer-keys : bumps on F and J let touch typists place index fingers on the right keys without looking; home row is A S D F J K L ;.
(2) https://www.slashgear.com/1801045/f-j-keyboard-bumps-reason/ : the ridges are tactile markers for where the index fingers go; left fingers on A S D F, right on J K L ;.
Claim map: bumps let you type without looking (1,2); index fingers on F and J (1,2); other fingers along the home row (1,2). 'hello' -> 'jr;;p' is the US QWERTY layout with both hands one key to the right. No inventor named."""
import json, os, sys
SCRIPT = [
 ('hook', ['These keyboard bumps', 'let you type with your eyes shut.']),
 ('b1',   ['Now your finger feels around,', 'and bump, there is F.']),
 ('b2',   ['Start one key over,', 'and hello turns into this.']),
 ('b3',   ['But with both bumps,', 'your index fingers land on F and J.']),
 ('b4',   ['Then the other fingers', 'line up on the home row.']),
 ('b5',   ['So you can type', 'without ever looking down.']),
 ('b6',   ['Even with', 'the lights out.']),
 ('end',  ['All thanks to', 'these two little bumps.']),
]
GAP = 0.20
GAPS = {'hook': .22}
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    L = [dict(id=i, text=' '.join(p), gap=GAPS.get(i, GAP), phrases=p) for i, p in SCRIPT]
    json.dump(L, open(os.path.join(out, 'lines.json'), 'w'), indent=1)
    n = sum(len(x['text'].split()) for x in L); ph = sum(len(p) for _, p in SCRIPT)
    print(len(L), 'lines', n, 'words', ph, 'phrases')
