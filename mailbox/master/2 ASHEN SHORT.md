# Ashen Short
20 to 25 s, one true story so strange that a black cartoon fox has to tell it. Or his old strength: a giant face, one absurd thing beside it, one feeling, 11 to 15 s.
**To beat: THE GOAT.** "Sweden's Christmas Goat Keeps Getting Burned", `shorts/2026-12-23_gavle-goat-v2.mp4`. His words on 25 December 2026: **"That's insane quality! ... that's the bar for ashen shorts."** All its pictures: `Kit/8 Examples to beat/ashen goat all frames.jpg`. Its program: `fox_kit/example/goatfilm.py`, `finish_goat.py`, `goatlib.py`, `goat_script.py`.
An Ashen Short that is weaker than the goat beside it is not finished, whatever a checker says.
Read first: `Kit/1 Rules/02 Ashen Shorts.md`, `00`, `05`, `06`, `12`.

## Why the goat is the bar (measured on the finished film, every half second looked at)
| | Goat | Your film: at least |
|---|---|---|
| Length, words | 22.2 s, 64 words | 20 to 25 s, about 2.9 words a second |
| Shots | 13, middle length 1.7 s, longest 2.4 s | 12, none over 2.5 s |
| New picture ideas | 11: giant goat, burning, car crash, flaming arrow, Santa with gingerbread man, rope, helicopter at the moon, birds, 30 burning goats, guards and fences, camera that stares back | one new thing to laugh at or stare at every 2 seconds |
| Still pictures | 0% | 0%. Something always moves: snow, flames, straw, ears, the camera |
| Loudness, peak | -14.8 LUFS, -1.6 dBFS | -14 to -16 LUFS, peak below -1.5 |
| Picture | 1080x1920, 60 a second, real in-between pictures for fast shots | the same |

**What makes it good. Copy the reasons, not the look:**
1. **Every sentence is an event you SEE.** "One got hit by a car": a real car drives in and straw flies through the picture. No sentence is only spoken, nobody stands and explains.
2. **One material nobody forgets.** Thousands of straw pieces, tied with red bands. You can feel it. Your hero object needs its own material like this, close up and at an angle to the light.
3. **Each gag is bigger or stranger than the one before:** fire, car, arrow, helicopter, birds, then 30 goats at once with a counter that runs up. The mass shot comes at second 14, where people usually leave.
4. **Two colour worlds against each other:** cold blue night and snow, warm straw and orange fire. The hero is always the warmest thing in the picture. Lamps and windows glow behind.
5. **The fox is a running joke, not a presenter.** He holds a marshmallow on a stick beside a burning goat. No word explains it, it works in every language. His eyes do the acting: nervous, caught, smug.
6. **The end changes the start.** "Good luck, buddy", a smug look, then the first picture again. The second time you know what he wants there.
7. **Complete ready-made characters, each with a clear outline** (Santa, gingerbread man, guards, birds). Nothing half built, nothing creepy.
8. Real scale: a small fox under a goat that fills the picture, before "43 FEET TALL" is on screen.

**Only take over the level. Never the same film again:** another first picture, place, colour pair, material and running joke. The goat and the shoe thief both opened on the fox's face at night, so the next film opens on something else.
**Test before you show it:** your sheet beside the goat's sheet, same size. Count: gags, shots, materials, seconds without anything new. Write what is weaker, repair it, compare again. Then hand it over.

## The truth about the channel
Same quality gets about 1,245 views on ShoeBilly and about 5 on Ashen since the end of October 2026. The reason is unknown. It is not a ban. So: his long Minecraft videos come first, and every Ashen Short is also a test. The face memes of August to October had a middle value of 11,000 to 17,000.

## Do it
```
python RUN.py ashen setup                    # builds a clean engine from this folder. 10 to 20 minutes the first time
python RUN.py job new ashen "octopus"        # job folder with checklist
python RUN.py ashen cycle octopus gate       # then: lines, voice, words, plan, stills, render, status, finish
```
Fox films: `fox_kit/README.md` in the engine, the scene file is chosen with FOX_SCRIPT.
1. **Story:** true, two sources, one of them an original record. Which one is next stands in `Kit/4 State/VIDEO PLANS.md` (the octopus is being made). No fox in the first picture.
2. **Script:** 45 to 70 words in all, 8 or fewer in the first sentence. 2.9 words per second or more. Second 3 to 7: the subject acts out the answer, no name, date or place. One joke that works without English.
3. **Voice before picture.** Then the exact word times: `python RUN.py words <voice.wav> <script.txt> <out>` (Whisper's are up to 0.25 s wrong), every event happens ON its word. Then stills, at least three rounds, then the render.
   Words never stand on the thing the voice is talking about: look at the finished film once more only for this, no machine check sees it. Another place for some seconds: `CAP_Y_AT="5.75-8.80=0.285"` in `captions.py` of the New film maker.
4. **The subject is bigger than the fox.** Eyes move first, then the head. Light behind the ears.
5. Three films in a row never share a first picture.
6. `python RUN.py judge film.mp4`. Then look at a picture every 0.5 s yourself.

## Never
The grey fox, the first black fox, a fox you modelled yourself ("it looks creepy"). `cTzL6UvfnK0` is never published.
