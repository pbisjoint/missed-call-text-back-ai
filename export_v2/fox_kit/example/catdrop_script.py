"""FOX-TRIAL 1 of 2 (ShoeBilly, publishes 2026-12-26 18:30 ET): Operation Cat Drop. Pack L2, REVISED BEATS.
Sources opened 2026-12-24:
(1) NLB BiblioAsia https://biblioasia.nlb.gov.sg/history/2024/4/cats-rats-parachute-malaya/ : 17 Mar 1960, RAF Beverley parachuted 23 cats in wicker baskets into Bario's padi fields; rats plaguing crops; at least 30 cats asked for, 23 found; landed in the middle of the zone.
(2) Borneo Post https://www.theborneopost.com/2014/02/09/the-great-sarawak-cat-drop/ : 1960, 23 cats in wicker baskets, RAF Beverley, rats had destroyed Bario's food supplies.
(3) Wikipedia https://en.wikipedia.org/wiki/Operation_Cat_Drop : 1960, RAF, parachute, 23 cats; '14,000' apocryphal; 'recruitment' for 30 cats; DDT link not confirmed.
(4) Discover Wildlife https://www.discoverwildlife.com/animal-facts/operation-cat-drop-borneo : '30 flying cats' recruitment, 23 delivered, wicker baskets on parachutes, RAF Beverley.
Not said (one source or disputed): rats all gone afterwards, survival of every cat, DDT story, 14,000. Comedy (not facts): the fox."""
import json, os, sys
SCRIPT = [
 ('hook', ['In 1960, the RAF', 'dropped 23 cats out of a plane.']),
 ('b1',   ['So down they floated,', 'in little wicker baskets.']),
 ('b2',   ['Why? Rats were eating', "a village's crops in Borneo."]),
 ('b3',   ['They wanted 30 cats.', 'They could only find 23.']),
 ('b4',   ['The drop landed right on target,', 'and the rat patrol reported for duty.']),
 ('end',  ['The fox is still working', 'on his landing.']),
]
SAY = {'hook': 'In nineteen sixty, the R.A.F. dropped twenty-three cats out of a plane.', 'b3': 'They wanted thirty cats. They could only find twenty-three.'}
GAP = 0.25
GAPS = {'hook': .25, 'b1': .35, 'b3': .25, 'b4': .30}
if __name__ == '__main__':
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    L = [dict(id=i, text=' '.join(p), gap=GAPS.get(i, GAP), phrases=p, **({'say': SAY[i]} if i in SAY else {})) for i, p in SCRIPT]
    json.dump(L, open(os.path.join(out, 'lines.json'), 'w'), indent=1)
    n = sum(len(x['text'].split()) for x in L); print(len(L), 'lines', n, 'words; est sec', round(n / 2.8 + 1.6, 1))
