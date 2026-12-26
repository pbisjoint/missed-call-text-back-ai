# Upgrade guide for the builder chat (written 27 Dec 2026, Vietnam time)

## Mission
Turn JUNO_V8.py into one Windows tool that takes each of the four operations from owner's request to a checked, finished file on the first run: ShoeBilly Shorts, Ashen Shorts, Ashen long Minecraft videos, Meowzzz SMP edits. You do the heavy building and testing.

## Read all of this before writing code (branch `mailbox`)
0. mailbox/loop/claude/tool/VIDEO_GUIDE.md (how a finished video is made; its section 9 is part of your targets, before speed work)
1. mailbox/loop/claude/tool/ (all files; README.md first)
2. From the fork ashenthefox/missed-call-text-back-ai: mailbox/loop/gpt/ACCEPT.md and mailbox/loop/gpt/26DEC_WINDOWS_TOOL_HANDOFF/
3. mailbox/kit/, mailbox/master/RUN.py, mailbox/loop/claude/ (MEOWZZZ_ONE_SHOT.md, speed/)
4. Render engine: branch channel-videos, export_v2/shorts_export. Treat it as a reference; the owner's master on the PC may differ, so compare hashes there.
Keep a list of what you read and what you could not.

## Fixed facts
- PC: Acer Aspire 5, Windows x64, 8 logical cores, 7.9 GB RAM (about 2 GB free), Intel UHD 620, about 19.6 GB free disk (measure again).
- No administrator rights, no registry or security changes, no system installs. CMD, not PowerShell.
- Owner's workspace: %USERPROFILE%\Downloads\Juno. Never delete or overwrite his files; set aside and rename.
- The owner asked for all CPU cores. This replaces the older half-CPU note. Keep the PC usable and watch RAM and heat.
- Nothing is uploaded, scheduled, published or deleted without his explicit yes. No schedule changes.
- GitHub is public: no keys, personal details, health, private links, songs, footage or voice.
- Not tested on Windows: everything in V8 that touches Windows.

## Targets, in order. Finish one, prove it, then the next.
P0 Real Windows run
 - START_JUNO.cmd and setup from a clean folder and from the existing install, twice.
 - Both Shorts readiness checks currently fail; MASTER_LIST.csv is missing from the runnable copy. Find why and fix.
 - RUN.py wants 20 GB free; the PC has less. Measure real space per job, then propose the change to the owner. Do not edit his master silently.
 - Pass: all four lanes report ready, with logs.
P1 One real job per lane, end to end
 - Shorts: real voice, real Blender render, finish, gate. Kill mid-render and resume.
 - Meowzzz: song/chorus selection checked against auto.py, footage per job without copying everything, red MEOWZZZ letters on the last cut, no repeated or static shot, last 60 frames checked, visual review and correction loop kept.
 - Minecraft: real recorded gameplay, live sound, dropped items visible, 1280x720 capture, no staged results presented as real.
 - Pass: a finished file per lane, its gate report, and frames you looked at.
P2 One front door
 - One command or button per operation: preflight, plan, make, check, report. Everything that can fail is checked before long work starts (disk, RAM, files, voice, fonts, scripts).
 - Plain-language errors with the one next action. Progress and time left from measured rates.
 - A content check before rendering: script rules, facts, duplicate topic against what is already public or scheduled.
P3 Speed, only with proof
 - Profile a real job first; fix the biggest cost.
 - Candidates: cached static layers, one draft pass before the full render, Intel Quick Sync encoding, parallel work that fits in RAM.
 - Accept only after a frame-by-frame comparison with the current output. ACCEPT.md lists what was rejected. Painted shading stays off.
P4 Daily Shorts producer
 - ChatGPT has none; old Claude jobs still make the Shorts. Build and dry-run it with duplicate protection. Do not switch it on without the owner's yes.

## How to prove things
- Reproduce a fault before fixing it; add a test that fails on the old version and passes on the new one.
- Run the existing tests in tool/ after every version. Add: paths with spaces and non-English letters, long paths, sleep/wake, window closed mid-job, full disk, low RAM, no internet, antivirus holding a file, two launches.
- A passing technical gate is not a finished video. Watch or inspect the output against the channel's best video.
- Say "running" only when something runs. Say "done" only with a file, a hash and what you checked. Label simulated tests as simulated.
- After two failed attempts at the same fault, change the method and write down why.

## Working rules
- You own the tool files; one chat edits them at a time. New version = new file, with a changelog.
- If you cannot reach the PC or push to GitHub, say so at once and hand back complete files plus one CMD line for the owner or the PC chat.
- Do not ask the owner routine questions. Collect real decisions and ask them once.
- Final report: one line per target, PASS with evidence or BLOCKED with the exact reason.
