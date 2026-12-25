"""SHOEBILLY SHORT (12:30 ET slot, 2026-12-25): why do microwave doors have holes? Everyday Object Secrets #6. Bet SB-1 'THE FAMOUS QUESTION'.
search_phrase: "why do microwave doors have holes" (Google autocomplete exact via suggestqueries 2026-12-25; not offered by YouTube autocomplete).
Sources (both opened 2026-12-25):
(1) https://www.mentalfloss.com/science/physics/mesh-grate-microwave-purpose : microwaves cannot fit through the holes and bounce back in; about 12 cm long; light waves are small enough to pass; the grating is there for your protection.
(2) https://www.sciencing.com/1834813/whats-mesh-inside-microwave-door-function-explained : metal mesh reflects microwaves back inside; wavelength 4.8 in; visible light passes through; mesh is there for consumer safety.
Claim map: holes keep the waves in (1,2); too big to fit (1; 2); about 12 cm (1; 2: 4.8 in); bounces back (1,2); light passes, you see the food (1,2); screen protects you (1,2). Gag: the light costume (fiction, clearly a cartoon)."""
import json, os, sys
SCRIPT = [
 ('hook', ['Those holes in your microwave door', 'are keeping a prisoner inside.']),
 ('b1',   ['But this wave is way too fat', 'to squeeze through.']),
 ('b2',   ['He is about twelve centimeters long,', 'so bonk, back he goes.']),
 ('b3',   ['Light is tiny,', 'so it slips right out', 'and shows you your popcorn.']),
 ('b4',   ['He even dressed up as light.', 'Nice try.']),
 ('b5',   ['So that dotted screen', 'is your bodyguard.']),
 ('end',  ['Now he just sulks,', 'and keeps on trying.']),
]
GAP = 0.22
GAPS = {'hook': .24}
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    L = [dict(id=i, text=' '.join(p), gap=GAPS.get(i, GAP), phrases=p) for i, p in SCRIPT]
    json.dump(L, open(os.path.join(out, 'lines.json'), 'w'), indent=1)
    n = sum(len(x['text'].split()) for x in L); ph = sum(len(p) for _, p in SCRIPT)
    print(len(L), 'lines', n, 'words', ph, 'phrases; est sec', round(n / 2.8 + ph * .2, 1))
