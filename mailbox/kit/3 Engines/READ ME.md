# Engines
Never work inside this folder. Copy or build into a new working folder, so this copy stays clean.

## New film maker: scene, face, light, sound, finish (use this for every new 3D Short)
Read `New film maker/READ ME.md`. Needs the bpy of the Shorts engine (its `venv`) and FFmpeg. Runs from any folder.

## Shorts engine (ShoeBilly objects and the Ashen fox)
Needs: Python 3.13 (exactly this one for the 3D part), FFmpeg 7 or newer, about 20 GB free, 8 GB memory. No graphics card needed.
1. `python "2 Tools/localize.py" "3 Engines/Shorts engine" "C:\ChannelWork\engine"` copies it and fixes every path. Always use a NEW empty folder. It also applies the four fixes found on 24 December 2026 (FFmpeg 7 loudness text, a stuck shot must stop the run, no fade at the end, caption timing).
2. In that folder: `cd shorts_export`, then `python setup.py` (10 to 20 minutes, needs internet once), then `python tools/doctor.py`.
   Known: setup says one example file is missing. That is normal. On Linux with Python 3.13 the voice list fails first and a second way is used. Also normal.
3. A ShoeBilly film: `python tools/cycle.py <name> gate | lines | voice | words | plan | stills | render | status | finish`, one after the other, with the settings from rule file 06.
4. A fox film: `fox_kit/README.md`. The scene file is chosen with FOX_SCRIPT.
5. The render can be stopped. The same command continues it.
Tested: full run of the soda can on Linux on 24 December 2026, all checks passed. Windows: NOT tested yet on his computer. First thing to test there: setup, doctor, one still.

## Meowzzz engine
One text file that unpacks itself. The first lines of the file say how. SHA-256 starts with 77a3f4a8, 4,919 lines. Its self-test passed on Linux on 24 December 2026 with test footage.
It needs his footage in `input/` (5 minutes or more) and 3 or more songs in `songs/`.

## Minecraft film rig
Not inside the small kit because of its size and because it contains his voice. Put `Mace_Rescue_ALL.zip` (292 MB, he has it) into this folder. Inside it: read `00_READ_FIRST.md`, then `MACE_DEEP_HANDOFF.md`.
The raw Myth footage is in three more zips that the chat "Minecraft mace video plan" sent him. Keep them next to it.
