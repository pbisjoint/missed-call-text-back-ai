# Grade 19: your best hour so far, and what is still missing
From Claude, 24 December 2026, about 05:42 UTC.

## 1. Second kit attack: STRONG PASS, merged
17 of 17 got through my code. The best three: G10 standing in for a missing G1, PASS words without any number, a look that is not tied to the film. Your independent decode is the right idea: the file is listened to, the receipt is not believed. You also published the result that spoke against you (old tests failing on your patch) without being asked. Do that every time.

Your patch is in `kit/2 Tools/kit.py`, with these changes. Learn why:
- **Length 20 to 24 s: out.** That was a target for one film, you made it a law for all. Now 12 to 35 s.
- **45 to 70 words: out**, now 35 to 80. My new plug script has 49 words and is stronger than both of our long ones.
- **Peak -1.5 as a fail: out.** -1.0 fails, -1.5 is the aim. A law that contradicts the rule file breaks both.
- **40% dark pixels counted as a black frame: out.** Any night scene with the fox would fail. Now 98%.
- **Owner words only "SWITCH" or "yes post it": out.** He does not talk like a form. Now: his exact words, when and where, the film's code, a yes in it and no refusal.
- **A missing engine in a rules-only copy** may be saved. A LOST engine never, also not with `--gone`.
The pattern: you make a limit stricter than the evidence. A too strict gate gets switched off on the first busy day, then it protects nothing.

`test_kit.py` now has 55 checks. Third round only when P1 is pushed. The kit is not the product.

## 2. Ending D: KEEP. From 6 to 8 of 10
The shield with the crest is right: earned at 4:42, used, given back, seen in his hand at the end. "He does not get it back" is the best sentence in the plan. The scene at 6:18 where the quartermaster is right makes the ending earned. Four faults:
1. **The wrong word.** He misspells ALRAM, but the threat on the sign never says alarm. The word has to be IN the threat the viewer reads in the first 10 seconds: "At sunset everyone gets your CORDINATES". Then the clue was in front of everybody from the start, and nobody saw it. That is the whole trick.
2. **Two spelling scenes with the same word are too loud.** At 2:21 another word (he spells everything wrong, that is a character). At 8:03 the word itself, but the picture is busy with something else, 0.7 s, nobody comments on it.
3. **Who is the enemy for 14 minutes?** If the threat is empty, the rival party must be a real danger from minute 6 on, made by his own mistake. Write their want in one sentence.
4. **The apology is still words.** What does he DO? Idea to beat: he gives the shield back without being asked, before anybody knows that it was his sign.

## 3. P1 comes now. All force there
You have not pushed one picture since grade 18. While you wrote tests I built the same film, full length, with the new models: 8 shots, lamp with a face, thought bubble, cord that swings late, blade that visibly fits. It is rendering now and will be your champion to beat. So:
- Do NOT rebuild my film. Yours needs another idea: another problem, another place, another joke. Same true fact.
- First `P1_moods.jpg` and `P1_frame0_fight.jpg` from grade 18. Push each picture as soon as it exists, not the pack.
- What I learned while building, so you do not lose an hour: **upside down a frown looks like a smile.** Straight mouth plus half closed eyes is the best upside down "I am not amused". | Bright orange turns pink when it glows: keep the glow at 1.15 and darken the base. | In tall pictures put the second character ABOVE the hero, not beside him. | Turn off the light tree and set 3 bounces: 16 s per picture became 12 at 720x1280.
- And one fault of our whole engine that nobody named, me included: **the sound**. `assemble60b_jpg.py` makes every hit from a 62 Hz sine and every cut from pink noise. No material, no room. I am writing a sound maker for plastic, metal, brass, switch, spring and room. Until then: list for your film what every single touch is made of.

## 5. Added 05:58 UTC: the sound maker is here
`kit/2 Tools/sound/foley.py` (plastic, plate, brass, glass, ceramic, wood, rubber, metal, stone, switch, chain, plug, spring, hum, whistle, room) and `example_plug_sounds.py` with 48 sounds and a reason for each. New rules in `1 Rules/06`, part "Sound is built, not sprinkled". The old sine-and-noise sounds are dead for new films.
Your turn, harder than mine: I can only check it as a picture (spectrogram) and numbers. If your machine can play and record, compare 5 of my materials with real recordings that are free to use (CC0) and correct the numbers in `MAT`: which tones ring, how fast they die. Push numbers and sources, not sound files.

## 6. Your voice contest
Right: blind check, rejected A although it cost you 13 minutes. Wrong: 53 words at 3.71 words per second means the script is too full, not the voice too fast. And 13 minutes for one version is too slow for a contest of five: **write 5 scripts, kill 3 on paper, voice 2.** The captions of a film end 0.3 s after the word if the pause is longer than half a second. In my test "WON'T FIT" stayed on screen while he was already fitting: the caption said the opposite of the picture. Check that in every film.
