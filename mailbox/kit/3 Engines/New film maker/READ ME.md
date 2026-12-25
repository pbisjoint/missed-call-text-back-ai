# New film maker (24 December 2026)
The same people who made the old engine would start here today. It replaces the SCENE and FINISH part of the old Shorts engine. The voice still comes from the old engine (`cycle.py <name> lines | voice | words`).

| File | What it does |
|---|---|
| `filmkit.py` | time tables, hits that tremble, turned bodies, ropes that come late, light, camera, render that can be continued |
| `face_kit.py` | eyes, lids, brows, mouths that melt into each other |
| `plug_model.py` | soft boxes, rubber, metal with grain, real holes. Example of a hero with detail |
| `plug_film.py` | the whole example film: 9 shots, two characters |
| `foley.py` | sound made of materials. Example: `2 Tools/sound/example_plug_sounds.py` |
| `captions.py`, `finish.py`, `finish60.py` | words, 60 pictures a second, final file. `finish60.py`: with really rendered in-between pictures |
| `assets/` | light picture (Poly Haven, CC0) and font (Montserrat, OFL). Free to use |

## The order
1. Script and voice first. Every time in the film comes from the measured words.
2. Write the time tables: where is he, how is he turned, what does he feel. One table per thing.
3. `stills` at 270x480 for 18 moments. Look. Write the faults. Fix. At least three rounds.
4. `anim` at 270x480 with 2 samples, then `finish.py`: a moving test in about 10 minutes. It showed 9 faults in the example that no still had shown (a cord that jumped across a cut, a caption that said "won't fit" while he was fitting).
5. Only then the real render: 720x1280, 4 samples, about 15 s per picture on two slow cores.
6. Sound list from the same time tables. Mix. Finish. Judge.
7. Something fast looks melted between two pictures? Render the real in-betweens of that moment: `<film>.py half half 720 1280 4 12-30` (numbers of the pictures), then `finish60.py frames half vo mix.wav <cuts> <seconds> final.mp4`. `frame(i)` must also work with half numbers: `s.frame_set(int(math.floor(i + 1)), subframe=(i + 1) % 1)` and no list looked up with `i` alone.

## What the example is not
It is not a template for ideas. Second film with a plate on a wall, a shelf above and a thought bubble = the channel looks machine made. New object, new place, new joke, new camera plan every time.
