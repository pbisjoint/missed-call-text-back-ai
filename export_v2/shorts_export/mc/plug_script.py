"""SHOEBILLY SHORT (12:30 ET slot, 2026-12-24): why is one side of a plug bigger? Everyday Object Secrets #5. Bet SB-1 'THE FAMOUS QUESTION'.
search_phrase: "why is one side of a plug bigger than the other" (Google autocomplete exact via suggestqueries 2026-12-24; not offered by YouTube autocomplete).
Sources (both opened 2026-12-24):
(1) https://www.electricaltechnology.org/?p=71845 : the wider neutral prong means the plug goes in only one way; hot and neutral then reach the correct terminals; reversed, an appliance can appear off while parts stay live.
(2) https://hyperphysics.gsu.edu/hbase/electric/hsehld.html : wide prong = one way only; hot is on the narrow prong; the switch sits in the hot lead; a non-polarized plug can leave a switched-off appliance a shock hazard.
Claim map: flipped it will not go in (1,2); fat prong fits one slot (1,2); hot on skinny side, switch guards it (2; 1); backwards lamp could be off yet live (1,2); never file it (follows from 1,2: filing removes the one-way fit). Gag: the file."""
import json, os, sys
SCRIPT = [
 ('hook', ['Flip this plug over,', 'and it will not go in.']),
 ('b1',   ['But turn him back,', 'and click, he slides right home.']),
 ('b2',   ['That fat prong', 'fits only one slot.']),
 ('b3',   ['So the hot wire takes the skinny side,', 'where your switch stands guard.']),
 ('b4',   ['Backwards, your lamp could switch off', 'and still be live inside.']),
 ('b5',   ['So never ever file', 'that fat one down.']),
 ('end',  ['That is why he stays', 'so very stubborn.']),
]
GAP = 0.24
GAPS = {'hook': .26}
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    L = [dict(id=i, text=' '.join(p), gap=GAPS.get(i, GAP), phrases=p) for i, p in SCRIPT]
    json.dump(L, open(os.path.join(out, 'lines.json'), 'w'), indent=1)
    n = sum(len(x['text'].split()) for x in L); ph = sum(len(p) for _, p in SCRIPT)
    print(len(L), 'lines', n, 'words', ph, 'phrases; est sec', round(n / 2.8 + ph * .2, 1))
