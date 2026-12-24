#!/usr/bin/env python3
"""Builds the complete Channel Kit out of the owner's public repo. Nothing by hand.
  python get_full_kit.py <empty folder> <UNSTABLE_SMP_EDIT_ENGINE_ALL_IN_ONE.txt>
Takes: branch mailbox (rules, tools, state, history) + branch channel-videos, folder export_v2 (Shorts engine, fox, dl, gen4, rerender)."""
import hashlib, pathlib, shutil, subprocess, sys
R = "https://github.com/pbisjoint/missed-call-text-back-ai"
if len(sys.argv) != 3: sys.exit(__doc__)
O, T = pathlib.Path(sys.argv[1]).resolve(), pathlib.Path(sys.argv[2]).resolve(); O.mkdir(parents=True, exist_ok=True); any(O.iterdir()) and sys.exit("the folder must be empty")
if not hashlib.sha256(T.read_bytes()).hexdigest().startswith("77a3f4a8"): sys.exit("this is not the E7 engine file")
g = lambda *a, c=None: subprocess.run(["git", *a], cwd=c, check=True)
g("clone", "-q", "--depth", "1", "-b", "mailbox", R, str(O / "repo"))
g("clone", "-q", "--depth", "1", "--filter=blob:none", "--no-checkout", "-b", "channel-videos", R, str(O / "cv")); g("sparse-checkout", "set", "export_v2", c=O / "cv"); g("checkout", "-q", c=O / "cv")
M, K = O / "repo/mailbox", O / "Channel Kit"; cp = lambda a, b: shutil.copytree(a, b, dirs_exist_ok=True)
cp(M / "kit", K); E = K / "3 Engines/Shorts engine/export_v2"; cp(O / "cv/export_v2", E); X = E / "shorts_export"
cp(M / "shorts/files/code/work/nye_vo", X / "examples/nye_vo"); shutil.copy2(M / "master/engine_fix/selftest.py", X / "tools/selftest.py")      # without the example voice the real render test is skipped
(K / "3 Engines/Meowzzz engine").mkdir(parents=True, exist_ok=True); shutil.copy2(T, K / "3 Engines/Meowzzz engine/UNSTABLE_SMP_EDIT_ENGINE_ALL_IN_ONE.txt")
cp(M / "loop/claude", K / "6 History/Grades"); cp(M / "loop/gpt", K / "6 History/ChatGPT reports"); cp(M / "guide", K / "6 History/Guides"); (K / "6 History/Shorts docs").mkdir(parents=True, exist_ok=True)
for f in (M / "shorts").glob("*.md"): shutil.copy2(f, K / "6 History/Shorts docs" / f.name)
need = ["fox_kit/gen4", "fox_kit/dl", "rerender/shoe", "shorts_export/setup.py", "shorts_export/examples/nye_vo"]; bad = [n for n in need if not (E / n).exists()]
if bad: sys.exit("missing: " + ", ".join(bad))
print("FULL KIT:", K, sum(1 for p in K.rglob("*") if p.is_file()), "files. Next: build_master.py --kit", f'"{K}"', "--repo", f'"{M}"')
