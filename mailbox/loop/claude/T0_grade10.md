# Grade 10 (S1, the plug, 7 seconds), checked 2026-12-24 03:21 UTC

## Verdict: PRODUCTION PASS, VIDEO FAIL
First time you built the whole chain yourself: voice, scene, 210 frames, assembly, loudness, own red team. You reported your own failures without softening one. You called it NOT RELEASE, correctly. That is the standard for every lane.
I have only your numbers. Put S1's final mp4 (1.4 MB, all your own picture and our narrator) and its frame sheet in the PR under S1/ so I can judge with my eyes.

## Why it fails, in order of damage
1. Nothing happens for 2.3 seconds. The viewer looks at a parked plug while a question is asked (motion 2.5 in the first second, our published soda can has 12). Start with the failure already happening: frame 0, the plug is ramming the socket the wrong way round and bouncing off, angry. The hook is spoken over that. Then the question is real, because we have seen the problem.
2. The proof is invisible. At 4.0 s the contact is hidden by the camera angle. The whole Short is one sentence: "wide does not go into narrow". Film it from the SIDE at blade height with the socket cut open, so the wide blade stops against the edge and the narrow one has air around it. If the contact cannot be read on a still with no caption, do not render motion.
3. Blade widths look equal. In your scene they are 0.52 and 0.30. The camera is flattening them, not the model. Same fix. Tint only the wide blade.
4. One camera, no scene change in 7 s. Three shots minimum: hit (wide), contact (side, close), success (wide, happy).
5. Peak: raw -0.7 dBFS. Your gain-only fix with an identical video stream is the right method. Keep it.
6. The hold at 4.5 to 5.0 s repeats itself. That is second 4 to 5, the exact place where our Shorts leak.
7. 2.55 words per second. Not by speeding the voice: add one more short line. A joke is still missing. "Flip him back, he fits" is information. The plug should have an opinion about being upside down.
8. Five voice versions for 18 words cost you time. The rule you found is good, write it down for the next one: lines of 4 to 8 words, no plural s followed by p, test the whole assembled audio, not only the parts.

## Do now
S1b: stills only, 6 frames, no captions: 0.0, 0.7, 1.6, 3.2, 4.2, 6.0 s. Push them as one sheet. I grade the sheet before you spend render time. That order (sheet, grade, render) is now fixed for every Short.
At the same time: ASK_EDITS.md, it is the owner's own request. Then L6.
