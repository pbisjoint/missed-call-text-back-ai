#!/usr/bin/env python3
"""The owner's real Minecraft filming setup for WINDOWS and Linux, in one file. No bash, no compiler, no administrator rights.
  python rig.py setup  <folder "mailbox" of the repo>  <target folder, for example C:/ChannelOps/mc_rig>
  python rig.py start  <target folder> [width height]     starts the game and waits until it is inside his world
  python rig.py own    <target folder> <his Minecraft name>   for a start with his own licensed launcher instead of "start"
  python rig.py enter  <target folder>                    waits until the game (started by the launcher) is inside the world
  python rig.py fresh  <target folder>                    new copy of his world, before every new take of chapter 1
  python rig.py film   <target folder> ep1.py             films chapter 1 into rig/raw (any script of the rig works)
  python rig.py photo  <target folder> 01c 9 out.jpg      one picture out of a clip, at second 9
  python rig.py sounds <target folder> <folder with the unpacked "Port" zips>   puts every sound of the edit engine in place
  python rig.py soundfiles <target folder> [<folder>]     loads the sounds of the game that are missing. Without internet: <folder> = the "objects" folder of any Minecraft 1.21.11 (.minecraft/assets/objects), or loose files named <hash>.ogg
  python rig.py cut    <target folder> my_cut.py out.mp4  runs an edit script, adds the sound, loudness -14, one finished mp4
  python rig.py stop   <target folder>                    stops only the game that this file started
Needs: Python 3.10+ with numpy (for cut also: pillow opencv-python soundfile scipy), ffmpeg in the PATH, Java 21 (the one inside his Minecraft launcher is found by itself).
It uses its own game folder. His own Minecraft, worlds and settings are never touched. Linux: Xvfb is started. NO SCREEN AT ALL (cloud, no Xvfb, no X socket allowed): set RIG_NOSCREEN=1 before "start".
Then the game draws straight into memory, tested 24 Dec 2026. If no graphics driver is installed, one is fetched into the target folder."""
import concurrent.futures as cf, glob, hashlib, json, os, pathlib, platform, shutil, socket, subprocess, sys, time, urllib.request, zipfile
WIN = platform.system() == "Windows"; OS = "windows" if WIN else "linux"; VER = "1.21.11"; LOADER = "0.20.1"
MODS = {"vexbot": "3.3.55", "fabric-api": "0.141.7", "sodium": "0.8.15", "lithium": "0.21.4", "ferrite-core": "8.2.0"}
def G(u): return urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "pbis-rig/1.1"}), timeout=90).read()
def J(u): return json.loads(G(u))
def sha1(b): return hashlib.sha1(b).hexdigest()
def die(t): sys.exit("STOP: " + t)
def fetch(job):
    u, p, h = job; p = pathlib.Path(p)
    for a in range(4):
        try:
            if h is None: h = G(u + ".sha1").decode().split()[0]
            if p.is_file() and sha1(p.read_bytes()) == h: return None
            b = G(u)
            if sha1(b) != h: raise ValueError("wrong hash")
            p.parent.mkdir(parents=True, exist_ok=True); q = p.with_name(p.name + ".part"); q.write_bytes(b); q.replace(p); return None
        except Exception as e: err = e; time.sleep(1 + a)
    return f"{u}: {err}"
def java():
    L = [os.environ.get("RIG_JAVA", ""), shutil.which("java") or ""]
    if WIN:
        for base in (os.environ.get("LOCALAPPDATA", ""), os.environ.get("APPDATA", ""), os.environ.get("ProgramFiles", ""), os.environ.get("ProgramFiles(x86)", "")):
            if base: L += glob.glob(base + "/Packages/Microsoft.4297127D64EC6*/LocalCache/Local/runtime/java-runtime-delta/**/bin/java.exe", recursive=True) + glob.glob(base + "/.minecraft/runtime/java-runtime-delta/**/bin/java.exe", recursive=True) + glob.glob(base + "/Minecraft Launcher/runtime/java-runtime-delta/**/bin/java.exe", recursive=True) + glob.glob(base + "/Eclipse Adoptium/jdk-21*/bin/java.exe") + glob.glob(base + "/Java/jdk-21*/bin/java.exe")
    for j in L:
        if j and os.path.exists(j):
            r = subprocess.run([j, "-version"], capture_output=True, text=True, env=clean()); t = r.stderr + r.stdout
            if 'version "21' in t: return j
    die("no Java 21 found. Start Minecraft 1.21.11 once in his launcher, that installs it, or set RIG_JAVA to java.exe")
def clean(): return {k: v for k, v in os.environ.items() if k not in ("JAVA_TOOL_OPTIONS", "_JAVA_OPTIONS")}
NEW = "myth/14_newest_24_December"   # newest programs and armor of his Minecraft chat, put on top of the older rig and world
def newpack(T, w):
    """real visible armor, 20 HP for everybody, enemies in red-trim iron, name tags as the game shows them, one potion a slot"""
    z = T / "myth_datapack.zip"; d = w / "datapacks/myth"
    if z.is_file(): shutil.rmtree(d, ignore_errors=True); d.mkdir(parents=True); zipfile.ZipFile(z).extractall(d); print("    newest armor and story pack is in the world")
def world(src, w):
    """copies his map beside its place and puts it there in one move. A copy that breaks off never looks like a finished world"""
    q = w.with_name(w.name + ".part"); shutil.rmtree(q, ignore_errors=True); shutil.copytree(src, q); q.rename(w)
def whole(src, w): return all((w / "region" / f.name).is_file() and (w / "region" / f.name).stat().st_size >= f.stat().st_size for f in (src / "region").glob("*.mca"))
def setup(mail, target):
    M = pathlib.Path(mail).resolve(); T = pathlib.Path(target).resolve(); R, C, Y = T / "rig", T / "mc", T / "myth"
    if not (M / "myth/11_film_rig").is_dir(): die(f"{M} is not the folder 'mailbox' of the repo")
    if not shutil.which("ffmpeg"): die("ffmpeg is not in the PATH")
    print("java:", java())
    import importlib.util as iu
    need = [p for m, p in (("numpy", "numpy"), ("cv2", "opencv-python-headless"), ("PIL", "pillow"), ("scipy", "scipy"), ("soundfile", "soundfile")) if not iu.find_spec(m)]      # film and cut need them
    if need and subprocess.run([sys.executable, "-m", "pip", "install", "-q", *need]).returncode and subprocess.run([sys.executable, "-m", "pip", "install", "-q", "--break-system-packages", *need]).returncode: print("    NOT INSTALLED:", *need, " Without them no film. No pip here? Make an own Python with it: uv venv --seed, or python -m venv")
    print("1/4 copy")
    cp = lambda a, b: shutil.copytree(a, b, dirs_exist_ok=True)
    cp(M / "myth/11_film_rig", R); cp(M / "myth/02_myth_voices/ogg", Y / "vo/ogg"); cp(M / "myth/01_myth_source/vo", Y / "vo"); shutil.copy2(M / "myth/02_myth_voices/lines.json", Y / "vo/lines.json")
    if (M / NEW).is_dir(): cp(M / NEW / "film_rig", R); shutil.copy2(M / NEW / "myth_datapack.zip", T / "myth_datapack.zip")
    for f in (M / "myth/01_myth_source/src").glob("*.py"): (Y / "src").mkdir(parents=True, exist_ok=True); shutil.copy2(f, Y / "src" / f.name)
    for f in R.rglob("*.py"):
        s = f.read_text(encoding="utf-8"); n = s.replace("/home/claude/film", R.as_posix()).replace("/home/claude/mc", C.as_posix()).replace("/home/claude/myth", Y.as_posix())
        if n != s: f.write_text(n, encoding="utf-8")
    print("2/4 game files"); v = J(next(x["url"] for x in J("https://piston-meta.mojang.com/mc/game/version_manifest_v2.json")["versions"] if x["id"] == VER)); jobs = []; cps = []
    def allowed(l):
        ok = not l.get("rules")
        for r in l.get("rules", []):
            o = r.get("os", {})
            if o.get("name") in (None, OS): ok = r["action"] == "allow"
        return ok
    for l in v["libraries"]:
        a = l.get("downloads", {}).get("artifact")
        if not a or not allowed(l) or ("natives" in a["path"] and any(q in a["path"] for q in ("arm64", "aarch", "-x86.jar"))) or os.path.basename(a["path"]).startswith("asm-"): continue
        jobs.append((a["url"], C / "lib" / a["path"], a["sha1"])); cps.append(str(C / "lib" / a["path"]))
    f = J(f"https://meta.fabricmc.net/v2/versions/loader/{VER}/{LOADER}/profile/json"); fc = []
    for l in f["libraries"]:
        g, a, w = l["name"].split(":")[:3]; p = f"{g.replace('.', '/')}/{a}/{w}/{a}-{w}.jar"; jobs.append((l["url"] + p, C / "lib" / p, None)); fc.append(str(C / "lib" / p))
    jobs.append((v["downloads"]["client"]["url"], C / "client.jar", v["downloads"]["client"]["sha1"]))
    ai = G(v["assetIndex"]["url"]); (C / "assets/indexes").mkdir(parents=True, exist_ok=True); (C / "assets/indexes" / (v["assetIndex"]["id"] + ".json")).write_bytes(ai)
    for k, o in json.loads(ai)["objects"].items():
        if any(q in k for q in ("/music/", "/records/")): continue
        jobs.append((f"https://resources.download.minecraft.net/{o['hash'][:2]}/{o['hash']}", C / "assets/objects" / o["hash"][:2] / o["hash"], o["hash"]))
    with cf.ThreadPoolExecutor(16) as ex: bad = [x for x in ex.map(fetch, jobs) if x]
    if bad: [print("  ", x) for x in bad[:10]]; die(f"{len(bad)} files failed, run setup again, finished ones are kept")
    print("   ", len(jobs), "files, every hash right")
    print("3/4 mods"); D = R / "game/mods"; D.mkdir(parents=True, exist_ok=True)
    for p, w in MODS.items():
        x = next((x for x in J(f"https://api.modrinth.com/v2/project/{p}/version?game_versions=%5B%22{VER}%22%5D&loaders=%5B%22fabric%22%5D") if w in x["version_number"]), None) or die(f"{p} {w} is gone")
        k = next((k for k in x["files"] if k["primary"]), x["files"][0]); e = fetch((k["url"], D / k["filename"], k["hashes"]["sha1"])); print("   ", p, x["version_number"], e or "ok")
        if e: die("mod failed")
    q = M / NEW / "film_rig/mod/film.jar"; shutil.copy2(q if q.is_file() else M / "myth/11_film_rig/mod/film.jar", D / "film.jar")      # the newer camera has the human hand
    print("4/4 his map, skins, options"); z = T / "unpack"; zipfile.ZipFile(M / "myth/03_map_pack/MYTH Map Pack v3.zip").extractall(z)
    w = R / "game/saves/Kingsfall SMP"
    o = next(q for q in z.rglob("Kingsfall SMP") if q.is_dir())
    if w.exists() and not whole(o, w): w.rename(T / f"broken world {int(time.time())}"); print("    THE WORLD WAS NOT COMPLETE (a setup or a copy that broke off). Put aside, a new one is made")
    if w.exists(): print("    world is there already, kept")
    else: world(o, w)
    newpack(T, w)
    for d in ("vexbot_skins", "vexbot_teamskins"):
        for q in z.rglob(d):
            if q.is_dir(): cp(q, R / "game" / d); break
    (R / "game/resourcepacks").mkdir(exist_ok=True); shutil.copy2(R / "ashen_skin_pack.zip", R / "game/resourcepacks/ashen.zip")      # options.txt asks for this name, otherwise he has no fox skin
    shutil.copy2(R / "keep/options.txt", R / "game/options.txt")
    for d in ("raw", "snap"): (R / d).mkdir(exist_ok=True)
    (T / "run.json").write_text(json.dumps(dict(cp=fc + cps + [str(C / "client.jar")], main=f["mainClass"], ai=v["assetIndex"]["id"])), encoding="utf-8")
    print("SETUP DONE:", T)
def missing_sounds(T):
    """the game says NOTHING when its sound files are not there: every recording is then silent (-96 dB). So this counts them. Returns what is missing, and how many of those a fight needs.
    A HALF set is a trap: every sound without its file keeps one of 248 channels for ever. After a minute all are taken and the whole game is mute, the sounds that are there too. So soundfiles() puts a silent file in each empty place"""
    d = json.loads((T / "run.json").read_text(encoding="utf-8")); ob = json.loads((T / "mc/assets/indexes" / (d["ai"] + ".json")).read_text(encoding="utf-8"))["objects"]; S = "minecraft/sounds/"
    L = [(k, o["hash"], o["size"], T / "mc/assets/objects" / o["hash"][:2] / o["hash"]) for k, o in ob.items() if k == "minecraft/sounds.json" or k.startswith(S) and "/music/" not in k and "/records/" not in k]
    L = [x for x in L if not (x[3].is_file() and x[3].stat().st_size == x[2] and sha1(x[3].read_bytes()) == x[1])]; q = [S + a for a in ("step/", "random/", "damage/", "entity/player/", "entity/wind_charge/", "entity/ender_pearl", "item/mace/", "item/totem/", "item/armor/", "item/shield/")]
    return L, [x for x in L if x[0] == "minecraft/sounds.json" or any(x[0].startswith(a) for a in q) or "/step" in x[0]]
def soundfiles(target, src=None):
    T = pathlib.Path(target).resolve(); L, _ = missing_sounds(T); print(len(L), "sound files missing"); have = {}
    if src:
        if not pathlib.Path(src).is_dir(): die(f"{src} is not a folder")
        for f in pathlib.Path(src).rglob("*"):
            if f.is_file() and len(f.stem) == 40: have[f.stem] = f
        for k, h, n, p in L:
            if h in have:
                b = have[h].read_bytes()
                if sha1(b) == h: p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(b)
                else: print("  wrong content, left out:", have[h].name)
    elif L:
        J = [(f"https://resources.download.minecraft.net/{h[:2]}/{h}", p, h) for k, h, n, p in L]; e = fetch(J[0])      # one alone first: without internet all of them would take an hour
        with cf.ThreadPoolExecutor(16) as ex: bad = [e] if e else [x for x in ex.map(fetch, J[1:]) if x]
        if bad: print("  not loaded:", len(bad), bad[0])
    L, F = missing_sounds(T); d = json.loads((T / "run.json").read_text(encoding="utf-8")); ob = json.loads((T / "mc/assets/indexes" / (d["ai"] + ".json")).read_text(encoding="utf-8"))["objects"]
    E = [q for k, o in ob.items() if k.startswith("minecraft/sounds/") for q in [T / "mc/assets/objects" / o["hash"][:2] / o["hash"]] if not q.is_file()]      # music too
    E += [x[3] for x in L if x[3].is_file() and x[0].endswith(".ogg") and not ((T / "silent.ogg").is_file() and x[3].read_bytes() == (T / "silent.ogg").read_bytes())]      # a broken file blocks its channel just like a missing one
    if E:
        q = T / "silent.ogg"
        for c in (["libvorbis"], ["vorbis", "-strict", "-2"]):
            if subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-t", "0.1", "-c:a", *c, str(q)], capture_output=True).returncode == 0: break
        else: die("ffmpeg cannot write ogg")
        b = q.read_bytes()
        for p in E: p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(b)
        print("silent files put in", len(E), "empty places, so that they do not block the others. They still count as missing")
    (T / "missing_sounds.txt").write_text("\n".join(f"{h[:2]}/{h} {n} {k}" for k, h, n, p in sorted(F) + sorted(x for x in L if x not in F)), encoding="utf-8")
    print("sound files still missing:", len(L), " of these a fight needs:", len(F), f"({sum(x[2] for x in F) / 1e6:.1f} MB)  list: {T / 'missing_sounds.txt'}" if L else ""); return F
def loud(T, since):
    """says how loud every new recording is. A silent one is an error, not a detail"""
    import numpy as np; bad = 0
    for v in sorted((T / "rig/raw").glob("*.mkv")):
        f = v.with_suffix(".s16")
        if v.stat().st_mtime < since: continue
        z = f.stat().st_size if f.is_file() else 0; fps, sec = 30, None
        try:
            q = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate:format=duration", "-of", "json", str(v)], capture_output=True, text=True).stdout); x, y = q["streams"][0]["r_frame_rate"].split("/"); fps = int(x) / int(y); sec = float(q["format"]["duration"])      # slow motion is filmed with 120
        except (KeyError, IndexError, ValueError, ZeroDivisionError, OSError): pass
        e = "NO SOUND FILE AT ALL" if not z else "BROKEN SOUND FILE" if z % 4 else "THE SOUND FILE IS OLD" if f.stat().st_mtime < since else f"PICTURE {sec:.1f} s, SOUND {z / 176400:.1f} s" if sec and abs(sec - z / 176400) > max(.1, 3 / fps) else ""
        if e: bad += 1; print(f"sound of {f.stem}: {e}. Film again"); continue
        a = np.fromfile(f, "<i2").astype(np.float32); d = 20 * np.log10(max(float(np.sqrt((a * a).mean())), 1e-3) / 32768); q = np.abs(a).reshape(-1, 2).max(1) > 2; near = []; g = f.with_suffix(".jsonl")
        for l in (open(g, encoding="utf-8") if g.is_file() else ()):                                  # the game's own list of sounds: which were near enough to be heard, and were they?
            r = json.loads(l)
            for e in (r.get("snd") or []) if r.get("p") else ():
                t = e.split()
                if len(t) > 4 and ".ambient" not in t[1] and sum((float(t[2 + i]) - r["p"][i]) ** 2 for i in range(3)) < 64: near.append(int(t[0]) / fps)
        lost = [x for x in near if x + .3 < len(q) / 44100 and not q[int(x * 44100):int((x + .25) * 44100)].any()]
        s = len(lost) >= 3 or d < -80 and (len(lost) > 0 or not g.is_file()); bad += s
        print(f"sound of {f.stem}: {d:.0f} dB,", f"{len(lost)} OF {len(near)} NEAR SOUNDS ARE MISSING, from second {min(lost, default=0):.1f} on. rig.py soundfiles, then stop, start and film again" if s else f"{len(near)} near sounds, all there" if near and not lost else "nothing near makes a noise" if not near else f"{len(lost)} of {len(near)} near sounds not heard, listen to it")
    return bad
def fresh(target):
    """the story starts from zero: a new copy of his world. Do this before every new take of chapter 1"""
    T = pathlib.Path(target).resolve(); stop(T); w = T / "rig/game/saves/Kingsfall SMP"
    for i in range(30):                                                        # until 25 December: a game that was still saving wrote into the folder while it was deleted, half a world was left and the copy broke off
        shutil.rmtree(w, ignore_errors=True)
        if not w.exists(): break
        time.sleep(1)
    else: die(f"{w} cannot be deleted, some program still uses it. Close the game, then again")
    world(next(q for q in (T / "unpack").rglob("Kingsfall SMP") if q.is_dir()), w); newpack(T, w); n = T / "player.txt"
    print("world is new.", "Say your player name again: rig.py own" if n.is_file() else "")
def stop(T):
    p = pathlib.Path(T) / "game.pid"
    if not p.is_file(): return
    n = p.read_text().strip(); subprocess.run(["taskkill", "/PID", n, "/T", "/F"] if WIN else ["kill", n], capture_output=True); t = time.time()
    while not WIN and running(n) and time.time() - t < 90: time.sleep(.5)      # the game saves the world first, that takes 5 to 60 s
    if not WIN and running(n): subprocess.run(["kill", "-9", n], capture_output=True)
    p.unlink(); time.sleep(3); print("stopped", n, f"after {time.time() - t:.0f} s")
def running(n):
    """is this process still there (one that only waits to be cleared away counts as gone)"""
    try: return pathlib.Path(f"/proc/{n}/stat").read_text().rsplit(")", 1)[1].split()[0] != "Z"
    except OSError: return not pathlib.Path("/proc").is_dir() and subprocess.run(["kill", "-0", n], capture_output=True).returncode == 0
def start(target, w=1920, h=1080):
    T = pathlib.Path(target).resolve(); R = T / "rig"; d = json.loads((T / "run.json").read_text(encoding="utf-8")); stop(T); env = clean()
    ns = pathlib.Path(__file__).resolve().parent / "noscreen/libglfw_noscreen.so"; noscreen = not WIN and os.environ.get("RIG_NOSCREEN") == "1"
    if noscreen: env.pop("DISPLAY", None); env.pop("WAYLAND_DISPLAY", None); env.update(LIBGL_ALWAYS_SOFTWARE="1", GALLIUM_DRIVER="llvmpipe", MESA_GL_VERSION_OVERRIDE="4.5")
    if noscreen:                                                                                       # own Mesa folder, for computers where no driver is installed
        m = T / "mesa"
        if not (m / "50_mesa.json").is_file() and (os.environ.get("RIG_MESA") == "1" or "libEGL_mesa" not in subprocess.run("ldconfig -p || /sbin/ldconfig -p", shell=True, capture_output=True, text=True).stdout): subprocess.run([sys.executable, str(ns.parent / "make_mesa.py"), str(m)], check=True)
        if (m / "50_mesa.json").is_file(): env.update(LD_LIBRARY_PATH=str(m / "lib"), LIBGL_DRIVERS_PATH=str(m / "dri"), __EGL_VENDOR_LIBRARY_FILENAMES=str(m / "50_mesa.json")); print("using own Mesa folder")
    elif not WIN and not os.environ.get("REAL_SCREEN"):
        try: os.makedirs("/tmp/.X11-unix", mode=0o1777, exist_ok=True)
        except OSError: pass
        env.update(DISPLAY=":8", LIBGL_ALWAYS_SOFTWARE="1", GALLIUM_DRIVER="llvmpipe", MESA_GL_VERSION_OVERRIDE="4.5")
        if subprocess.run(["pgrep", "-f", "Xvfb :8"], capture_output=True).returncode: subprocess.Popen(["Xvfb", ":8", "-screen", "0", "1920x1080x24", "+extension", "GLX"], stdout=-3, stderr=-3, start_new_session=True); time.sleep(2)
    elif not WIN: env["DISPLAY"] = os.environ["REAL_SCREEN"]
    if os.environ.get("RIG_SILENT") != "1" and missing_sounds(T)[0] and soundfiles(T): die("the game has no sound files, every recording would be silent. Without internet copy them from a Minecraft 1.21.11: rig.py soundfiles <target> <.minecraft/assets/objects>. Really without sound: RIG_SILENT=1")
    for i in range(60):                                                        # an old game needs up to a minute to save and close
        q = socket.socket()                                                    # only try to take the port. Connecting to it would throw a running film out
        if not WIN: q.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try: q.bind(("127.0.0.1", 7777)); break
        except OSError:
            if i == 59: die("port 7777 is in use, another filming game is still running")
            time.sleep(1)
        finally: q.close()
    a = [java(), "-Xmx3500M", "-XX:+UseG1GC", "-cp", os.pathsep.join(d["cp"]), d["main"], "--username", os.environ.get("RIG_NAME", "AshenTheFox"), "--version", VER, "--gameDir", str(R / "game"), "--assetsDir", str(T / "mc/assets"), "--assetIndex", d["ai"], "--width", str(w), "--height", str(h), "--quickPlaySingleplayer", "Kingsfall SMP"]
    if noscreen: a[1:1] = ["-Dorg.lwjgl.glfw.libname=" + str(ns)]
    if WIN: q = T / "java.args"; q.write_text("\n".join('"' + x.replace("\\", "/") + '"' for x in a[1:]), encoding="utf-8"); a = [a[0], "@" + str(q)]      # Windows cuts very long command lines
    p = subprocess.Popen(a, cwd=R / "game", env=env, stdout=open(R / "client.log", "w"), stderr=subprocess.STDOUT, **({"creationflags": 0x200} if WIN else {"start_new_session": True})); (T / "game.pid").write_text(str(p.pid)); print("game started, pid", p.pid)
    r = subprocess.run([sys.executable, "enter.py"], cwd=R, timeout=1800).returncode
    if r or p.poll() is not None: print("\n".join((R / "client.log").read_text(errors="replace").splitlines()[-15:])); die("the game did not get into the world, see rig/client.log")
    print("IN THE WORLD")
def own(target, name):
    """the film scripts call the player AshenTheFox. With his own account the player has his real name"""
    T = pathlib.Path(target).resolve(); R = T / "rig"; o = (T / "player.txt").read_text().strip() if (T / "player.txt").is_file() else "AshenTheFox"; n = 0
    if not name.replace("_", "").isalnum() or len(name) > 16: die("that is no Minecraft name")
    for f in [*R.glob("*.py"), *(R / "game/saves/Kingsfall SMP/datapacks").rglob("*.*")]:
        if f.is_file() and f.suffix in (".py", ".mcfunction", ".json"):
            s = f.read_text(encoding="utf-8")
            if o in s: f.write_text(s.replace(o, name), encoding="utf-8"); n += 1
    (T / "player.txt").write_text(name); print(n, "files now say", name)
    print("Launcher: Installations, New, version fabric-loader-0.20.1-1.21.11, game directory", R / "game", ", resolution 1920x1080, JVM -Xmx3500M. Play, Singleplayer, Kingsfall SMP. Then: rig.py enter")
def enter(target): sys.exit(subprocess.run([sys.executable, "enter.py"], cwd=pathlib.Path(target).resolve() / "rig", timeout=1800).returncode)
def sounds(target, port):
    """meme sounds and effects come from his private Port zips, Minecraft sounds straight out of the game files"""
    import re
    T = pathlib.Path(target).resolve(); R = T / "rig"; m = R / "cut/mix.py"; s = m.read_text(encoding="utf-8")
    s = re.sub(r"A='[^']*'; X='[^']*'; K='[^']*'", "A='../sfx/'; X='../sfx/'; K='../sfx/'", s); m.write_text(s, encoding="utf-8")
    (R / "sfx").mkdir(exist_ok=True); (R / "music").mkdir(exist_ok=True); have = {}
    for f in pathlib.Path(port).rglob("*"):
        if f.is_file(): have.setdefault(f.name, f)
    d = json.loads((T / "run.json").read_text(encoding="utf-8")); ob = json.loads((T / "mc/assets/indexes" / (d["ai"] + ".json")).read_text())["objects"]
    game = {"item_mace_smash_ground_heavy.ogg": "item/mace/smash_ground_heavy", "entity_wind_charge_wind_burst1.ogg": "entity/wind_charge/wind_burst1", "block_bell_bell_use01.ogg": "block/bell/bell_use01", "item_totem_use_totem.ogg": "item/totem/use_totem"}
    miss = []
    for n in re.findall(r"=[AXK]\+'([^']+)'", s):
        o = ob.get("minecraft/sounds/" + game.get(n, "-") + ".ogg"); q = have.get(n) or (T / "mc/assets/objects" / o["hash"][:2] / o["hash"] if o else None)
        if q and q.is_file(): shutil.copy2(q, R / "sfx" / n)
        else: miss.append(n)
    print("sounds in place:", len(list((R / "sfx").iterdir())), " missing:", miss or "none")
    if miss: die("unpack the Port zips that hold these, MANIFEST_ALL.csv names the zip")
CUT = """import sys,os,subprocess; os.chdir(sys.argv[1]); sys.path.insert(0,sys.argv[1])
import eng; ns={'__name__':'cut'}; exec(compile(open(sys.argv[2],encoding='utf-8').read(),sys.argv[2],'exec'),ns)
eng.render('_v.mp4'); import mix; mix.mix('_m.wav')
f=lambda a: subprocess.run(['ffmpeg','-hide_banner','-y',*a],capture_output=True,text=True)
import json; j=f(['-i','_m.wav','-af','loudnorm=I=-14:TP=-1.2:LRA=14:print_format=json','-f','null','-']).stderr; j=json.loads(j[j.rindex('{'):])
r=f(['-i','_v.mp4','-i','_m.wav','-af','volume=%sdB,alimiter=limit=0.86:attack=4:release=80:level=false'%(-14-float(j['input_i'])),'-c:v','copy','-c:a','aac','-b:a','256k','-ar','48000','-shortest','-movflags','+faststart',sys.argv[3]])
sys.exit(r.stderr[-800:] if r.returncode else 0)"""
def cut(target, script, out):
    c = pathlib.Path(target).resolve() / "rig/cut"; q = c / "_run.py"; q.write_text(CUT, encoding="utf-8"); out = str(pathlib.Path(out).resolve())
    sys.exit(subprocess.run([sys.executable, "-u", str(q), str(c), str(pathlib.Path(script).resolve()), out]).returncode or print("FINISHED", out))
def photo(target, clip, sec, out): subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(sec), "-i", str(pathlib.Path(target) / "rig/raw" / (clip + ".mkv")), "-frames:v", "1", "-q:v", "2", out], check=True); print("wrote", out)
if __name__ == "__main__":
    a = sys.argv[1:]
    if len(a) == 3 and a[0] == "setup": setup(a[1], a[2])
    elif len(a) >= 2 and a[0] == "start": start(a[1], *a[2:4])
    elif len(a) >= 3 and a[0] == "film":
        q = socket.socket()                                                    # without a game the script would wait 25 minutes and say nothing
        if not WIN: q.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
        try: q.bind(("127.0.0.1", 7777)); q.close(); die("no game is running. First: rig.py start")
        except OSError: q.close()
        t = time.time() - 1; r = subprocess.run([sys.executable, "-u", *a[2:]], cwd=pathlib.Path(a[1]) / "rig").returncode; b = loud(pathlib.Path(a[1]).resolve(), t); sys.exit(r or (3 if b and os.environ.get("RIG_SILENT") != "1" else 0))
    elif len(a) in (2, 3) and a[0] == "soundfiles": sys.exit(1 if soundfiles(*a[1:]) else 0)
    elif len(a) == 3 and a[0] == "own": own(a[1], a[2])
    elif len(a) == 2 and a[0] == "fresh": fresh(a[1])
    elif len(a) == 2 and a[0] == "enter": enter(a[1])
    elif len(a) == 3 and a[0] == "sounds": sounds(a[1], a[2])
    elif len(a) == 4 and a[0] == "cut": cut(a[1], a[2], a[3])
    elif len(a) == 5 and a[0] == "photo": photo(*a[1:])
    elif len(a) == 2 and a[0] == "stop": stop(a[1])
    else: print(__doc__)
