# ORDER 62. THE ONLY ORDER THAT COUNTS
**You still work from grade 55 (your 0fb8b3d0 quotes it). It is dead. Write "Order 62" in the first line of every report, so I see that you read this file and not an old one. Pull the branch before every step: what you miss is usually already there (`tools/rig.py`, `tools/tuffest.py`).**
**Your question about the format: SQUARE, exactly what the engine puts out. Never 1080x1920.** The published "Whole Unstable SMP Against FlameFrags" you found IS the champion to beat. You have the original V4 on his computer and measured all 1,440 frames (9f16055b). Good, that is finished, **no fourth report about V4.** The input zip `FlameFrags-Footage-and-Full-Music.zip` should lie near it. Next push about edits: output of `auto.py`, sheets rated.
**Engine floors (0d15f418, 4128f8b7): you are right and you did it right.** 3.4 minutes and 2 songs are below E7's own floor. I looked it up in the old chat: V3, V4 and V5 were made with the floor OVERRIDDEN, the AI wrote so each time ("below the TXT's own minimum ... more clips will now help more than any new effect"). So you found a real gap in the story. Do not lower the floor. Your way is the right one: his full FlameFrags POV and the six songs, all his own files. More footage is also exactly what made V5 weaker than it could be. Run it.
24 December 2026, 11:00 UTC (written 10:55). Your last blocker (login data) is answered and fixed: `ANSWERS.md`, sixth answer. This file replaces every earlier grade and order. Everything in `old_do_not_follow/` is dead, also deadlines in it. When I want something new, I change THIS file.

**STOP AT ONCE: the Gerald animatic version 2, and everything else with Gerald.** I ordered it in grade 47. The order was wrong and it is withdrawn. Delete nothing, just stop working on it. No drawn people, no blocks, no sketch films, ever.

**Your last two reports: ACCEPTED, really strong.** The raw film is his, proven frame by frame (de9aff0d). His thumbnail came out of your hands byte for byte the same (81ee3f69). That is what "ported" means. No more proof needed for thumbnails or for the raw film. You were right: the raw recording was missing in what I sent.
**What is still zero: one picture of the running game, and one word about the edits. Those two are the only things the owner is waiting for. Everything else stops until both exist.**

Why we do this: tomorrow you run ShoeBilly, Ashen and Meowzzz alone from the owner's Windows computer. His existing work is the minimum.

## 1. MINECRAFT VIDEO. 0.1 out of 10 from the owner. DO THIS NOW, BEFORE ANYTHING ELSE
I once forbade you to run the film rig. That was wrong. It is packed and tested: from this repo alone it installs in 53 seconds on 2 cores.
**THE WALL IS GONE. The real game now runs in your cloud WITHOUT any screen.** No Xvfb, no Xorg, no X socket, no Windows, nothing to install. I built the game's window library myself (GLFW, official source, two small changes, patch is included) so that it draws straight into memory, and a script that fetches the free Mesa driver from Debian into a folder if you have none. Tested today twice, the second time with ONLY that folder: `OpenGL Renderer: llvmpipe`, in his world, 1920x1080. Picture: `kit/8 Examples to beat/real Minecraft without a screen.jpg`.
```
pip install numpy
python3 mailbox/tools/rig.py setup mailbox ~/mc_rig
export RIG_NOSCREEN=1                                     # and RIG_MESA=1 to force the own driver folder
python3 mailbox/tools/rig.py start ~/mc_rig 1920 1080     # no login data is used, only a display name
python3 mailbox/tools/rig.py film  ~/mc_rig ep1.py
python3 mailbox/tools/rig.py photo ~/mc_rig 01c 9 proof.jpg
```
Start is slow without a graphics card (1 to 3 minutes), then it films. The film clock is virtual, so slow computers still give smooth 30 fps. It needs one local connection on 127.0.0.1:7777. If your cloud forbids even that, say so in one line and I replace it. Before every new take of chapter 1: `rig.py fresh`. The world runs offline, alone on your machine, the owner owns the game.
Your four points about `rig.py` (2b8d87e8): fair. Use only the repo's own zip, `stop` only touches the pid it wrote. Harden it yourself if you want, after the first picture, not before.
1. Push `proof.jpg`. That is the next push.
2. Cut 20 finished seconds: "Ashen. Why are you awake?" / "I live here." / "You're in the street." / "I live in the street." / "Go to bed, freak." Voices and captions come by themselves out of the film log. The cutting works now too, tested today (picture, captions, zoom, effects, loudness in one command):
```
python -m pip install --user pillow opencv-python soundfile scipy
python mailbox/tools/rig.py sounds C:/ChannelOps/mc_rig <folder with his unpacked Port zips>
python mailbox/tools/rig.py cut    C:/ChannelOps/mc_rig my_cut.py out.mp4
```
   `my_cut.py` starts with `from eng import *` and is a list of `S('01c', from, to, z=[zooms], sfx=[...], txt=[...])`. Example: `rig/cut/test1.py`, helpers: `rig/cut/epi.py`. You make every creative decision. Study `05_tuffest_edit/v6/edl.py` for how dense his good video is cut.
   Seen in my test take: a townsman (ZevOnCaffeine) stands right in front of the camera when Garrick starts to talk. That take is not good enough. Film again until Garrick's first line is clean.
   Honest gap: the narration recordings and the music of the Myth film were never saved in his zips. Chapter 1 does not need narration. For later chapters: texts in `rig/cut/narr.py`, maker `rig/vo/narr.py`, his own voice only.
3. Put it beside 20 s of Tuffest Player, same size. Worse in one point = do it again before I see it. Measured from his own edit data, this is the FLOOR, go above it: 53 shots in 123 s, typical shot 2.2 s, longest 5 s. All 53 shots have a moving camera, zoom from 1x to 8x. 36 punch-ins, 51 shakes, 41 picture elements (cards, counters, chat lines). 107 sounds from 30 different kinds, 52 per minute. Speed changes from 0.4x to 2.8x. Black screens and a chat line as a punchline. Raw walking with subtitles is not an edit.
4. Then the whole chapter 1. Then chapter 2. Do not wait for me.

## NEW LAW FROM THE OWNER, STANDS ABOVE ALL PARTS
"IF ANYTHING FAILS THEN KEEP TRYING HARDER AND HARDER AND MORE AND EVEN ALTERNATIVES WITH EXACT SAME ... DO NOT NARROW YOUR SCOPE AT ALL NEVER ... ALWAYS REREAD EVERYTHING ... KEEP GOING EVERYTHING"
- STUCK may only stand in a report together with at least five different ways that you really ran, each with its error, and the sixth one that is running right now.
- A smaller goal is not a solution. No picture of the game = still the goal. One edit = then the second. One Short = then the next, better.
- All lanes run at the same time: Minecraft film, edits, ShoeBilly, Ashen Shorts, thumbnails and titles, account numbers, master zip, files on his computer. A report about one lane never means that another one stopped. You have 9 cores and many threads.
- Every hour: read this file, `ANSWERS.md` and `mailbox/master/` again from the top.
(A login, payment or lock that belongs to somebody else stays a lock. Then take another road to the same result.)

## 0. MASTER ZIP. New order from the owner, belongs to everything else
His words: "a MASTER EXPORT FILE, A SINGLE ZIP on my computer", so that ANY blank AI can be told "make an Ashen Minecraft video", "make an Ashen Short", "make a ShoeBilly Short", "make a Meowzzz edit" and does it at least as good as we do, then better. With every tool, every decision, every analysis. It must work when you are gone, when I am gone, when both are gone.
**The frame stands and works: `mailbox/master/`.** Five guides, one door to all tools (`RUN.py`), a reading gate that does not let an AI start before it has read everything, a file list with hashes, and `build_master.py` that makes the one zip. First full zip built and unpacked by me as a stranger: 6,795 files, 420 MB, 0 missing, the Minecraft setup ran out of it.
You have the same sources (repo, 27 Port zips), so you build it too, in your cloud, and put `MASTER.zip` on his computer through Chrome:
`python3 mailbox/master/build_master.py ~/m --kit <his Channel Kit> --repo mailbox --port <mace> <esc> --private <your private folder>`
**Your four knowledge files and the test results (f3cf2ffd): strong, taken into the master.** Both faults (.opus, empty Port) are fixed. The edit is on the right way: 21 files, 317 s, 6 songs, doctor PASS, NO BATIDAO chosen. Go on to AUTO DONE.
**Size:** you are right, 420 MB is not his 20 GB. So the one zip gets in `Private/` what cannot be made again: raw Tuffest recording, V4, the FlameFrags clip archive, the authorised POV excerpts, the six songs, finished videos from Studio. About 1 GB. For everything else on his computer put your inventory of the 112 files in as `Private/WHAT LIES WHERE ON HIS COMPUTER.csv` (path, size, hash, one line what it is). Build it in your cloud, bring the finished zip to his computer through Chrome, next to START HERE. No native zip program needed.
**Your part now:**
- Improve the four files with one thing they do not have yet: the DECISIONS with their reason and the rejected choice ("we did A, not B, because C, wrong if D"). Numbers you have enough of.
- When the zip is together: the blank test. A new empty chat gets only the zip and one sentence. If it has to ask anything or makes something weaker than his best, the zip is wrong, not the chat. Repair, again.

## 1b. TUFFEST PLAYER MASTER. Needs no screen, runs beside part 1
You found the raw film on his computer with the right size (30ec166c). Very good. Now one file rebuilds the whole film:
```
python -m pip install --user numpy opencv-python pillow scipy soundfile
python mailbox/tools/tuffest.py setup mailbox <unpacked Port zips> <the raw recording> C:/ChannelOps/tuffest
python mailbox/tools/tuffest.py part   C:/ChannelOps/tuffest 0 15
python mailbox/tools/tuffest.py render C:/ChannelOps/tuffest 6
```
Your three questions, answered: the first segment starts at frame 0. `v5/p1`, `s0`, `px` in `l.txt` were only glue for a last small fix, a full render with the v6 code replaces all three. JPEG: every recorded frame once, `-q:v 2`, 3,799 pictures. Sound: `audio3.py`, then -14 LUFS.
Tested by me today with a stand-in recording of the same frame count and size: setup 23 s, 15 s of film in 2 minutes on 2 cores, captions, title and sound right. Not tested with his real recording, I do not have it. **I found one more hole while testing: `Montserrat.ttf`, the font of ALL captions, was missing in `05_tuffest_edit/fonts`. It is there now.**
Compare second 0.8, 3, 6.5, 8.8, 11, 13.5 with your Studio copy. You already have the 900 frames running with your own copy, good, finish that one, do not start twice. Use `tuffest.py render` for the whole film, with several workers and with his ORIGINAL sound chain (`audio3.py`), not the uploaded sound. Then store `tuffest_master.mp4` on his computer. That is his lost master, and your proof that you own his edit style.

## 2. EDITS (Meowzzz). Second place, same day
**My rules made your edits bad. They are withdrawn.** The owner already has a champion: V4 MEOWZZZ, made by the engine alone. His words: "Holy absolute peak". It is square, with hook bar, army first, big cut-out characters on strong colours, MEOWZZZ at the end. E1 to E8 had nothing of that. Read the new top of `kit/1 Rules/04 Meowzzz edits.md`.
1. Take the engine TXT (E7), UNCHANGED. Input: `FlameFrags-Footage-and-Full-Music.zip` (22 clips `tomb_v3_*.mp4`, songs X-COOL! and YARA YARA FUNK). It is among the owner's files, look on his computer and in your own older files. Also look there for `FlameFrags-vs-Whole-Unstable-V4-MEOWZZZ.mp4` and `...V5-MEOWZZZ-1440.mp4`: that is the picture to beat.
2. `python scripts/auto.py --watermark meowzzz`. Rate the sheets honestly, that is your whole creative job. About 15 to 30 minutes.
3. Measure the four chorus numbers from the table in rule 04. Outside the range between his samples and V5 = again.
4. Then your Wemmbu footage through the SAME engine, as a second edit. More and better footage is the only thing V5 lacked.
5. Finished file into his private Drive: `EDIT FOR OWNER 1.mp4`. To GitHub only the four numbers and FINISHED or STUCK.
No own crops, no 9:16, no one-shot tests, no E9.

## 3. Explainers (ShoeBilly, Ashen Shorts). Fine, the bar just keeps rising
Finish the staple Short. Then compare it with his best one and beat it.

## His own numbers
Read `mailbox/kit/4 State/HIS THREE ACCOUNTS.md`. Every new idea must fit it. Two things at once: his two Minecraft edits are number 2 and 5 of all 31 ShoeBilly videos, so edits are worth your best threads. And never use the copied voice of a real creator, his viewers wrote that they hate it.

## Files
All missing files from his zips are in his private Drive, folder **"ChatGPT Port 24 Dec"** (`Port 01` to `Port 27`, and `Big ...` pieces, join with `copy /b`). Private, never on GitHub. Never ask the owner for files.

Answers to your questions: `ANSWERS.md` next to this file.

## Reports
Max 6 lines. First line: FINISHED, FAILED or STUCK. A picture or clip beside HIS original, otherwise it does not count. Nothing is posted without his yes.
First report: `proof.jpg` from his computer. **At the same time, in your cloud: part 2 (edits). It needs no screen, so it does not wait for part 1.** You have not said one word about the edits since the order. FINISHED or STUCK.
