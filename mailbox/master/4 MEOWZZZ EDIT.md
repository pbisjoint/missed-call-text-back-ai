# Meowzzz edit (Unstable SMP)
**Before anything: write down in one sentence WHO he is in this edit, in the owner's words, and check the finished plan against it.** The Wemmbu edit was ordered as "prime wemmbu when he was the invisible (the invis knight)". Five plans and 27 approved shots later nobody had put the empty armor into it, because the sentence stood in no file. His words: `Chats/HIS WORDS.md`.
**To beat:** `FlameFrags-vs-Whole-Unstable-V4-MEOWZZZ.mp4`. His words: "Holy absolute peak". Square, 24.0 s, 60 pictures a second, 1080x1080, 53,084,022 bytes, SHA-256 starts 272dc5b3. Then V5, measured closer to his samples.
Proof that people want it: his two edits are number 2 and 5 of all ShoeBilly videos (4,355 and 1,611 views).

**How his samples were measured, every number and every mistake:** `Port/Newest 24 December/Edits analysis` (two files). Read them before you change anything in the engine.

## Do it. The engine makes the edit, you are its eyes
```
python RUN.py edit setup "<folder with footage>" "<folder with songs>"
python RUN.py edit go                       # stops when YOU have to look. Do what work/RESULT.md says, run it again
```
1. **Footage: more is better than any effect.** 5 minutes or more, 3 songs or more, from different fights, 1080p. The engine refuses less.
   V4 and V5 were made from only 3.4 minutes and 2 songs: the AI of that chat overrode the minimum (`--owner-accepts-below-floor`) and said so. It shows, moments repeat. So do not lower the minimum, add his other footage.
   **A player's own recording never shows that player.** For the hero you need recordings made by others, or F5. Count first: 8 or more clear moments of the star from 4 or more fights, otherwise another star.
2. **Look honestly** at every sheet: full, shots, final. A back instead of a face, a cut-off head, a boring shot: drop it.
3. **The drop sits on the hero's FACE**, exactly where the pre-chorus becomes the chorus.
4. **From the second look on: `python RUN.py edit fix`, never `edit go` again.** `edit go` plans all shots new after every rejected one: on 24 December 19 of 25 shots were approved and 1 of 25 was still there one version later. And `"drop": true` forbids the whole moment, also its good half. `edit fix` keeps approved shots exactly as they are and swaps only the bad ones.
   - Bad shot: `"ok": false` and why. No `"drop"`.
   - Good shots of older versions: `edit fix --learn <plan.json of version 1> <plan.json of version 2> ...`. **Always ALL older versions, not only the last one.** On 24 December the best chorus shots of the Wemmbu edit lay forgotten in version 1, and the edit was called "blocked, needs more footage" although every place could be filled.
   - Keep `work/shots.json`, `work/review/shots_index.json` and every old `plan.json`. They are the memory of what you approved.
   - `edit fix --look` measures every shot: is the hero tracked, how much of the height does he fill. Under 45% nobody sees him on a phone, over 88% head and legs are gone (8 of 9 such shots were rejected).
   - It says MORE FOOTAGE: first check that all older versions were learned. Then get more footage. Never fill up with weak shots, never lower a minimum.
   - `edit fix --pin 0:K05_00327:33.85`: YOUR eyes choose what stands in a place (place : moment : second). Place 0 is the first second: his biggest face or his biggest hit. The tool alone picked his back.
   - **A new clip in the middle of a repair:** `edit add "<clip.mp4>" marks.json`, then `edit fix --pin`. No new plan, no approved shot is lost. marks.json: moments with a box, the form stands in `Kit/2 Tools/add_footage.py`. A character on pure black: the engine never shows near-black pictures, put light behind him first (`violet_light.py` in the package KNIGHT INTRO).
   - In the calm first half nothing is cut out, so a weak cut-out does not matter there. In the chorus it does.
   - The engine folder may be moved now (other cloud, his computer): `edit fix` carries all verdicts over. Before 25 December 2026 they were silently lost.
   - The engine calls a picture with little contrast "blank". Grey stone or fog behind a hero you marked and rated 4 or 5 is not blank, `edit fix` knows that (dark pictures and menus stay out).
   - **The hook bar covers faces, and the engine's review sheets leave the bar out.** A hook in two lines hides the top fifth of the picture for the first 6 seconds. On 25 December 2026 the crown and both eyes of the best face of the Wemmbu edit stood behind it, and nobody had seen it on any sheet. `edit fix` slides the picture down under the bar until the head is free, brings it back while the bar leaves, and shows the bar on the sheets. `edit go` does not. So: after the render look at the first 7 seconds at full size, and run `edit fix` once even if every shot was approved.
   - **Colours.** In his samples about 1 chorus shot in 5 stands in pale fog, that makes the dark ones hit harder, and no two neighbours have the same colour. `edit fix` mixes the colours behind him itself since 25 December 2026 (before that a repair left 9 of 17 purple, behind a purple man). A repair that is already running: `edit fix --colours` once, approved shots stay. **Everything approved already? Then that changes nothing** (tested on the real Wemmbu plan, 27 of 27 approved, 13 of 17 purple or magenta): `edit fix --colours all`, only the colour behind him changes, moment and cut stay, you look at the changed ones once more. Your eyes know better: `edit fix --colours 14:blue 11:fog` (place:colour, places from 0). Never reject a good shot because of its colour, that throws the moment away. A shot with "keep_because" keeps the look you saw. Purple man on purple, pink face on pink: reject, however clean the cut-out is.
   - **The hearts and the hotbar of the person who filmed are a fault too.** Four shots of the Wemmbu edit were rejected for them. `edit fix` frames every new shot so that they stay out at the bottom, prefers shots without them, and `edit fix --look` marks them HOTBAR. It also refuses a picture in which something stands in front of him (cut-out under 0.15), in the calm first half too.
   - After a repair `out/UPLOAD.txt` is written new for the hook that is really in the video. Before that it kept the title of the old hook.
5. It is finished when it prints REPAIR DONE (or AUTO DONE at the very first try). Hand over `out/edit_1440.mp4` and `out/UPLOAD.txt`.
6. Compare the four chorus numbers:

| | His samples | V4 | V5 |
|---|---|---|---|
| Brightness | 99 | 83 | 97 |
| Shot length, middle | 0.53 s | 0.38 s | 0.45 s |
| Blurred pictures | 40% | 27% | 42% |
| Colour strength | 134 | 172 | 155 |

## What it looks like
White hook bar at the top with a fact ("WHOLE UNSTABLE SMP AGAINST FLAMEFRAGS") | calm, dark, real colours, army first, then the hero alone | still for 0.4 s | drop | one character big, cut out cleanly on a strong colour, about 1 in 5 in pale blue fog, runs of 4 to 6 fast cuts, then a medium one, then an army | speed in every chorus shot: fast, slow, fast | red letters fly in and flash on the last cut | loop. Only the song, no game sound.

## How it became the champion (from the old chat, version by version)
| Version | What was wrong before | What was changed |
|---|---|---|
| V0 "FlameFrags How It Ends" | "This is TRASH also remove the watermark name bro wth more frame analysis and far more frame rate" | all 10 samples measured at 60 pictures a second. 18.6% doubled pictures repaired with real in-between pictures, one big hook line, less turning (from 5.1 to about 1.3 degrees per picture), shorter shots in the build |
| V2 | random rainbow of colours | one colour theme per hero (FlameFrags red, purple accent). His back, static, then his FACE on the drop. Characters bigger, sky glows, ground dim. Every shot pushes and tilts a little. Fast runs, then an army to breathe. 2.0 to 2.15 cuts a second |
| V3 | shots moved without a system | 278 cuts of the samples measured: shots fly in from the side and leave up, down, diagonal, spinning. Bent picture in fast moves, dark pixel bits. Players found by their name tags |
| V4 **"Holy absolute peak"** | messy cut-outs, weak chorus | cleaner cut-outs, nearly every chorus shot a clear character with new faces, red MEOWZZZ letters that flash on the last cut |
| V5 | too dark, cuts too short | pale fog shots, streaking backgrounds with a sharp character, speed ramps, cut-outs 0.1 s late repaired, broken cut-outs swapped by itself, sharp first picture and shorter first shot, 1440p copy |
Every step went the same way: put it beside his samples, measure, fix the biggest differences, all at once. That is how V6 is made too.
Other numbers of the samples: cuts before the drop about 1 a second, after it 1.4 to 2.8. Camera movement three times stronger after the drop. A dark dip before the drop in 5 of 10. 0 to 9 flashes. Length 15.7 to 33.2 s, drop at 41 to 84%, middle 57%.
Known weakness: without eyes the engine cannot tell a face from a back.

## What failed (do not repeat)
Eight edits (E1 to E8) with own rules: upright format, one single fight, no hook bar, own crops. "tf was that edit test about". The engine unchanged is the start. Better means: better footage, better faces, better hook, better song, then a better engine, tested against V4 side by side.

## Rights
He arranges footage and song rights himself before anything is posted. The files stay on his computer, never on a public page. Credit both in the description.
