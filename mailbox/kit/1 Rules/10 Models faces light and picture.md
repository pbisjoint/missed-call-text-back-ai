# Models, faces, light and picture
Written 24 December 2026 after comparing the same shot four ways. The pictures in `8 Examples to beat` are the MINIMUM now. Every still sheet has the matching example next to it. If a stranger would pick the example, the sheet goes back unread.

## What really made the difference (tested on our soda can, same frames)
| Change | Render time | What it did |
|---|---|---|
| 540x960 to 1080x1920 | about 3.5 times | edges 4 to 6 times sharper. Biggest gain. If time is short: 720x1280, then scale up |
| Real shine, soft edges, side strip lights, less self-lit paint | +0 to 20% | outline of the hero pops, eyes look alive. Almost free. Always |
| 16 samples instead of 4 | 4 times | hardly visible after denoising. Not worth it. Spend the time on pixels |
Never again: paint that glows by itself (emission over 0.1 on a body). It kills the shape. Never let the floor shine as much as the hero: in our test it washed the floor out.

**Build with `3 Engines/New film maker`** (time tables, shots, light, render, finish). The old scene files are history.

## Models
1. **Thumb test.** Shrink the still to 90 px wide. Can a stranger name the object? If not, add the part that everybody knows: cord, pull tab, label, teeth.
2. **No raw boxes, balls or cylinders.** Bodies are soft boxes (`plug_model.sbox`), edges have a radius of 3 to 8% of the short side.
3. **Three sizes of detail.** Big: silhouette. Middle: grip ridges, ribbed neck, seam, screw. Small: fine grain, uneven shine, brushed metal. A model with only the big one looks like a toy brick.
4. **Round things have 64 or more sides.** The old eyes had 20 and you could count the corners.
5. **Holes are holes.** Cut them, make them deep and dark. A black square on a wall is not a hole.
6. **Parts touch.** Nothing floats: brow, cheek, cord, bubbles. Look at every edge at 200%.
7. Real proportions from a real photo or maker's drawing, then exaggerate ONE thing. Write which.
8. Three different designs before you choose. Not three colours of one design.

## Faces: always `2 Tools/models/face_kit.py`
- Eyes are balls that turn, with coloured ring, lids and lash line. 10 eye shapes, 7 brows, 11 mouths, and everything between them.
- A face changes at least once per sentence. Order of a change: eyes first, brow 1 to 2 frames later, mouth 2 to 3 frames later. Never everything on one frame.
- Blink every 2 to 4 s and on every hard cut to a new place. Never during a joke's last word.
- He looks at the thing that matters 4 to 6 frames BEFORE it happens. The viewer's eye follows.
- Both eyes never look at nothing. Write for each shot what he looks at.
- White light dots stay on top, also when he hangs upside down.
- Teeth only when he strains or laughs. A closed smile is stronger than a grin in a calm moment.

## Movement
- Every action has three parts: wind up (3 to 6 frames the other way), action (2 to 5 frames), settle (overshoot 8 to 15%, then back twice, each time half).
- Squash and stretch 5 to 12%, volume stays the same.
- Something loose always follows late: cord, tab, liquid, 2 to 4 frames behind.
- Weight: heavy things stop slowly, light things bounce. Nothing moves in a straight line at one speed.
- Hits: 2 frames of stop on contact, then the shake. The sound sits on the first stop frame.

## Light
- Key light: soft, from the upper front side, warm. Strip light behind on both sides, one cool, one warm: they draw the outline. Fill from below, weak.
- The hero is the brightest and most colourful thing. Background 20 to 40% darker or clearly another colour.
- A real shadow on wall and floor, so he stands in a place and does not float.
- One accent colour per film, only on the thing that proves the answer (the wide blade is orange, nothing else is).

## Camera and framing
- Front shot: hero 40 to 60% of the height, eyes between y 480 and 800 of 1920, whole face above y 1230. Captions never touch the face.
- Look room: free space on the side he looks at or moves to, at least twice the space behind him.
- Camera height = his eye height. From below = strong, from above = small. Choose it, write why.
- Lens 45 to 55 mm for faces, 25 to 35 mm only for one funny close shot.
- No two shots in a row with the same size and angle: change size by half or angle by 30 degrees.
- No line of the background goes through his head. No crop at a joint. Floor line never through the middle.
- Test at 25% size and in grey: is he still the first thing you see?
