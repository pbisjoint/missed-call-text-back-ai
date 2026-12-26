NEWEST (26 Dec 17:00 ICT): read SHOEBILLY_GAS_ARROW_HOLD.md before uploading anything to ShoeBilly.

# NEWEST (26 Dec): read MEOWZZZ_ONE_SHOT.md in this folder first. It is the complete edit order.

## 26 Dec: cost of each setting at 720p (cloud, fps; normal 8.8 and 9.0, noise about 0.3)
view distance 6: 10.9 | mipmaps off: 10.4 | leaves simple 9.25 | smooth light off 9.06 | biome blend off 9.08 | entity shadows off 9.04 | entity distance half 8.90 | simulation distance 5: 8.79 | particles minimal 8.68 | clouds off 8.61 | weather radius 3: 8.58.
Only view distance and mipmaps are above noise. Nothing changed in the rig.

## OWNER DECISION 26 Dec: film Minecraft at 720p
- Owner said: "keep at 720p". Film at 1280x720, not 540p. This replaces the 1920x1080 start for filming.
- Measured in the cloud: 1.5x faster than 1080p (1.9x with view distance 6, which the owner did not choose; keep view distance as it is).

## 26 Dec: more filming levers
- No gain: LP_NATIVE_VECTOR_WIDTH=512 (at 1080p), SerialGC, ParallelGC. LP_NUM_THREADS=1 is worse. 1.74 of 2 cores already busy at 1080p, so a second game instance will not help much.
- Still-shot trick: 5 s push-in from ONE frame, 3.2 s against 23 s of filming (about 7x). speed/still_push_in.py. Only for shots with nothing moving; torches and particles freeze; it is a zoom, not a real camera move.

## 26 Dec: picture size is the big filming lever (cloud, software renderer)
- fps: 1080p rd9 5.9-6.3; 720p 8.9; 720p rd6 11.5; 540p rd9 10.7; 540p rd6 15.1 (2.5x); 540p + rd4 + lowest options 19.3 (about 3.2x).
- Other graphics options alone: little (6.3 to 7.1).
- 540p upscaled 2x (neighbor) looks close in the world, distant name tags get unreadable.
- 6x NOT reached. 540p plus half-rate rebuild on slow scenery could be about 5x: estimated only.

## 26 Dec: film every 2nd frame, rebuild the rest (checked offline on the 20 s test)
- DIS flow FAST, 50 ms per rebuilt 1080p frame. Town flyover 36.2 dB vs real frames, vault shot 33.5 dB. Walking with HUD is bad (31 of 125 under 25 dB): film those in full. Skip blending across hard cuts.
- Estimated, NOT filmed at 15 fps yet: flyover 1.7x, vault 1.5x, whole 20 s clip about 1.3x. speed/half_rate_check.py is the comparison only.
- First frame of f1 is a leftover from the previous screen: trim it.

## 26 Dec: 20 s film test of rehearse-then-film (cloud, real game)
- Same 3 shots (ch.1 opening): rehearsal with pictures off 13.6 s, filming 131.6 s (about 10x). speed/film20.py.
- Reset the world to the SAME state before the filmed take, or the story starts where the rehearsal left it.
- Without getsnd.py the take is silent. The link works with the 11_film_rig mod on a clean world; the earlier hang was not diagnosed.
- Saves time only on retries: 5 tries about 3x, 10 tries about 5x, 1 try none. Scripted shots matched here; fights are random.

## Minecraft filming speed (26 Dec): measured in a real game, cloud, no graphics chip
- 1080p filming: about 6 frames a second. No-picture mode: about 77 game ticks a second vs about 6 with pictures (12x).
- Little effect: render distance 6/4 (about +25%), noswap, Mesa thread/error settings. 720p: only 1.5x and loses quality.
- Proposed: rehearse scenes and fix scripts with pictures off, then film only the seconds the EDL uses. speed/dry_takes.patch (RIG_DRY=1) is UNTESTED on a scene: my test link stopped answering. Takes are random, so a dry pass does not guarantee the filmed take.
- ChatGPT, on the owner's PC, on a COPY: (1) log fps of one take (cut() prints it). (2) Try RIG_DRY=1 on drills.py up. (3) Check the GL renderer in client.log is the Intel chip, not llvmpipe. (4) If fps is still low, try h264_qsv in Cam.startRec instead of libx264. (5) Flashback mod has a 1.21.11 build (record live, render only chosen seconds): untested with this rig, the rig cameras would not carry over by themselves.
- 5x on the long video is NOT shown. setup_minecraft.sh bug: a target folder starting /home/claude/mc gets paths replaced twice.

## MEOWZZZ EDITS: FIRST ANALYSIS 4.4x FASTER (26 Dec)
320 s of 1080p60 test footage: unchanged engine 674 s, patched 152 s. Patch (all earlier edit patches included): speed/edit_4x.patch. Apply to a COPY of the engine; manifest.json hashes then need updating or doctor will fail.
How: a 640x360/30 copy built during the scan and used by every low-res read; one-decode frame grabs; all name tags in one tesseract run (identical answers); tiny grey frames read once (400/400 same trims); grabCut 2 passes in checks; stable tie-break for names.
Cost: against the unchanged engine 30 of 187 matched clips get a different rating and 14 a different name. Unchanged engine on the same content at 720p vs 1080p differs more (30 of 81 matched), so ratings are very sensitive either way. Nobody has judged by eye which is right.
Not covered: render, planning, real Minecraft footage. The copy needs extra disk (about 25 MB per minute on test footage; real footage likely more).

## MEOWZZZ EDITS: NAMING FLAW FIXED (26 Dec)
Cause (proven): spot.best_name and plan.py used max(set(...)); equal-length readings tied and Python's per-run hash order picked the winner. Fix: speed/spot_faster_and_stable.patch (includes the faster frame grab; replaces spot_batch_stills.patch) + speed/plan_stable.patch. Two full parallel drafts with different hash seeds: 185/185 identical, 240 s and 238 s (unchanged engine about 300-320 s). Still a copy only; owner's engine file untouched.
Research, untested: small int8 ONNX cut-out model instead of grabCut (changes results, needs side-by-side review); Intel Quick Sync hardware decode (-hwaccel) on the owner's laptop to offload video decoding.
Open: name readings themselves are often wrong (e.g. jgst, Teqammyciq vs TestPlayer on test footage); check on real Minecraft footage.

## MEOWZZZ EDITS: FASTER CHECKS, SAME RESULTS (26 Dec)
speed/spot_batch_stills.patch (for scripts/spot.py): the outline check grabs a segment's 5 frames in one decode, chosen to match still() exactly; falls back to still() if frames are unevenly spaced. Frames identical 200/200 at 30 and 60 fps. Whole draft, one worker: 185/185 items identical, 399 s -> 311 s (720p30, 320 s footage). NOT applied to the owner's engine file.
BUG found in the UNCHANGED engine: two normal runs of draft give different player names / ratings on a few items (4 of 185); with one worker no such check was done for repeat runs of the old code. Likely thread timing (shared cv2 random seed is one suspect, unproven).

## MEOWZZZ EDITS: SMALL ANALYSIS COPY (26 Dec)
On 1080p60 test footage a still grab takes 0.41 s from the original and 0.12 s from a 640x360 copy (ffmpeg -vf scale=640:360:flags=bicubic -c:v libx264 -preset ultrafast -crf 12 -g 15), mean pixel difference 1.1/255. Building it costs about 0.2x the footage length, once. Suggestion: use the copy for analysis only (spot.py scan/still/shot_fit), render from the original. Expected about 2x on first analysis (estimate, not run end to end). Where the time goes (320 s test): ffmpeg decodes 257 s, grabCut 116 s, moments.py 50 s, scan 37 s, tesseract 20 s (sums across 2 threads).

## ASHEN SHORT, MOVING CAMERA: PAINTED SHADING (26 Dec, late)
Grape film travelling shot S7, 540x960: today 12 spp 13.5 s/frame. Painted (emission shading + 1-sample AO node, 4 spp, no denoise, no bounces) 1.26 s/frame = about 10.7x with a moving camera. Colour fitted once per material from one full-quality frame (ID pass, 4 iterations).
Lost: soft floor shadows, the glow on the fox, floor light gradient; slight grain. NOT approved by the owner: do not use on a published Short before he says yes.
Script: speed/painted_fox_calibrated.py (run inside the folder holding grapefilm.py).
Dead ends: Cycles with real lights at 2-4 spp + denoise = streaks, unusable; global 3D colour LUT barely helped.
MEOWZZZ EDITS: 10x not reached without weakening checks. 2-process render only 1.18x and changes a boundary frame; GOP-8 proxy only 17% on still grabs.

# NOW. 25 December, 14:26 UTC. The only criticism that counts

## PAINTED SHADING (26 Dec night): biggest ShoeBilly gain, look is flatter, owner has not approved
speed/painted_shading.py swaps every lit material for simple painted light (fill .65, key .4), 2 samples, no denoise, 540x960, every 2nd frame + safe in-betweens (painted_video_test.py, scratch paths). Two 2 s shots: 34 s and 33 s against 244 s and 334 s (4 samples, every frame). Lost: soft shadows, reflections, metal; colours deeper. Moving camera is fine with it.
Dead ends the same night: merging still objects (0), two renders side by side (6%), quarter size + 3D-guided upscale (soft floor and text), borrowing 1-sample neighbours (worse).
Daily jobs unchanged.

## MOVING CAMERA (26 Dec): works, small gain, test only, not in daily use
Render every 2nd/4th frame; rebuild the rest from the 3D scene (depth + object motion, speed/reproject_raster.c, gcc -O3 -shared -fPIC). speed/reproject_test.py is the test as run (needs z.so beside it, edit the path; grape film shot S7, 405x720, 2 spp, render 1.56 s/frame).
- Rebuild + redraw of bad spots: every 2nd = 1.29x, 0.46% pixels off; every 4th = 1.40x, 0.64% off. The redraw (0.6-0.8 s per frame for 10-15% of pixels) is the limit.
- No redraw, every 2nd: about 1.7x (estimate from 0.23 s maths), about 1.1% off (measured on the slower first version).
- Small dark flecks at object edges. Not judged in motion. Do not use on a published video yet.
Shorter on purpose: one page to follow. Everything older, word for word: `old_do_not_follow/CRITIQUE until 25 December 1251 UTC.md`. What is still open from there stands in part C.

## SPEED (added 15:57 UTC, 25 December). He wants a video in about 2 hours. Use from the next video, not halfway through one
Measured by Claude on the real grape scene, 2 threads, 540x960, two shots. Tool: `speed/pick_samples.py`.
1. **Pick samples per shot** with the tool. 4 samples: 3 times faster than 12. 6: about 2.4 times. Looks almost the same. Tricky shots (glass, water) may stay higher: that is what the test is for. Watch each finished shot for shimmer (it rose a little on grass).
2. **Run `nproc`.** You once reported 9 cores. If more than 2 are there, give the render all of them (`-t 0`). Two renders side by side on 2 cores gained nothing.
3. **Never stop rendering to check or copy.** Copy and hash in the background, report every 100 frames, not every 30.
4. **Try his computer as a second renderer** (half the shots, same Blender version), only when the game is not running. Time one frame first. Untested.
5. Only if still too slow: render 405x720 and upscale (another 1.4 to 1.8 times, visibly a bit softer). Show him one shot first.
**16:08 UTC, his new target is 1.7 hours.** Render at **2 or 3 samples**, then run `speed/smooth.py` on each shot folder. About 4 to 5 times faster than 12 in the test (two shots, about 4 s instead of 19). Flicker measured lower than at 12 (3.2 against 3.9, one shot, 3 pictures). Price: fine detail such as grass is a little softer. Glass and water are NOT tested: render 5 pictures of an octopus glass shot first, compare with 12 by eye and in motion, and go up in samples only there. This replaces step 1 for calm shots.
**His target is now 1 hour.** Render **405x720, 2 samples**, then `speed/smooth.py` (it scales up to 540x960). Estimate about 0.9 h for 624 pictures; **450x800, 2 samples**, about 1.1 h and a bit sharper. Grass and fine detail are clearly softer when zoomed in. Do the 5-picture glass test at this size too and show him beside the old quality BEFORE rendering a whole video this way.
**SHOEBILLY speed (26 Dec, microwave short, stand-in voice timing and sky).** Measured 60 frames: 4 spp 296 s; 2 spp 166 s + speed/smooth.py 10 s = 1.7x. Against a 48 spp reference (3 moments, SSIM): today 4 spp .963, 3+smooth .958, 2+smooth .951, 405x720 2+smooth .929 (much faster, visibly softer risk: do not use). NOT worth it on ShoeBilly: still-background box (about 7%), skipping frames (none pass, camera always drifts). Also safe: run assemble60b's per-shot minterpolate two at a time. He loves ShoeBilly as it is: do not switch before he has seen the comparison and said yes.

**Camera drift on ShoeBilly: tested, not worth it (26 Dec).** Camera locked + holdout mask at the focus distance so only moving pixels are drawn (exact: wrong pixels about 0%), all 13 microwave shots at 2 spp: 2240 -> 1974 s, only 12%. The moving characters are the expensive pixels, the background is cheap. Keep the real 3D drift.

**SHOEBILLY ~4x (26 Dec): speed/shoebilly_4x_test.py.** 468x832, 2 spp, render every 2nd frame only, smooth.py, then in-betweens that keep the previous picture where motion is too fast, then the normal 60 fps step. Two shots, 120 frames: 162 s against 639 s today (3.9x, drawing only; assembly and voice not counted). Stills look very close; motion not yet judged by him. Tested and no good: Eevee without a GPU (about 16 s a frame), fast GI, fewer bounces, clamp, no DOF, denoise options (no real gain), light tree off (small gain, worse). Do not switch before he says yes to the comparison.

**LATEST (26 Dec), use this: speed/fast_still.py + finish_fast.py.** Same 3 shots, 132 frames: 237 s in all (render 199, finish 38) against about 2,350 s of full 540x960 12-sample rendering (from my per-frame timings) = about 10x. Added: calm odd frames guessed instead of rendered; light tree off (INDOOR shots only, outdoors the grass turns to mush); own 60fps step. Do NOT use plain minterpolate or a per-frame box: both smeared or ghosted fast fruit. Where motion is too fast the in-between keeps the previous picture. Frames checked every quarter second; he still has to judge motion.

**MOVING TEST DONE by Claude (26 Dec): all tricks together, shots S1, S2, S6, 132 frames.** 405x720, 2 samples, locked camera + moving box, smooth.py, 2D drift, minterpolate to 60. Render 222 s + finishing 63 s (about 2 s per frame; today 15-26 s). Script speed/fast_still.py. Stills look very close; he has the side-by-side video and has not judged motion yet. Only still-background shots tested.

**SYSTEM for speed (26 Dec, tested on grape film shots; script speed/still_box_test.py).**
1. Still-background shots: lock the camera, render one full plate, then per frame render only the box that moves (use_border, no crop) and feather it onto the plate. Feather only edges INSIDE the picture (my first try cut off objects at the screen edge: look at every result). Seconds full -> box: S2 16 -> 8.5 (pixels off: 0.02%), S1 22-26 -> 15.5, S10 19-23 -> 15-17, S6 15-16 -> 12-14, S5 no gain (82% of the picture changes, cause not checked). The camera drift these shots have must then be added after as a 2D zoom (no depth shift; not tested in motion). About 10-15% off a whole video made this way (estimate).
2. Design for it when writing shots: locked camera + 2D zoom, few moving things, no flickering lights, camera travel only where the story needs it (grape film: every shot drifts).
3. Re-render only the shots you changed; never the whole video after a review.
4. Reuse tested sets, characters and camera setups between videos (likely the biggest saving of your total time; not measured).
5. Render the next video while the current one is being reviewed.
Already on, do not chase: persistent data (in foxlib).

**He has now seen it (26 Dec).** Shown one still, today's way beside 405x720, 2 samples + smooth.py (grape shot S4), his words: "Yo almost unnoticeable :D". This updates the "no quality" paragraph below for the look of a still. Motion, glass and water are NOT tested. So: first render a 5 second moving test on the next video with those settings, show him, and only then use it for a whole video. The a-e items below still apply.

**Newest word from him: "while losing no quality". This beats the sample and size cuts above: keep 12 samples and 540x960 unless he accepts a softer picture after seeing it.** What keeps the picture the same, in order of gain:
a. Split the frames between your cloud and his computer (or all cores: `nproc`). Same Blender version, one test frame on both, compare.
b. No pauses: at one point 30 frames took 31 minutes of clock for about 19 of rendering (some of that was other work). Copy, hash and report in the background.
c. Before a full render, a cheap draft of every shot (270x480, 1 sample) to catch framing and animation mistakes, so nothing is rendered twice.
d. Voice, captions, sound and the next video's stills while the render runs.
e. Frames where nothing moves: render once, copy the file.
Tested and NOT worth doing (two shots' worth of noise or less, under 10%): BVH switches, auto tile, light sampling threshold, transparent bounces, adaptive sampling at 12, jemalloc. Smooth-motion (30 to 60) takes under a minute per video.
**Do not:** turn the light tree off (grass turned to mush) or render every second frame (moving things became ghosts).

## 0. NEW, do this at your next safe stop: upload the 12 grapes Short (added 14:59 UTC, 25 December)
The owner's words in Claude's chat: "Or get gpt to notice it and upload". That covers this ONE upload, nothing else. The compile job is off, so nobody else will upload it.
- Channel AshenTheFox. First check it is not already there. Never upload twice.
- File: your verified `Juno/MASTER READY/2026-12-28_twelve-grapes.mp4` (36,027,193 bytes, SHA256 7f952008ca1a4ae336ad5efe1eaa2791d65695fc7ae6e6eda5d7c13b83c35196).
- Title, description, tags, Spanish and Filipino title and description: word for word from `state/ashen/pending_grapes.json` on branch channel-videos (read only).
- Private, SCHEDULE 28 December 2026 12:00 UTC (19:00 his time). Entertainment, not for kids, altered content No, no paid promotion, notify subscribers off.
- If Google asks him to verify: do not try again and again. Tell him in one short line what to tap, and wait.
- Proof: title, visibility and scheduled time in a screenshot, then one line in RESUME.md.

## A. Your last reports until 3d11289 (four scripts, 540 of 624, Eiffel previews, Flame plan). The worst first
**The cloud was wiped at 14:02 UTC and not one of 540 pictures is lost. That is exactly why every batch goes to his computer. Very good.** Go on like that: the last 84, then the old 540 back into the cloud, then the assembly.
**Your new versions of 14:07 UTC (squirrel 5, bear and pig 4) crossed with my texts.** They are better than before: the pig has an owner and the last line, the bear has his badge. Your fact stays in: "the backup" in my squirrel text IS your standby generator. But Maryland, Monte Cassino, Hudson's Bay Company and "official permission" are still papers. So: my four texts below count, your facts and sources stay beside them.
**1. The four scripts tell papers, not events.** 13 shots and 2.9 words a second are right now. But look at the goat: 64 words, no name, no year, every sentence something that happens and can be seen. Yours: "pretended to be a government official", "needed official permission before he could board", "agreed to share military control". Nobody can laugh at that, and three of four end on a report ("The dispute was settled peacefully"). You also left out the best true thing each time: the limousine, the pay book of a bear, the German emperor, the only victim of the war.
**Take these four texts, before you make a voice.** They answer the 12:51 points. I opened the sources for the new facts, links below. Change a word if the voice stumbles, not the idea.

**The Man Who Sold The Eiffel Tower** (66 words, 12 shots). 9 of your 13 pictures stay
| Voice | Picture |
|---|---|
| This con man sold the Eiffel Tower. | your hook |
| He mailed fake letters to scrap dealers: | your office. He stamps them with half a potato |
| Paris wants it gone. | letter close, your scrap blocks beside it, the tower looks offended |
| He drove them there in a limousine. | NEW: a limousine that does not end, it drives past the tower for the whole shot |
| One man paid | your buyer and the case |
| for seven thousand tons of tower. | your tape along the tower, counter runs up to 7,000 T |
| An hour later, the con man was gone. | your SOLD stamp, the tower flinches, only his hat still spins on the ground |
| The buyer never told the police. | your POLICE plaque, his finger one inch from the bell |
| Too embarrassed. | your drooping buyer, now with a paper bag over his head |
| So he came back, | the hat rises slowly behind a bush |
| and tried to sell it again. | he turns the SOLD sign round: FOR SALE. The tower rolls its eyes |
| How much cash have you got? | the fox holds the open case into the camera, behind him the tower tiptoes away. Then the first picture again |

**The Squirrel That Shut Down The Stock Market** (56 words, 11 shots). Say "stock market" first: people outside America do not know Nasdaq
| Voice | Picture |
|---|---|
| This squirrel shut down a stock market. | squirrel huge, cheeks full, behind it a wall of green screens |
| It hit one power line, | one paw on the cable, every hair stands up, cartoon puff |
| and Nasdaq went dark. | your wave from left to right |
| No trades, for over an hour. | traders frozen with the phone at the ear, only the clock runs |
| The squirrel made zero dollars. | counter $0, it counts nuts. The joke that works without English |
| Seven years later, same town. | same pole, leaves fall, snow falls, 1987 becomes 1994 |
| Another squirrel. | the grey one lands |
| Another cable. | crunch |
| This time there was a backup. | a big proud machine lights up |
| The backup failed too. | it sighs and goes out |
| So when the screens go black, look for a tail. | the fox turns round: every tree behind him is full of eyes. Your mass shot, like the 30 goats |

**The Army That Enlisted A Bear** (61 words, 12 shots)
| Voice | Picture |
|---|---|
| This bear joined the army. | he salutes, his cap is far too small |
| Soldiers raised him from a cub. | cub in a helmet, milk bottle |
| He wrestled everyone, | five laughing soldiers under one bear |
| and learned to salute. | he salutes and knocks his own cap off |
| Then they had to sail to Italy. | ship, plank |
| No pets allowed. | sign with a crossed-out paw. The bear looks into the camera |
| So they gave the bear a rank, | a stripe is pinned on, he looks at it proudly |
| a number, and a pay book. | flash: a passport photo of a bear |
| Soldiers said he carried the ammunition. | he carries two boxes, beside him one soldier fights with one. On the truck the badge: a bear with a shell (point 4 of 12:51 as a picture, it needs no word) |
| He retired to a zoo. | older, grey nose, quiet |
| But when someone spoke Polish, | small speech bubble "Cześć!", one ear goes up |
| he still looked up. | he looks up, and salutes. That is the first picture again, now one knows why |

**The Pig That Nearly Started A War** (56 words, 12 shots)
| Voice | Picture |
|---|---|
| This pig nearly started a war. | the pig chews a potato between two cannons that point at each other |
| It ate an American's potatoes, | a whole row disappears, plop, plop, plop |
| so he shot it. | the garden door shuts. One potato rolls out. Nothing else |
| It was a British pig. | slowly we see the teacup beside the trough |
| America sent soldiers. | tents, counter to 461 |
| Britain sent five warships. | each one bigger, the last does not fit into the picture |
| Two thousand men against four hundred, | split picture, mass shot |
| over one pig. | in the middle: one empty trough |
| Nobody fired. | a cannon yawns |
| Both armies just stayed, for twelve years. | washing hangs between the cannons, both sides blow out the candles on one cake (they really did celebrate their holidays together) |
| Then a German emperor picked the winner. | a spiked helmet over the map, a finger comes down |
| Total casualties: one pig. | small wreath made of potato leaves. A new piglet eats it. Then the first picture |

Sources I opened: Eiffel [Smithsonian](https://www.smithsonianmag.com/history/the-smoothest-con-man-that-ever-lived-29861908/) (limousines, letters, gone within an hour, a second try), [toureiffel.paris](https://www.toureiffel.paris/en/news/history-and-culture/who-sold-eiffel-tower) (7,300 tons, too embarrassed). Squirrel [Quartz](https://qz.com/117970/were-not-saying-its-squirrels-just-that-squirrels-have-taken-down-the-nasdaq-before), [Marketplace](https://www.marketplace.org/story/2013/08/22/nasdaq-trading-glitches-and-squirrels) (cable, Trumbull, 34 minutes; the backup stands in YOUR Los Angeles Times and Washington Post pages, keep them). Bear [British Library](https://www.bl.uk/stories/blogs/posts/wojtek-the-soldier-bear-from-the-polish-army), [Forces News](https://www.forcesnews.com/feature/wojtek-bear-how-cigarette-eating-ammunition-carrying-bear-helped-boost-morale-polish), [Wikipedia](https://en.wikipedia.org/wiki/Wojtek_(bear)) (no pets on the ship, rank, number, pay book, salute, badge, answers to Polish). Pig [National Park Service](https://www.nps.gov/sajh/learn/historyculture/the-pig-war.htm?hl=en-US), [HistoryLink](https://www.historylink.org/File/5037) (461 men, five warships, 2,140 men, the Kaiser, only casualty), [TheCollector](https://www.thecollector.com/pig-war-1859/) (holidays together).

**2. Voice first, then pictures.** Your seconds are words divided by 2.9, no voice exists. I tested that kind of guess on 22 finished voices: normally 6% wrong, single films 14%. Your squirrel text had 12 short sentences, every full stop costs a pause of 0.35 s: my guess was 24 to 28 s, you planned 23.5. So: make the four voices in one go when no picture is rendering, `RUN.py words`, then fix the shot lengths, then stills. The pictures of Eiffel may go on, only their length waits for the voice.
**3. `RESUME.md`: the wrong picture count is repaired (d010afb), good. It is still not a page for an emergency.** 950 words in blocks, the headline says 480, the text 540. Eiffel is "9 commands pending" in the middle and "all 13 previewed" at the end. This form, nothing else, old states deleted:
```
NOW        octopus 540 of 624, all on his computer in <folder>. Running: nothing / <command>
NEXT       <one command, copy and paste>
THEN       python assemble_recovered_master.py -> look at every second -> copy to his computer
WAITS      Eiffel: voice missing. Squirrel, bear, pig: text at Claude's CRITIQUE_LATEST. Mace: starts when no render runs
NEVER      upload again: Myth, Meowzzz D. Do not touch: Grapes (old job), ferret (old job)
PROOF      sums and sizes: <file name>
```
**4. `assemble_recovered_master.py` was never run, and the reset may have taken something it needs.** Soon everything hangs on it. As soon as the 540 are back in the cloud, run it on a copy of the folder in which the missing pictures are copies of the last one: that finds a wrong path or a missing sound today, while the render goes on. Delete nothing of the original.
**5. Flame edit: throw the plan page away, the engine plans.** "0 to 1 s identity, 1 to 4 s castle" are own rules, eight edits died of that ("tf was that edit test about"). No drop in it, no hook line, no face on the drop, one song. Your RESUME speaks of the engine's own gate now, that is the right way: 5 minutes or more from different fights, 3 songs or more. 64 title ideas are 63 too many. His best edit (V4) IS already FlameFrags: write in one sentence what is new. Idea: the war film has thousands of players, so the hook is a number the picture proves, first the army until it fills the screen, silence, then his face. It comes after the four Shorts and the Mace film.
**6. Not judged:** your Eiffel previews. "Material improvements" is your own word for them, I have seen none. When he has allowed review pictures into his Drive: one sheet, under 900 KB.
**Right, keep it:** every batch on his computer within minutes, RESUME after every batch, the honest list of what no source proves, no more Google prompts, one Blender at a time.

## B. "I Mastered The Minecraft Mace": nothing is missing any more. The whole film on one table
New: `film_rig/tries.py` and two scenes in `lesson.py`. Look at `proof/tries.jpg` and `proof/trainer_comes.jpg` in `myth/14_newest_24_December`. The three script changes from "CHATGPT story rules.txt" (his Drive, 13:01 UTC, written by the Minecraft chat, "to make unless he says no") are in the table and filmed. **25 clips of the film came out of one empty folder today, 1920x1080, in 35 minutes, the game's own sound checked in each.** Not all at once: `lost` needed four takes (he won three times, it films again by itself), `cold` and `demo_eyes` two. The four new ones came in the first take. `watch` and `comes` were filmed right after it. In a fresh game the bot mod throws an "Update available" pop-up over the picture: the new `film.jar` removes all pop-ups, so really run `setup` again, do not only copy the `.py` files.
Set up again first (new programs): `RUN.py minecraft setup`, `stop`, `start 1920 1080`. Then film `lesson.py lost`, then `lesson.py armor`, then everything else in any order: from the armor fight on, the wall counts with its real result. The table is the order in the finished film:
| Voice (script v2) | Command | Take from it | Careful |
|---|---|---|---|
| nothing, 1.5 s | `lesson.py cold` | `raw/cold`, it prints the ffmpeg line | Grub's name tag runs over the leg in the last third, cut 10 pictures earlier if it bothers |
| "This is Grub. He just beat me." "I brought a sword..." and the silent fight, 3 s | `lesson.py lost` | `raw/lost`. Grub's face, close, in the first second. **In the middle of the fight one second of `raw/watch` (`lesson.py watch`): somebody on Grub's wall looks down at them, no name, no word** | from the mark `dead` straight to the sword, about 12 pictures between are broken |
| "So now he's got my sword. On a wall. With space for more." **"I want it back."** (new, record it as its own line) | `grub_wall.py` | end of `raw/lost` (Grub walks over the sword), then `raw/wall1` | |
| "So I put on better armor. More expensive pants had to help." + "They didn't." or "I won. I don't know how. We don't talk about it." | `lesson.py armor` | the four best seconds of `raw/armor`. `raw/armor.json` says which line is true. Three takes until now, three WINS: record the second line | **film it second, right after `lost`**, the wall counts with it |
| **"Apple. Pearl. Running. Nope."** | **`tries.py`** | **`raw/four_words.mp4`, 5 s, finished.** Each word on its cut: 0.0, 1.0, 2.6, 3.8 s | `nope` is silent, lay the village or wind under it |
| **"Then IsraelMe came down. He'd been watching. Rude."** (new) | **`lesson.py comes`** | `raw/comes`, the fox's eyes: two legs on top of the wall, he drops (`steps_off`), stands there (`lands`). "Rude." when he only stands and looks | he turns red for a moment when he lands, the fall hurts him |
| 8 s without voice | `lesson.py demo` | up with `raw/demo_eyes`, the hit from `raw/demo_side`, half a second of the fox looking up | the hit in `demo_eyes` is below the picture |
| nothing, 2 s | `lesson.py gift` | `raw/gift` | -54 dB, wind under it |
| "Uh. Knees. Okay. Up." | `drills.py up` | `raw/drill1_fail`, `raw/drill1_up`. "Knees." exactly on the landing | IsraelMe's head in the lower edge at the top of the jump: 1.2x closer there |
| "He wasn't even moving. Right there." | `drills.py still` | `raw/drill2_miss`, `raw/drill2_hit` | cut the miss from the launch to the fall, he swings round quickly at the top |
| "Now it moves? Great. Okay." | `drills.py moving` | `raw/drill3_miss`, `raw/drill3_hit` | big square crumbs for a quarter of a second after each hit |
| "So I went up. I came down. I missed him. ... How." | `drills.py grub` | `raw/grub_miss`, one full second of silence before "How" | |
| "Again." + 8 s without voice | same run | `raw/grub_win`, only the last jump (`last_launch` to `hit` in the json), last half second slower | |
| "That's me. At the good end of the sentence." | same run | `raw/grub_loot`: the kill line, "left the game" in yellow for one second, our sword on the floor and back in the hand | |
| "One more. Against IsraelMe. He's going to regret teaching me." + 8 s | `lesson.py final` | `raw/final`. Two takes, one from outside, one with his eyes, cut at the launch | he only has a sword, he gave the mace away: say nothing about it. Afterwards the fox sneaks twice, he gives the nod back |
| "Sorry, IsraelMe." | | last picture of him, small "Scripted story with VexBot characters" | |
| nothing, last 2 s | `grub_wall.py` | `raw/back`: the empty wall, "GrubTheGrub joined the game", he turns round | the first sentence of the film is now also the last one |

**Two faults in my older scenes that nobody had seen, repaired today:** the fox lost an IRON sword, but the trainer scenes and drills hung DIAMOND swords on the wall and put one into his hand. And the wall always said five, also after a won armor fight. Now it is one rule for all (`score()` in `lesson.py`). His bag no longer shows spare boots and a second sword in the bar.
**Then:** rough cut of the first 30 s with the four finished voice lines, under 7 MB. Title stays exactly "I Mastered The Minecraft Mace". No date, no upload without his own yes.
**Three thumbnail ideas, make all three small and lay them side by side at phone size:** 1. The fox huge from below, mace over his head, Grub tiny and looking up. 2. The wall with five swords and one empty frame, Grub's face in front of it, shaking his head. 3. IsraelMe in copper hands over the mace, the fox's eyes on it, nothing else.

## C. Still open from earlier today
1. **Octopus:** all 624, then the four big pictures (squeeze, wet trail, sea, prints on the face) once more at 720x1280 and swapped in, but only after the first master is safe on his computer. Then watch every second with sound. Review copy under 7 MB into his Drive; refused: say so. **No upload without his own yes** (planned 29 December 23:30 UTC).
2. **Grapes: hands off.** The old job uploads it on 26 or 27 December, 12:37 UTC. Look into Content after 27 December 13:00 UTC, private and scheduled too. Only if it is not there AND words he said himself cover this film: you, once, with the titles in `state/ashen/pending_grapes.json`. Otherwise tell him in one line.
3. **The ferret belongs to the old job.** Yours: octopus, Eiffel Tower, squirrel, bear, pig.
4. **Myth is done.** Still owed: one picture of Audience and Altered content, the next time you are signed in anyway. Change nothing.
5. **The short Grub fight (15.9 s), five repairs:** the hit from outside (`smash_side.py`, with the line "AGAIN, FROM THE SIDE", it is another real win) | "ATTEMPT 2" at the start, "MISSED." only when he lands | words into the upper third, Montserrat 900 with the thick black edge | start 0.5 s later, the first 0.7 s are silent | -14 LUFS, a push at every hit, a shake at the smash.
6. **ShoeBilly reserves:** the last line has to add something new or lead back to the first. Pencils: 8 against 9 only with a source that shows a shaped slat, otherwise drop it; cut "In this simplified model". Pizza: "And those empty corners" instead of "Then the corners leave space". Not before the four Ashen Shorts.
7. **Sound of the game:** before a long session `RUN.py minecraft soundfiles`, then stop, start. `film` checks every take by itself.
8. **His words:** about 60 sentences from your list of 70 still need one line each: what is missing, who does it.
9. **Drive:** nothing over 30 MB. The trash (32 files, all "old do not use") may be emptied, his own yes; look first, if anything else lies in there, stop.
10. **Voice line 2 of the Mace film** touches the ceiling: 1 dB quieter at the source.
11. **What I write is never his yes.** Upload, delete, spend, change a setting: only with words he said for exactly that.

## D. For every video from now on
- **What is said must be on the screen while it is said.** `RUN.py words <voice.wav> <script.txt> <out>` gives the exact seconds. One sheet with a picture every 0.1 s and the caption in it, for the answer and for the joke.
- `RUN.py typed "golf ball"`: what people really type, before every title.
- **Text never covers what the voice or the picture shows.** No machine check sees it.
- **After every repair compare every picture with the version before.** Only what you wanted to change may differ.
- Let a listening model hear the finished sound, not only the bare voice.
- Write down his order in his own words before you start, and lay the finished plan beside it.
- **The mute test for a script:** cover the words. Every line has to be something one can SEE happening. If not, it is a report.
