# Controller V8 (26 Dec). Use JUNO_V8.py. Older versions are history. Not yet run on Windows.
JUNO_V8.py SHA256 3fa55fe223d339a0d91193cb31a904019c0615999d3b712e22c61ed361939c1a
START_JUNO.cmd SHA256 5122313e9d461ea13b6e28306be4fe8d64adf7ae039e6ab4fe9f49b00e2232e8 (double-click start, no admin; keep CRLF line ends)
Keep the old controller. Put both new files next to it in 00_START_HERE.

Tested on Linux with simulated Windows parts:
- random process kills on fixed versions, about 1,900 during rendering and 1,400 during first-time setup: none left stuck; V5 got stuck in 17/600 and 21/200
- 3,000 damaged record files, 200,000 junk commands: no crash, nothing outside the allowed list accepted
- 3,000 dashboard requests from 20 threads
- full 24 s video through the real finisher, killed mid-encode: resumed in 78 s without redrawing; quality gate still blocks a failing file
- all Windows package sets resolve (uv dry run)

Not tested: Windows itself, START_JUNO.cmd, real Blender renders, voice, Minecraft, the edit engine in MASTER.

## Acceptance on the PC (report each with the log)
1. Do not run as administrator. START_JUNO.cmd --doctor
2. START_JUNO.cmd (setup must finish; close and start again: it must say the proofs are skipped)
3. One real job per lane: ashen, shoebilly, edit, minecraft. No upload.
4. Close the window mid-render, start again, same command: it must resume.
Any failure: fix in a new version with a test, then repeat from step 1.
