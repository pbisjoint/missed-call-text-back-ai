# ShoeBilly Short
20 to 25 s, 3D. A question about an everyday object, answered by something you can see. The object has a face and an opinion.
**To beat:** "Why Are Manhole Covers Round?" 31,899 views. The normal level is 1,060 to 1,400: that is only the test batch, a floor and no success. Newest finished one: `Kit/7 Videos/Plug Short.mp4`.
Read first: `Kit/1 Rules/01 ShoeBilly Shorts.md`, `00`, `05`, `06`, `10`, `12`.

## Do it
```
python RUN.py shoebilly setup
python RUN.py job new shoebilly "golf ball dimples"
python RUN.py shoebilly cycle golfball gate      # lines, voice, words, plan, stills, render, status, finish
```
New look (use this for the picture): `Kit/3 Engines/New film maker/READ ME.md`. Voice and word times still come from the engine.
**Voice first, then `python RUN.py words <voice.wav> <script.txt> <out>`, then the pictures.** What the voice says must be on the screen while it is said, above all the answer. In the staple Short the voice said "slides out" at 11.53 to 12.03 s, the staple slid at 10.92 s and the picture had already cut away at 11.60 s. Four versions passed every check with that fault: Whisper's word times were up to 0.25 s wrong and nobody laid words and pictures side by side. Test: one picture every 0.1 s with the caption in it, for the answer and for the joke.
**Words never stand on the thing the voice is talking about.** In staple V5 "PLATE" stood on the plate and "GROOVES LINE UP" on the grooves, for 3 seconds, exactly on the proof of the title, and every machine check said PASS: it only knows faces. Look at the film once more only for this. `captions.py` can put the words elsewhere for some seconds: `CAP_Y=.70 CAP_Y_AT="5.75-8.80=0.285"` (from-to=upper edge), end the range at the picture cut.
1. **Topic:** an object everyone has touched, a claim people want to argue with ("We have square ones in the UK" was the best comment). Ready list: `Kit/4 State/topic_queue.md`.
2. **First picture:** the failure is already happening, the hero whole and large. No empty road, no slow start.
3. **Second 3 to 7: one physical proof** with a clear yes or no, filmed from the side where you can see it. Cover the captions: can you still tell?
4. One hero, one opponent. One joke. A new background colour in every shot. Still camera: viewers complained about shaking.
5. The end returns to the first picture with a small new meaning.
6. `python RUN.py judge film.mp4`, then the red team: ten reasons to swipe away, fix the top three.

## Gates (one FAIL = not finished)
25 s or less | first change by 2.0 s | 8 words or fewer first | no pause over 1.0 s | nothing frozen over 0.6 s | -16 LUFS, peak -1.0 dB or lower | smallest capital letter 64 px at 1080 wide | ends 0.4 s or less after the last word | two sources per fact.

## Title
The question people type, 28 to 48 characters, one emoji of the object. No series label.
**Look it up, do not guess:** `python RUN.py typed "stapler"` asks Google and YouTube what people really type. The staple Short was called "Why Does This Stapler Bend Staples Outward?", nobody types that. The first suggestion was "why do staplers have two settings". Ready ones for the next topics: `Kit/4 State/topic_queue.md`.
