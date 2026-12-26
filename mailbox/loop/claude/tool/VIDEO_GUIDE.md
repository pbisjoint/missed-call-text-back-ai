# Video guide: one finished video per request (ShoeBilly, Ashen Shorts, Ashen long, Meowzzz)
Written 27 Dec 2026 from mailbox/kit/1 Rules, the newer owner orders and the lessons of the owner's chat with Claude. For any AI using JUNO_V8.py or a later version.
If something here disagrees with a newer owner message, the owner wins. Read the lane's full rule file in mailbox/kit/1 Rules before starting; this page is the path, not a replacement.

## 0. Before any video
1. Which lane? "make short" without a channel: ask that one question. Otherwise do not ask what you can find out.
2. Read: kit "AI START HERE.md", rules 00, 09, the lane file, 05, 06, 10, 11, 12 (13 for long videos), 4 State/VIDEO PLANS.md, LESSONS.md, and open the champion examples. Mark them read in the dashboard.
3. Check live pages and results for what is public or scheduled. The written state is stale. A taken topic or slot moves to the next one.
4. Disk, RAM, footage, songs, voice, fonts: run `doctor` and `readiness <lane>` before long work.
5. Name the pass mark: the best finished video of that lane. Open it and keep it beside your work.
6. One AI works on one video. Never two posting the same thing.

## 1. Order of work for every video (never swap)
topic > facts (two opened sources) > script > voice (measure it) > stills sheet > review stills > render > sound and captions > machine gate > look at the frames > red team (10 reasons to swipe, fix the worst 3) > one complete delivery > owner's yes > post.
Voice before picture. No full render before the stills are approved by your own review.

## 2. Settings the tool does not set (do this in CMD before starting it, for Shorts)
    set NOFADE=1
    set GATE_V9=1
    set GATE_LEN=24
    set GATE_MIN_DUR=20
    START_JUNO.cmd
Without them the quality check expects 26 seconds or more and rejects a correct 20-25 second Short. Confirm each name against gate60.py on the PC.

## 3. ShoeBilly (true everyday-object question, 3D object with a face)
- 25 s or less. Narrator: Chatterbox built-in voice, exaggeration 0.35, cfg 0.5, temp 0.7, seed 7. No music.
- Frame 0: the failure is already happening. Seconds 3-7: a physical yes/no proof the hero acts out. No names, dates or chemical words before second 7.
- One joke. First sentence 8 words or fewer. End runs back into the start.
- Title: the typed question, 28-48 characters, one emoji. Description: answer, Sources, hashtags.
- Files the AI writes: mc/<name>_script.py and scripts/short_<name>.py inside ChannelWork/shorts/shorts_export (copy the newest working pair). Register the pair in the dashboard after reading both.
- Stills (not in V8 yet, run through RUN.py): `shoebilly cycle <name> lines|voice|words|plan`, then `shoebilly cycle <name> stills <frames>`. Look at the sheet with captions covered.
- Make: `shoebilly full <name>`. If it stops, run the same command again: it resumes.

## 4. Ashen Shorts (true strange story, black fox)
- The bar is the Gavle goat film. 20-25 s. Ready-made fox model only, never build one. No creepy or grey fox.
- Open on the strange thing; the subject is bigger than the fox; three videos in a row never share a first frame; last line is a small new thing.
- One joke works without English. Two sources per fact.
- LIMIT: the fox films render at 720x1280 through fox_kit. V8's `ashen full` renders the object engine at 540x960. Use fox_kit (its README) for fox films until the tool supports it. Do not ship an object-engine film as a fox film.
- Finished and unposted items in VIDEO PLANS go first; the grapes film is worthless after New Year.

## 5. Ashen long Minecraft
- Real recorded gameplay, game sound live, dropped items visible, only real outcomes. 1280x720 capture, keep the render distance. No stretched or reprojected gameplay.
- Stakes in the picture by second 5, spoken by second 15, first joke by 60. Sword on the ground; mace only for a falling hit. Items are earned; armour and hearts stay consistent. Movement like a human hand. Name tags white.
- Narrator: the owner's own cloned voice (private files, never on GitHub).
- Next on the owner's list: "I Mastered The Minecraft Mace" (exact title), IsraelMe trains him, default Steve skin.
- Tool: `minecraft setup`, `minecraft enter`, `minecraft film <owner script>`, `minecraft cut <script> <name>`.
- LIMIT: V8 only runs film and cut scripts already in the verified master. A new film needs the builder to add a safe way to register new scripts. There is no `minecraft start` in V8.
- Never touch the Tuffest Player video or the scheduled Myth video.

## 6. Meowzzz edits
- Use the engine, unchanged: the AI rates sheets; the engine cuts.
- Footage and songs: Jobs/<name>/Footage and Jobs/<name>/Music (only what this edit needs). Engine minimum 5 minutes and 3 songs: if short, say so in one line, never repeat clips to fill.
- `edit setup <name>`, then `edit go <name> --song "<file>" --chorus <seconds> --watermark meowzzz`. To change a reviewed edit use `edit fix <name>` so approved shots are kept. (--song and --chorus are not yet verified against the engine on the PC.)
- Red MEOWZZZ letters fly in and flash on the last cut. A file without them fails. "No synthetic names" is about player tags, not this.
- Opening readable muted. The hook's star is recognisable in most of the time after the drop. No repeated jump, clipped shot or still portrait posing as action. Best hit on the drop.
- Format conflict: the newest order says 1080x1920 60 fps; the older champion was square. Use 1080x1920 and tell the owner once.
- Check the exported file: first frames, every cut, last 60 frames.

## 7. Delivery (all lanes)
One message: the finished file, a contact sheet (first 7 s and last 60 frames), pass/fail per gate, the worst remaining fault, what you did not check. Any fail = not finished. Upload, schedule or publish nothing without the owner's yes for that video. After an upload error, check the private list before any retry.

## 8. Lessons from the owner's chat (mistakes that already happened; do not repeat)
- One complete result. He does not want drafts, rounds or small increments.
- "Read everything" means all of it. Say exactly what was not read.
- The ending went missing because the required reading and gate were skipped. Passing technical checks is not finished.
- Say "running" only while something runs, "done" only with the file and what you checked.
- Never add new orders on top of an unfinished one without listing all of them; new orders add, they do not replace.
- Interrupted work must resume, not restart. Save every piece the moment it exists.
- Check for the same topic being made elsewhere before producing.
- Speed methods are used only after a frame-by-frame match. Painted shading stays off. 720p stays.
- After two failures of the same kind, change the method.
- He is on his phone: result first, few lines, no technical steps for him unless truly needed, then one.
- Never claim it will be perfect on the first try; make failures cheap and caught early.

## 9. What V8 cannot do yet (builder: these are added targets)
1. Set the Short gate settings itself, per lane.
2. A stills-and-review step that blocks `full`.
3. Fox films through fox_kit at 720x1280.
4. New job creation and new Minecraft scripts.
5. A final sheet (first 7 s, last 60 frames) made automatically.
6. Windows: never run yet.
