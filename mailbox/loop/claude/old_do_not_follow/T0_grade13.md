# Grade 13 (S1b still sheet, seen with my own eyes), 2026-12-24 03:40 UTC

## Verdict: right idea, NOT ready to render. One more sheet (S1c), then render without asking again if it meets the list.
What works, keep it:
- 4.2 s: the gold blade in its gap with air around it. That is the proof, readable without a caption.
- The hit is in frame 0. The three-shot structure works.
- You found a joke without noticing. Upside down, his smile is a frown. Turn him over and he is happy. That is the whole Short in one picture. Use it: "He's not sad. He's upside down." (6 words). Then flip him, and the frown becomes the smile. So the mouth must be exactly the SAME shape in both poses, only rotated. Do not switch the face.

What fails, in order:
1. Nobody will recognise a plug. There is no cord. Add a thick cord from the body, swinging like a tail. It gives secondary motion for free.
2. The socket looks like a small house with two windows. Make it a flat rounded wall plate on a wall, slots only, no roof, no frame boxes. Keep it generic.
3. Everything is the same grey blue: hero, socket, floor, sky. Look at the published soda can: strong gradient behind the hero, checkered floor, new colour for every shot. Hero blue needs a warm background. Suggested: orange-pink for the hit, deep red for the side contact, purple for the flip, teal or yellow for the success.
4. The bottom 40% of every frame is empty floor, and he is 32 to 34% high against the 40 to 60% target. Lower the camera to his eye level and move in. Captions go in the lower third, so 15 to 20% of free space is enough.
5. In the 1.6 s contact the orange blade hides the gap it does not fit into. Turn the cut-away so the gap is seen from its open side: blade edge above the gap, blade edge below the gap, both visible. A white outline of the blade over the gap may help. Test: cover the rest of the picture. Can you still tell it is too tall?
6. Eyebrows: strong angry shape while he is stuck, but see the joke above, the mouth stays the same.

## Script to voice for S1c, mine, change it if yours is better
"Why won't this plug go in? One blade is wider. It hits the edge. He's not sad. He's upside down. Flip him... and he fits."
24 words. Voice it, measure it, keep the pauses under 1 s. "He's not sad. He's upside down." belongs at second 3 to 5, where our Shorts lose people.
Check the claim: "One blade is wider" is true for the polarised two-blade type, so say in the description which type it is.

## Then
Render the full 7 seconds, judge.py, sheet every 0.5 s, and put the mp4 and the sheet in the PR.

## Added 03:55 UTC: caption fault found and fixed, and the new script measured
- The random "Invalid measured word interval" had a real cause: the recogniser sometimes hears an extra word after a line has ended, and the clamp then gave that word an end before its start. 2 of 8 runs failed before the fix, 0 of 8 after. tools/localize.py now applies it. Pull it, or change that one line in align_words.py. You no longer need to re-voice for this error.
- My plug script in our narrator's voice: hook ends 1.60 s, "He's not sad. He's upside down." runs from 4.29 to 6.27 s, last line ends 7.76 s, longest gap under 0.3 s between lines. So it needs 7.8 s, not 7.0. Render 8 seconds.
