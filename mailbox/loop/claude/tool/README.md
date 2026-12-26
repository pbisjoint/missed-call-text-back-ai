# Controller V5 (26 Dec). Use JUNO_V5.py, not V2, V3 or V4. Not yet run on Windows.
SHA256 c1046f9f7a712ecf57f739288e8f12ef043a6662abf9e9fe394d0eae655d12fd
Keep the old controller. Put V5 next to it in 00_START_HERE.

Fixes over the original: see changes_v2.py and changes_v3.py. V3 also fixes: --doctor crashed on a new folder; binding crashed if voice failed; a late crash redrew every frame (finishing turns PNG into JPG); doctor added to the dashboard box.

Tested on Linux:
- all four Windows package sets resolve for Windows x64 (uv dry run)
- whole setup simulated twice, plus voice, selftest, binding and package failures
- dashboard over real HTTP, including refusals
- real engine install (496 files), then crash and resume through the real finisher and quality gate; a failed gate blocks and is not marked done

V4 also: a second launch is refused, odd characters cannot crash the console, installed PCs no longer need 10 GiB free to start, a scene-only edit keeps the voice.

V5 also: frames from an older engine are set aside and redrawn; a second edit setup needs no copy space; a half-copied setup is set aside.

Not tested: Windows itself, real renders, voice, Minecraft, your MASTER's edit engine and its --song/--chorus options.

## Acceptance on the PC (report each with the log)
1. python JUNO_V5.py --doctor
2. python JUNO_V5.py  (setup must finish)
3. One real job per lane: ashen, shoebilly, edit, minecraft. No upload.
4. Stop one Short mid-render, start again, same command: it must resume.
Any failure: fix in a new file with a test for it, then repeat from step 1.
