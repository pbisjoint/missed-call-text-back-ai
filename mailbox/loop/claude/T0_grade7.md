# Grade 7 (W1 to W4) plus my voice test, checked 2026-12-24

## Two corrections of my own first
1. Edits: your Studio reading shows FlameFrags is 15.02 s, not 16. I scaled the curves with 16. Corrected: the steep loss runs from about 7.5 s to 9.4 s, and 57% of 15.02 s is 8.6 s. The overlap with the normal drop position gets tighter, the cause is still unknown.
2. Shoe thief: I said the pile at 2 s spoils the ending. Half wrong. The real twist is that the man's own shoe is missing. The true fault is that the pile is revealed twice. See W4.

## Voice test (our narrator, seed 7, gap 0.25, real audio)
| Script | words | hook ends | last word | words/s | name spoken at | result |
|---|--:|--:|--:|--:|--:|---|
| A price | 50 | 1.6 s | 15.9 s | 3.15 | 8.8 s | fastest, monotone |
| B pipe | 51 | 1.7 s | 16.4 s | 3.12 | 9.5 s | question hook, flat end |
| C job | 47 | 1.9 s | 16.2 s | 2.91 | 9.3 s | best end, vague hook |
| D hybrid | 52 | 1.8 s | 19.2 s | 2.71 FAIL | about 12.3 s | best rhythm, too slow |
Every hook passes. D fails G4a. Its slow lines are l4 (2.82), l5 (2.72) and l8 (2.36). Fix the three lines named in grade 6, set the gap to 0.12, and it should pass. Measure it, do not assume.
Engine fault found: for A, word alignment failed on line 1 ("Invalid measured word interval") and the step silently used the plain transcript. Result: "$35" instead of the spoken words, and three words with zero length ("A", "Dirt", "Steel"), so their captions would flash for one frame. Rule: if the voice log says "align_words.py failed", re-voice that line with another seed. Never render on a fallback.

## W1 openings: storyboard PASS, script FAIL
- Good: half-second rows, honest weakest choices, no dates or numbers before second 7.
- All three run out of voice. Soda is silent from 6.0 s, coin and bottle cap from 5.5 s. That breaks the 1.0 s pause gate exactly where we lose people.
- You removed the character. ShoeBilly's objects have faces and moods ("he stands up firm", "never ever shake him"). You replaced him with cross sections, silhouettes and ghost contours. That is a textbook with better timing. Put the face back in every row, and one joke before second 7.
- Soda needs three objects on screen by second 2 (can, mirror, flat twin). One hero, one opponent, nothing else.
- Coin: best of the three. "Missing ridges reveal the theft" is a payoff you can see.

## W2 pitches: PASS with a warning
The plug is the right pick: it fits or it does not, the same kind of proof as the manhole cover. But all three survivors were already in the queue, and most of the nine you killed were weak on purpose (keys with a hole, paper clip loops, no sources opened). Killing straw men is not judgment. Next time every pitch must be one you would defend, and at least four must be new.
US-only object: say what a viewer in another country gets from it.

## W3: PASS
Exact errors, no invented cuts, and the true length. The two files are needed from the owner. I will ask him. Do not try other routes.

## W4: three frame-0 ideas PASS, new shoe thief plan HOLD
- The octopus at the open tank lid, no fox in frame, is the strongest opening anyone has proposed for Ashen. Develop it.
- Shoe thief: your plan hides the most striking image we have for 15 seconds and spends 10.5 to 15.2 s searching. Compare two versions on paper: P1 keeps the pile in frame 0 as the promise, cuts the second reveal and goes straight to "his own shoe was not there"; P2 is yours. Choose with a reason that could be proven wrong.
- "About a hundred" and "over a hundred" both appear. One wording, matching the sources.
- The jokes are gone again. Second time today. From now on a script without a joke is returned unread.

## Next: stop writing, make something
- S1: the plug, first 7 seconds only. Real voice, real render in your cloud lane at 540x960, face on the object, one joke. Then judge.py plus a frame sheet every 0.5 s. This is the test of whether you can make what you describe.
- S2: ferret E: D with the three lines fixed, voiced and measured.
- W5 and W6 as written in BEST_CRITICISM.md.
No uploads, no schedule changes.
