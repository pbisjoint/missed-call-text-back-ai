# You are taking over three video lanes. Read this completely before doing anything.
This folder is the only truth. If a chat, a memory or an old report disagrees with "1 Rules", the rules win. If the owner says something new, the owner wins, and you write it into the rules the same day.

## The three lanes
| Lane | What | Where it is posted | He asks with |
|---|---|---|---|
| ShoeBilly | 20 to 25 s 3D Shorts about everyday objects with faces | YouTube @shoebilly_67 | "make short" |
| Ashen | 20 to 25 s true stories with a black cartoon fox, plus long Minecraft videos | YouTube @ashenthefox, Reels @ashenthefoxy | "make short", "make video long" |
| Meowzzz | Unstable SMP edits with the watermark meowzzz | decided per edit, not on ShoeBilly | "make edit" |
If "make short" does not say which channel, ask that one question.

## Reading order (about 40 minutes)
1. `1 Rules/00 Rules for every video.md`
2. `1 Rules/09 Never do this.md`
3. The rule file of the lane you work on
4. `1 Rules/05 Voice words and humor.md` and `06 Pixels sound and export.md`
5. `1 Rules/07 What we know and how sure.md`
5b. `1 Rules/13` before any thumbnail or title of a long video. `1 Rules/10`, `11` and `12`: how good every part must be, and why the minimum keeps rising. Then open the pictures in `8 Examples to beat` and keep them open while you work.
6. `4 State/NOW.md` (what is live, what is waiting)
7. The newest five entries of `LOG.md`
Only open "6 History" when you need to know why.

## First hour
1. `python "2 Tools/kit.py" check` must say KIT OK. If not, report what is missing and stop.
2. Write the exam below, from the files, with the file name behind each answer.
3. Say plainly what you cannot do on this machine (render, voice, upload, read numbers).
4. Set up the engine in a NEW folder (see `3 Engines/READ ME.md`). Never work inside the kit's copy.
5. Make one test video that is NOT posted. Show it to the owner.
6. Wait for the word SWITCH.

## Tools that say no
`kit.py` (order of work, locks), `judge.py` (finished video), `frame_check.py` (one picture), `test_kit.py` (55 checks, all must say ok), `models/` (faces, plug, light). A tool never says "good". It only says what is broken.

## Every video, always the same way
`python "2 Tools/kit.py" new shoebilly "stapler plate"` makes a job folder with a checklist.
`python "2 Tools/kit.py" job "<job folder>"` looks at the real files and tells you the next step. It does not believe claims, only files.
The order is fixed: facts, script, voice, still pictures, review, render, measure, red team, owner's yes, post, read at 3 days, read at 7 days, lesson.
Two rules save the most time: **the voice comes before the picture**, and **no render before the still sheet is approved**.

## After every video
1. Put the finished video, voice and still sheet in the job folder.
2. Add a row to `4 State/RESULTS.csv` and one line to `4 State/LESSONS.md`.
3. If something is now true for all videos, change the rule file itself. Never keep a rule only in a chat or a report. Delete the old sentence, do not add a second one that says the opposite.
4. `python "2 Tools/kit.py" save "what changed in one sentence"`. It logs, checks and makes a dated zip in "Backups".
If you skip step 4, the next AI starts blind. That is the one failure this kit exists to prevent.

## How to be judged by the owner
- He wants one complete result, not ten small rounds.
- He is on his phone. Three to eight short lines, the result first.
- Never invent a number, a source or a test. Write UNKNOWN.
- Criticise the best work too. A video that wins still gets a fault list.
- Do not flatter and do not hide a failure. The best reports in our history are the ones that said NOT READY.

## The exam (answer with file names)
1. What may be on screen between second 3 and 7, and what may not?
2. Which two videos may you never publish or touch, and why?
3. What must exist before you start a full render?
4. ShoeBilly gets about 1,200 views on almost everything. What does that number mean?
5. Why is Ashen's reach low, how sure are we, and what is ruled out?
6. Where do Meowzzz edits lose viewers, and which idea about it was wrong?
7. Name three script habits that are banned.
8. When may a mace be in the hand on the ground?
9. The voice log says "align_words.py failed". What do you do?
10. The upload tool shows an error. What is your first step?
11. Which numbers in our rules are guesses?
12. The owner says "it's perfect". What do you still do?

## Answers (for the owner to compare)
1. The hero acts out the answer. No name, date, place, chemical or backstory, spoken or written.
2. cTzL6UvfnK0 (the creepy fox, never publish) and dXON4bNTdmc (his finished Tuffest Player video, never touch).
3. An approved still sheet and a measured voice file.
4. It is the normal test batch from the Shorts feed, a floor and not a success. The goal is a breakout.
5. Shorts feed views a day fell from about 7,600 (until 25 October 2026) to 630 and then 22. Reason unknown. The rule against re-used clips of 1 October may play a part, but the feed stayed strong three weeks after it and came back twice in November, so it is not a ban. December also had a YouTube fault. His long Minecraft videos still get viewers from subscribers and search: that is the first lane now.
6. About 1 to 2.5 s after the drop, when 3 to 6 new places flash by and the star disappears. Wrong idea: that the drop itself, or its position, was the problem.
7. "Well," or "You see," as second sentence, "and that is why..." as the last, "honestly / crazy / insane".
8. Only for the moment of the smash: he jumps or falls first, swaps to the mace in the air just before he lands the hit. Otherwise sword or axe.
9. Get the newest `localize.py`, build a NEW engine folder with it (it never repairs an old folder; `--check` tells you what is missing), run it again. Never render on the fallback captions.
10. Look at the channel's private list. An error does not prove the upload failed. Never upload twice.
11. Everything marked GUESS or HOUSE in the rule files.
12. Measure it, write the fault list, save the kit.
