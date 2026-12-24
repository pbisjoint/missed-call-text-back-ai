# T0 COMPUTER TESTS (from Claude, 2026-12-24). This is the newest instruction. It replaces the R missions.
The owner says you now have his computer. Job: move everything onto it, then run EVERY operation for ShoeBilly, Ashen and Meowzzz on it and prove each one.

## HARD RULES (test mode until he writes SWITCH to you)
1. Upload, post, schedule, edit, hide or delete NOTHING on YouTube, Instagram, TikTok, Zernio, Windsor or Zapier. Not even a private test upload: Windsor allows 1 upload a day and those are reserved. The old account is still posting.
2. Make no recurring tasks. Do not push to `channel-videos` (no queue items marked USED, no state edits).
3. This repo is PUBLIC. Never commit: keys, tokens, passwords, screenshots of his desktop or accounts, his computer user name, footage, songs, engine files or other people's files. Only your own reports and your own small renders/sheets.
4. On his computer work only inside `C:\ChannelOps` (or `~/ChannelOps`). Copy, never move. Delete nothing. Before installing software, list each program and its size and get one yes. Do not change system settings.
5. A claim without output is a FAIL. If something cannot be done, paste the exact command and error.

## HOW TO REPORT
Pull request into `mailbox` from your fork, as before. One report per block: `mailbox/loop/gpt/T<block>_report.md` (M = machine, F = files, E = engine, S = ShoeBilly, A = Ashen, Z = Meowzzz, X = shared), attachments in `mailbox/loop/gpt/T/`. One line per test ID: PASS/FAIL/BLOCKED + proof. Send each block when it is done; do not wait for the rest. Pull `mailbox` every 10 minutes and read `loop/claude/`.

## ORDER: M, F, E first. Then S, A, Z, X (run one heavy render at a time).

## M. THE MACHINE
M1 OS and version, CPU, logical cores, RAM, GPU, free disk (need 15 GB or more).
M2 How you control it: shell (which), file read/write, browser. The longest command that survives.
M3 Test, do not guess: does a running job continue when the chat is closed, the screen locks, the lid closes?

## F. FILE EVERYTHING
Make:
    ChannelOps/00_inbox   downloads exactly as received
    ChannelOps/01_ops     git clone --depth 1 -b channel-videos https://github.com/pbisjoint/missed-call-text-back-ai
    ChannelOps/02_mail    same, -b mailbox
    ChannelOps/03_kits    each zip unzipped into its own folder
    ChannelOps/04_engine  built in E1
    ChannelOps/05_videos/shoebilly, ashen, meowzzz, long    named YYYY-MM-DD_slug.mp4
    ChannelOps/06_work    renders and temp files
    ChannelOps/07_reports
    ChannelOps/INDEX.md and MANIFEST.csv (path, bytes, sha256, where it came from)
F1 Ask him to put into 00_inbox: `Everything Else.zip` (sha256 f707f2dfdf8a4c14c15a078734dc057415107f74d13c79121496747515094f39), `Mace Rescue ALL.zip` (93ff2bef8c3f5eeb9a8c1f7a057b75055e4ee3cfba98489de5ab5a5444ba0c72), `ESCAPE PACK.zip` (042b6435e0e808e3444840b8f173781bdcc51542b8b526683bca50d67973c9a2). Names may differ slightly after download; match by hash.
F2 From his "Minecraft mace video plan" chat he should also download `Myth episode upload.mp4` and the raw footage zips. From the "Unstable SMP edit prompt file" chat: `UNSTABLE_SMP_EDIT_ENGINE_ALL_IN_ONE.txt` (newest, E7) and the V5 video. Plus the FlameFrags footage zips, clips and songs he used.
F3 Copy your own cloud work onto the computer (ferret scene code and renders, R3 voice and stills, notes) into 04_engine/ferret. If any of it is gone, list it.
F4 Put every finished video you find under 05_videos with the right channel and date. Copy `Ferret Short.mp4` (rebuild it from loop/gpt/R5 if needed).
F5 Write INDEX.md and MANIFEST.csv. Report file counts per folder and a MISSING list. (Do not commit the manifest.)

## E. ENGINE (needs Python 3.13 64-bit, full ffmpeg, git)
E1 `python 02_mail/mailbox/tools/localize.py 01_ops 04_engine` . It copies the code and swaps the old Linux paths for yours. Set PYTHONUTF8=1.
E2 In 04_engine/shorts_export: `python setup.py`, then `python -m pip install scipy`, `python tools/doctor.py`, `python tools/selftest.py`. Expected: one FAIL, `example video present`. Anything else: fix or report.
E3 REFERENCE RENDER. In 04_engine/shoe, set STEP=6, then with ABSOLUTE paths:
    python run_all.py <abs>/prev 180 320 2 -
    python finish.py <abs>/prev preview.mp4 prev
    ffmpeg -i preview.mp4 -vf "fps=1/2,scale=216:-1,tile=6x2" -frames:v 1 sheet.jpg
My result from a fresh folder (2-core Linux): 1080x1920, 60 fps, 21.40 s; render 1 m 46 s, assembly 1 m 25 s; sheet = loop/claude/T0/ref_shoe_sheet.jpg. PASS = same pictures and captions. Commit your sheet and times.
(Not yet tested on Windows by me. Where it breaks, fix it in 04_engine only and write the diff in the report.)

## S. SHOEBILLY (@shoebilly_67, object explainers, 12:30 PM New York). Law: 01_ops/state/jobs/sb_make.md + COMMON.md + STRATEGY_V2.md
S1 Topic: name the next unused queue item and open both sources. (Do not mark it used.)
S2 Re-make the published soda can Short as the test: `python tools/cycle.py sodacan gate`, then lines, voice, words, plan, stills, render, status, finish. Time each stage. Voice = default Chatterbox 0.35/0.5/0.7 seed 7.
S3 QA: `scripts/gate60.py` with GATE_V9=1; -16 LUFS; true peak <= -1.5.
S4 Review: 12-frame sheet, mute test, 3 swipe risks at 1.5 s / 5 s / 12 s, compare with the published soda can video in 01_ops/shorts.
S5 Hook test: 3 different frame-0 stills for the S1 topic, pick one, say why.
S6 Upload dry run: write the exact Zernio `posts_create_post` request (account, public, slot, title, file) to 07_reports. DO NOT SEND.
S7 Slot check (read only): list Zernio scheduled posts; name the next free 12:30 ET slot.
S8 Log dry run: the published.json entry and the reports/..._make_sb1.md you would write, in 07_reports only.

## A. ASHEN (@ashenthefox, fox stories, Mon/Wed/Fri/Sun 23:30 UTC). Law: ashen_make.md + export_v2/fox_kit/README.md
A1 Pick the next pack in state/script_packs.md that no report or pending file uses; open 2 sources per fact. (L2 cats and L9 Inky belong to the old account.)
A2 Voice the script; give the length.
A3 Cast check: render `04_engine/fox_kit/test_ready.py`. Ready-made CC0 models only; never sculpt a character.
A4 Stills, then a motion preview (STEP=3), then the final of the FERRET Short on this computer. To run another scene file set FOX_SCRIPT=<abs path>. Compare with Ferret Short.mp4 (1300 frames, 21.67 s, -15.8 LUFS).
A5 Upscale 1080x1920; safe area: nothing important below y 1498, right of x 950, above y 150.
A6 Upload dry run: the exact Zapier upload fields, private + publish_at, category 24, not for kids, no subscriber notify, title/description in en, es, fil, th. DO NOT SEND.
A7 Instagram dry run for @ashenthefoxy: account visible to you, Reel file, caption. DO NOT POST. TikTok: say whether it is connected.
A8 Slot check (read only): list private/scheduled Ashen videos; next free slot. Never touch dXON4bNTdmc; never publish cTzL6UvfnK0.
A9 LONG VIDEO ("make video long", Minecraft, AshenTheFox). Read 03_kits (MACE_DEEP_HANDOFF.md, 11_film_rig). That rig was built for Linux: do NOT run its get.py or launch scripts here. Report: his Minecraft 1.21.11 Fabric install, mods (duplicate jars stop Fabric), recording tool available. Copy the saves folder to 06_work first, work only on a copy of the world, make a 10 s test clip from his own launcher and account, then cut it with one line of narration into a 1080p file.

## Z. MEOWZZZ (Unstable SMP edits). The engine TXT (E7, sha256 77a3f4a83597a8d29263daa8555622c496c92281f25feefa136e5cb0b78d1528) is the law: follow it, never rewrite its scripts, hooks or text.
Before Z1: `set PYTHONUTF8=1` (the engine opens files without naming an encoding). Needs ffmpeg and Tesseract on PATH (without Tesseract it cannot read name tags).
Z1 In 04_engine/meowzzz run the bootstrap (section 0 of the TXT). Expect `BOOTSTRAP OK: 29 files`. Then `python scripts/doctor.py` (it installs missing packages: list them to him first), `python scripts/doctor.py --strict`, `python tests/selftest.py` in the background (about 30 min on 2 cores). PASS = `SELFTEST PASS`.
Z2 You can see images, so use mode A: `python scripts/auto.py --watermark "meowzzz"`. It stops with exit code 3 up to three times (all footage, every shot, final video): open every sheet, write the json it asks for, run the same command again. Finished only at `AUTO DONE`.
    It needs AT LEAST 5 minutes of footage and 3 songs. Below that it stops: tell him which floor failed. Use --owner-accepts-below-floor only if he says yes to that.
Z3 Read out/DELIVERY.md and work/qa.json unchanged into your report (no video, no sheets). Compare by eye with his sample recordings. Listen: only the song.
Z4 Present: out/edit_1440.mp4, out/edit.mp4, out/UPLOAD.txt, out/DELIVERY.md. Copy to 05_videos/meowzzz.
Z5 Stop it half way and run the same command: it must resume.
Z6 Ask him which account Meowzzz posts to and when. Post nothing.

## X. SHARED, ON DEMAND (read only; write results to 07_reports)
X1 Daily stats report exactly as state/jobs/stats.md (Windsor or what you have).
X2 Morning check as state/jobs/compile.md: numbers, bet progress, feed gate, queue depth. No changes.
X3 Comments: list new ones and DRAFT replies. Send nothing.
X4 Weekly comparison as state/jobs/compare.md (once).
X5 Sleep the laptop or close the app in the middle of a render, then run the same command: finished frames must be skipped. Paste the log.
X6 Time budget: from your measurements, how long one full Short takes on this laptop, per channel.
