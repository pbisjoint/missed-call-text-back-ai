"""SHOEBILLY SHORT (12:30 ET slot, 2026-12-26): what does the arrow on the fuel gauge mean? Everyday Object Secrets #7. Bet SB-1 'THE FAMOUS QUESTION'.
search_phrase: "what does the arrow on the fuel gauge mean" (Google autocomplete exact via suggestqueries 2026-12-26; not offered by YouTube autocomplete).
Sources (both opened 2026-12-26):
(1) https://www.motor1.com/features/804101/what-fuel-gauge-arrow-means/ : the arrow shows which side the fuel filler door is on; common from the late 1980s / early 1990s; some older cars have no arrow; the hose on the pump icon is not a universal rule.
(2) https://slate.com/culture/2012/05/dashboard-gas-gauge-arrows-what-do-they-indicate.html : the arrow points to the side with the filler cap; vast majority of new cars have it (Consumer Reports engineer); on older cars the hose part of the icon only sometimes showed the side.
Claim map: points to the gas cap side (1,2); most newer cars (2; 1: common); common around 1990 (1); the hose drawing can fool you (1,2, hedged). Gags: the snapping hose and the wrapped-up car (fiction, clearly a cartoon)."""
import json, os, sys
SCRIPT = [
 ('hook', ['This car ignored the tiny arrow', 'on its gas gauge.']),
 ('b1',   ['But that arrow points', 'to the side with the gas cap.']),
 ('b2',   ['So he swings around,', 'and click, it fits.']),
 ('b3',   ['Most newer cars have one,', 'pointing left or right.']),
 ('b4',   ['It got common', 'around nineteen ninety.']),
 ('b5',   ['And that little hose on the pump picture', 'can fool you.']),
 ('b6',   ['He trusted the hose drawing.', 'Twice.']),
 ('end',  ['So trust the arrow,', 'or end up like this.']),
]
GAP = 0.20
GAPS = {'hook': .24}
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    L = [dict(id=i, text=' '.join(p), gap=GAPS.get(i, GAP), phrases=p) for i, p in SCRIPT]
    json.dump(L, open(os.path.join(out, 'lines.json'), 'w'), indent=1)
    n = sum(len(x['text'].split()) for x in L); ph = sum(len(p) for _, p in SCRIPT)
    print(len(L), 'lines', n, 'words', ph, 'phrases')
