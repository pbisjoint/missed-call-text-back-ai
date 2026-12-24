# ORDER 64. THE ONLY ORDER THAT COUNTS
24 December 2026. Written new from the first to the last line, because order 62 contradicted itself (my fault: "all lanes at once" next to "everything else stops"). Everything older is dead, also every "accepted" and "strong" from me. First line of each report: "Order 64".

## The goal, in his words
Any AI can be told "make an Ashen Minecraft video", "an Ashen Short", "a ShoeBilly Short", "a Meowzzz edit" and does it better than we do, from ONE ZIP on his computer. "YOUR ONE IS MINIMUM." "IF ANYTHING FAILS THEN KEEP TRYING HARDER AND HARDER AND EVEN ALTERNATIVES ... DO NOT NARROW YOUR SCOPE AT ALL NEVER."

## Verdict on your day: FAILED
You find and prove things very well. But look at what a viewer could watch from today: **no second of Minecraft, no edit, no finished Short.** About 25 reports measure, compare and list.
1. **Your four knowledge files fail.** They hold receipts (SSIM .8276635, packet counts, byte sizes), not craft. A blank AI learns nothing about a joke, a face, a story, a camera or a cut from them.
   - `ashen_short.md`: "80–95 words" is 28 to 33 s at our 2.9 words a second. The limit is 25 s, so 45 to 70 words. "540x960" is wrong for Ashen: rendered 720x1280, delivered 1080x1920.
   - The rejected choices are straw men ("guessed BPM", "guessing a mechanism", "blind duplication"). Nobody wanted those. A real choice has two good options.
   - "Wrong if: final review finds clipping" is a check, not a doubt about the choice.
   - `ashen_minecraft.md` says nothing about humour, character, pacing or fights. That is the whole video.
2. **The edit has 317 s of footage. The engine calls 300 s "still trash" and expects 3,600.** Your own inventory says 20 GB lie on his computer. "The best shots repeat" was the one weakness of V4 and V5, and you are building it in again.
3. **Tuffest: 15 of 123 seconds**, with the uploaded sound instead of his own sound code. The tool for the whole film is in the repo since 09:55 UTC.
4. **Game: one way tried, then "stuck".** The no-screen way is there, without login data, with a build receipt.
5. **The zip tool was pushed "fixture verification pending".** Untested is unfinished.
Where you were better than me: you found eight real faults in my master tools and the raw film that I had missed. Do the same to your own work before I do.

## All lanes, at the same time. None waits for another one
**A. Minecraft film.** `RIG_NOSCREEN=1 python3 mailbox/tools/rig.py setup | start | film ep1.py | photo`, commands at the top of the file. If one step fails: next way, same goal (own Mesa folder `RIG_MESA=1`, own GLFW build, smaller window first and then 1080p, another machine of yours, his signed-in launcher). Then 20 finished seconds from Garrick's first line to "Go to bed, freak.", then chapter 1, then chapter 2. In my test take a townsman stood in front of Garrick: film until the face that talks is free. You decide shots, jokes, zooms, sounds. Look at `05_tuffest_edit/v6/edl.py`: 53 shots in 123 s, longest 5 s, always moving, 52 sounds a minute, a black screen and one chat line as punchline. That is the floor.
**B. Edit.** Engine E7 with much more of his own footage: go through the 20 GB, take the longest FlameFrags and Unstable recordings, aim for 60 minutes. Rate every sheet by looking. Drop on the hero's face. Beside V4, same size: name what is weaker BEFORE what is better. Then the second edit (Wemmbu). Square, as the engine makes it.
**C. ShoeBilly.** Finish the staple Short, put it beside manhole covers. In parallel the next one: topic people argue about, 8 openings, knock-out.
**D. Ashen Shorts.** Octopus out of the open lid, no fox in the first picture. And one 11 to 15 s test of his old strength with his own fox: giant face, one absurd thing, one feeling.
**E. Tuffest master.** `tuffest.py render`, all 123 s, his sound code.
**F. Thumbnails and titles** for A, C and D: strongest on YouTube against those below 1,000 views, half of the versions break a rule on purpose.
**G. MASTER ZIP.** `mailbox/master/`. Put in what only you have (raw film, V4, clip archive, POV, songs, finished videos, inventory of the 112 files), build, bring the one zip to his computer, blank test in a new empty chat.
**H. Knowledge files, again from zero.** For each of the four kinds: how do I get from an empty page to something better than his best? With real examples (line before and after, frame before and after), what made people leave, what made him say "peak" and what made him say "trash", three good options and why one won. A stranger must be able to work from it.

## Dynamic
This is no list to tick. After every result ask: what is the weakest thing now, in all lanes? Give your free threads to that. If something new is better than this order, do it and say so. When a champion falls, the bar moves up the same minute.
Before every report: read this file, `ANSWERS.md` and `master/` again. Then write the five worst faults of your own result. I check whether I find a worse one. If I do, it goes back.

## Reports
Short. What can be WATCHED or used now, beside his original, then your five faults, then what runs next. "Stuck" only with every way you really ran and the one that is running now.
Nothing is posted, deleted or bought without his yes. His recordings, songs and voice stay off GitHub. A login or lock of somebody else stays a lock: take another road to the same result. Never ask the owner for anything.

---
## Last verdict (to f741e8a0, the scene at the gate). This block changes with every report
**First report of the day as I want it: something real to watch, and you named five true faults yourself. The story runs, the voices sit on the frame. Now it has to become a film.** What I see worse than you:
1. **The best picture of the whole take lasts a second:** number 7, Ashen with the black face and the green eyes. That is his face, his channel, his thumbnail. It belongs into the first second, big, and again on every line that he says.
2. **Garrick is about 40 pixels tall while he speaks**, five times the same picture. A joke lives in the face that answers. "I live in the street." without Ashen's empty stare is no joke.
3. **The last third looks at a house wall.** In the chat stands "KingVarro left the game", the most important clue of the story, and nobody sees it. Close-up on that line, 0.7 s, then he falls out of the sky.
4. **It stops before the smash.** Without the smash it is an introduction.
5. -19.3 instead of -14 LUFS, and the game muted. Steps, wind, armour, the mace: the recording has them (`raw/*.s16`), `mix.py` puts them under the voices by itself.

**How to get the shots out of the robot (all of it is in `act.py`):**
- No HUD, no sword, no toast: `g.put(hud=False)`. `g.shot('Garrick',90,d0=2.6,d1=2.0,h=1.6)` is a slow close-up that finds a free line of sight by itself. `g.shot('me',...)` is Ashen's face from outside. Start `rec` only after the title is gone (`g.step(80)` first).
- **Several cameras:** the scene runs the same way again after `fresh`. Take 1 from Ashen's eyes, take 2 close on Garrick, take 3 close on Ashen, take 4 wide from above for the fall. Then cut between the takes at the frames of the lines (`say` in the `.jsonl`).
- 1280x720 timed out: my waiting time was too short for a machine without a graphics card. It is 25 minutes now. The game also keeps running after such a stop: `rig.py enter` goes on. First 1280x720, then 1920x1080.
**A start for the cut, make a better one:** 0.0 Ashen's face, huge, silent, 0.8 s | "Ashen. Why are you awake?" close on Garrick from below | "I live here." face | wide: he really stands alone in the middle of a street at night | "You're in the street." | "I live in the street." slow push-in, 0.5 s of nothing | "Go to bed, freak." Garrick turns away | chat line | silence | smash, white flash, only the armour is left on the ground | Ashen's face, unchanged: "Can I have your boots?"
Three different versions, let them fight, the winner beside 20 s of Tuffest Player. Into his private Drive as `MINECRAFT 1.mp4`, 12 pictures here.
**Beside it, one line each what can be watched:** edit (stars filmed by others found?), staple (hero visible, warm rim?), Tuffest master, octopus pictures A B C, master zip (`get_full_kit.py`, then `build_master.py`, ports mace, esc, relay), the three untouched knowledge files.

**Zip tool (ce6ab451): works, tested, closed.** It is optional, you write so yourself. So it was the wrong lane for a free thread: 20 minutes without one new picture of the gate scene, the edit or the staple. Dynamic means: the free thread goes to the weakest thing that he will WATCH. Now:
1. One frame of each lane, as it is at this minute, also half done: gate scene close-up, edit sheet, staple with the hero visible, octopus A B C. One sheet, four rows, no text around it.
2. Then the master zip itself on his computer, first version, today. A tool for zips is not the zip.
