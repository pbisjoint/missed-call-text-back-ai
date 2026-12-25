#!/usr/bin/env python3
"""build_cam_mod.py <minecraft folder of rig.py setup> [Cam.java folder]  - compiles the camera mod again after a change in rig/mod/src/film/*.java
needs a JDK 21 (javac, jar). Fetches the public mappings once. Result: rig/mod/film.jar and rig/game/mods/film.jar"""
import json, os, pathlib, shutil, subprocess, sys, urllib.request, zipfile
if len(sys.argv) < 2: sys.exit(__doc__)
T = pathlib.Path(sys.argv[1]).resolve(); R = T / "rig"; D = R / "dev"; D.mkdir(exist_ok=True); V = "1.21.11"; S = os.pathsep
JD = pathlib.Path(os.environ["JAVA_HOME"]) / "bin" if os.environ.get("JAVA_HOME") else None
def exe(n):
    p = shutil.which(n) or (str(JD / n) if JD else None)
    if not p: sys.exit(n + " is missing: install a JDK 21 (Eclipse Temurin), free")
    return p
env = {k: v for k, v in os.environ.items() if k not in ("JAVA_TOOL_OPTIONS", "_JAVA_OPTIONS")}
def run(*a, **k):
    r = subprocess.run([str(x) for x in a], capture_output=True, text=True, env=env, **k)
    if r.returncode: sys.exit("FAILED: " + " ".join(map(str, a))[:120] + "\n" + (r.stdout + r.stderr)[-3000:])
    return r.stdout + r.stderr
def get(u, p):
    p = pathlib.Path(p)
    if not p.is_file(): q = p.with_name(p.name + ".part"); q.write_bytes(urllib.request.urlopen(u, timeout=120).read()); q.replace(p)
    return p
cp = json.loads((T / "run.json").read_text(encoding="utf-8"))["cp"]; client = next(c for c in cp if c.replace("\\", "/").endswith("mc/client.jar"))
F = "https://maven.fabricmc.net/net/fabricmc/"; tr = get(F + "tiny-remapper/0.11.1/tiny-remapper-0.11.1-fat.jar", D / "tr.jar")
if not (D / "map.tiny").is_file():
    m = json.load(urllib.request.urlopen("https://piston-meta.mojang.com/mc/game/version_manifest_v2.json", timeout=60)); v = json.load(urllib.request.urlopen(next(x["url"] for x in m["versions"] if x["id"] == V), timeout=60))
    get(v["downloads"]["client_mappings"]["url"], D / "client.txt"); zipfile.ZipFile(get(F + f"intermediary/{V}/intermediary-{V}-v2.jar", D / "inter.jar")).extractall(D / "inter"); print(run(sys.executable, "mk.py", cwd=D).strip())
if not (D / "named.jar").is_file(): run(exe("java"), "-Xmx2500M", "-jar", tr, client, D / "named.jar", D / "map.tiny", "official", "named")
libs = [c for c in cp if c != client and "intermediary" not in os.path.basename(c)]; M = R / "mod"; O = M / "out"; shutil.rmtree(O, ignore_errors=True); O.mkdir()
if len(sys.argv) > 2:
    for f in pathlib.Path(sys.argv[2]).glob("*.java"): shutil.copy2(f, M / "src/film" / f.name)
af = D / "javac.args"; q = lambda s: '"' + str(s).replace("\\", "/") + '"'
af.write_text("\n".join(["-nowarn", "-proc:none", "-encoding", "UTF-8", "-d", q(O), "-cp", q(S.join([str(D / "named.jar")] + libs))] + [q(x) for x in (M / "src").rglob("*.java")]), encoding="utf-8")
run(exe("javac"), "@" + str(af))
if not (O / "film/Cam.class").is_file(): sys.exit("no Cam.class")
J, N = M / "named-mod.jar", M / "film_new.jar"
with zipfile.ZipFile(J, "w", zipfile.ZIP_DEFLATED) as z:
    for f in O.rglob("*.class"): z.write(f, f.relative_to(O).as_posix())
N.unlink(missing_ok=True); run(exe("java"), "-jar", tr, J, N, D / "map.tiny", "named", "intermediary", D / "named.jar", *libs)
with zipfile.ZipFile(N, "a") as z:
    for f in ("fabric.mod.json", "film.mixins.json"):
        if f not in z.namelist(): z.write(M / "res" / f, f)
print(len(zipfile.ZipFile(N).namelist()), "files in the mod"); shutil.copy2(N, M / "film.jar"); shutil.copy2(N, R / "game/mods/film.jar"); print("CAMERA MOD BUILT", M / "film.jar")
