# Meowzzz edits (Unstable SMP)
## THE CHAMPION. His words about it on 22 December 2026: "Holy absolute peak"
`FlameFrags-vs-Whole-Unstable-V4-MEOWZZZ.mp4`, then V5 (`...-V5-MEOWZZZ-1440.mp4`), both made by the engine TXT from `FlameFrags-Footage-and-Full-Music.zip` (19 clips, 3.4 minutes, 2 songs). That is below the engine's own minimum (5 minutes, 3 songs). The AI of that chat overrode the minimum for it and said: more clips would help more than any new effect. So: engine as it is, but with more of his footage.
What it looks like: **square 1:1**, about 24 s | white **hook bar** at the top, black heavy capitals ("WHOLE UNSTABLE SMP AGAINST FLAMEFRAGS") | build: real colours, dark, calm, **army and wide shots first, then the hero alone** | static in the last 0.4 s, **drop on the hero's face, exactly where the pre-chorus becomes the chorus** | chorus: **one character big and cut out cleanly on strong solid colours**, 1 in 5 pale fog, runs of 4 to 6 fast cuts, then one medium, then an army shot | end: red letters MEOWZZZ fly in, flash on the last cut, loop | sound: only the song.
| Measured in the chorus | His samples | V4 | V5 |
|---|---|---|---|
| Brightness | 99 | 83 | 97 |
| Shot length, middle | 0.53 s | 0.38 s | 0.45 s |
| Blurred frames | 40% | 27% | 42% |
| Colour strength | 134 | 172 | 155 |
**How to make one: the engine, unchanged.** `python scripts/auto.py --watermark meowzzz` with footage and songs in `input/`. The AI only rates the sheets. After the first look only `python RUN.py edit fix`: it keeps the approved shots (see guide 4). It does not invent its own cut, its own format or its own rules.
What V5 still lacked: more footage (it repeats moments) and sometimes the drop lands on the hero's back. That is where "better" starts, nowhere else.
**Everything below this line is OLD.** On 24 December two AIs wrote their own rules here (upright format, one single fight, no hook bar, own crops) and made E1 to E8. The owner: "tf was that edit test about". Do not use them against the engine.

---
## OLD NOTES
Made only with the engine file `3 Engines/Meowzzz engine/UNSTABLE_SMP_EDIT_ENGINE_ALL_IN_ONE.txt`. Follow its own instructions. Settings go in `config/user.json`, never in protected files.
Watermark: meowzzz.

## Before the first edit on a new computer
`python scripts/doctor.py`, then `python tests/selftest.py`. Both must say PASS. The self-test takes about 30 minutes on a weak machine. A PASS means the machine works, not that an edit is good. If an AI is not allowed to run the self-test (it makes test music), the owner runs it himself.

## What we measured on two published edits (4,355 and 1,611 views, 15.0 s each)
- The first 7 seconds hold people as well as our best Shorts.
- The song drop is at 6.9 and 6.6 s. People stay through it.
- They leave at 7.5 to 9.4 s, 12 to 18% per second. There the edits show 3 to 6 new places at 0.27 s each and the star of the edit is gone.
- **Wrong idea, do not repeat it:** "the drop is too late". Changing `drop_frac` is not the fix.

**The star is almost never there (ChatGPT looked through all 900 pictures of the 15 s FlameFrags edit, 24 Dec 2026).** 21 parts, FlameFrags clearly visible in 2 of them. After the drop he is there 17% of the time, once, and that is the opening picture again. The title promises him, the edit shows his enemies. This fits the loss at 7.5 to 9.4 s (DATA for one edit, reason LIKELY).
**New minimum:** the person in the title is recognisable in at least 70% of the time after the drop, and in every part that is longer than 0.6 s. A name on the picture of somebody else does not count. The same portrait twice does not count twice. Before cutting: make a list "file, second, star recognisable yes or no". Fewer than 8 good star moments in the footage = other star or other story, not other effects.

**First star version (24 Dec 2026): star visible 75% after the drop, and still not enough.** Four dead seconds at the start (fog, a chest plate without a face), six places after the drop, no end. So the rule has two halves: the star is there, AND it is one fight in which every shot changes who is winning. Frame 0 is his best face. The hotbar is completely in or completely out. Hearts are a clock: under 3 hearts just before the drop.

**The skeleton that works (E1, 24 Dec 2026):** 0.0 his best face, close | 1.0 the arena, he is alone | 3.0 somebody nearly dies | 5.5 they stand face to face | 6.917 drop: one fight, 1.6 s without a cut | to 12 hit, answer, hit in the same place | 13 he burns and stands | 14 the face again, runs into 0.0. Then the craft on top: strongest 12 beats within 1 frame of a hit, slow before and fast through the swing, 2 to 3 frames of stop on contact, small push and shake, game sounds under the song. A story without craft is a let's play with music. Craft without a story was our old edits.

## Rules for the next edit
1. The first three shots after the drop show the SAME star as the hook, face or name tag readable, 0.45 s or longer each, one continuing action: he swings, it lands, someone falls. (GUESS, this is the running test)
2. The first big hit lands exactly on the drop.
3. New places only from the fourth shot after the drop.
4. No shot from before the drop comes back after it.
5. The last 1.5 s shows something new.
6. The hook names one person and one threat.
How we know if it works: loss between 0.5 and 2.5 s after the drop. Old edits 12 to 18% per second. Good is under 8%.

## Where to post
Not on ShoeBilly and not on Ashen. They are built on other creators' footage, and that is the likeliest reason Ashen lost its reach. Credit the footage and the song in the description. Claims are possible: check the song's permission first.
His reference style: ten edits by one creator, measured in the engine's `config/reference_fingerprint.json` (15.7 to 33.2 s long, drop at 41 to 84% of the length).
