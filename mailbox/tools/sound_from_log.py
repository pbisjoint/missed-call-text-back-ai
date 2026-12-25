#!/usr/bin/env python3
"""Gives a take that was filmed without sound its sound back, out of the log the game wrote itself (raw/<clip>.jsonl: which sound, at which picture, where it was, where he stood and looked).
  python sound_from_log.py <minecraft folder> <clip> [<out.s16>]      default: <clip>.rebuilt.s16 beside the clip. A real .s16 is never overwritten
Then: ffmpeg -f s16le -ar 44100 -ac 2 -i <clip>.rebuilt.s16 -i <clip>.mkv -map 1:v -map 0:a -c:v copy -c:a aac out.mp4
It plays what the GAME would have played: distance counts. The log also holds sounds from 100 to 300 blocks away (nearly all "trial_spawner.ambient"). Nobody hears those, they must stay out.
Needs the sound files (rig.py soundfiles), numpy, ffmpeg. A real recording is still better: film again when you film again anyway."""
import json, math, pathlib, random, re, subprocess, sys, zlib
import numpy as np
SR = 44100; LEVEL = .78      # measured: with 1.0 the result was 2.2 dB louder than two real recordings
if len(sys.argv) not in (3, 4): sys.exit(__doc__)
T, clip = pathlib.Path(sys.argv[1]).resolve(), sys.argv[2]; R = T / "rig/raw"; A = T / "mc/assets"
out = pathlib.Path(sys.argv[3]) if len(sys.argv) == 4 else R / (clip + ".rebuilt.s16")
if out.resolve() == (R / (clip + ".s16")).resolve(): sys.exit("STOP: that is the real recording, take another name")
ai = json.loads((T / "run.json").read_text(encoding="utf-8"))["ai"]; ob = json.loads((A / f"indexes/{ai}.json").read_text(encoding="utf-8"))["objects"]
obj = lambda k: A / "objects" / ob[k]["hash"][:2] / ob[k]["hash"]
SJ = json.loads(obj("minecraft/sounds.json").read_text(encoding="utf-8"))
# volume, lowest and highest pitch as the game code plays them. Everything else: 1, 1, 1
KNOWN = [(r"\.step$", .15, 1, 1), (r"\.(small_fall|big_fall)$", 1, 1, 1), (r"^block\..*\.fall$", .5, .75, .75), (r"^block\..*\.place$", 1, .8, .8), (r"^block\..*\.break$", 1, .8, .8), (r"^block\..*\.hit$", .25, .5, .5),
         (r"generic\.eat$", .75, .8, 1.2), (r"player\.burp$", .5, .9, 1), (r"player\.hurt", 1, .8, 1.2), (r"player\.death$", 1, .8, 1.2), (r"(wind_charge|ender_pearl|splash_potion)\.throw$", .5, .33, .5), (r"splash_potion\.break$", 1, .9, 1), (r"(wind_burst|generic\.explode)$", 4, .56, .84)]
def pick(ev, rnd, vol=1., pit=1., deep=0):
    """one file out of sounds.json, by weight, like the game does it"""
    L = [x if isinstance(x, dict) else {"name": x} for x in SJ.get(ev, {}).get("sounds", [])]
    if not L or deep > 4: return None
    x = rnd.choices(L, [q.get("weight", 1) for q in L])[0]; vol *= x.get("volume", 1); pit *= x.get("pitch", 1); n = x["name"].replace("minecraft:", "")
    return pick(n, rnd, vol, pit, deep + 1) if x.get("type") == "event" else (f"minecraft/sounds/{n}.ogg", vol, pit, x.get("attenuation_distance", 16))
WAV = {}
def wav(k):
    if k not in WAV:
        b = subprocess.run(["ffmpeg", "-v", "error", "-i", str(obj(k)), "-f", "f32le", "-ar", str(SR), "-ac", "1", "-"], capture_output=True, check=True).stdout; WAV[k] = np.frombuffer(b, "<f4")
    return WAV[k]
rows = [json.loads(l) for l in open(R / (clip + ".jsonl"), encoding="utf-8")]; rows = [r for r in rows if r.get("p") and "f" in r]
if not rows: sys.exit("STOP: no positions in the log")
fps = 30.; probe = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=r_frame_rate:format=duration", "-of", "json", str(R / (clip + ".mkv"))], capture_output=True, text=True)
try: q = json.loads(probe.stdout); a, b = q["streams"][0]["r_frame_rate"].split("/"); fps = int(a) / int(b)
except Exception: pass
try: dur = float(q["format"]["duration"])
except Exception: dur = (max(r["f"] for r in rows) + 1) / fps
mix = np.zeros((int(dur * SR) + 6 * SR, 2)); used, far, lost = {}, {}, {}; pos = {}; seen = set()
for r in rows: pos[r["f"]] = r
F = sorted(pos)
for i, r in enumerate(rows):
    for j, e in enumerate(r.get("snd") or []):
        t = e.split(); f, ev = int(t[0]), t[1].replace("minecraft:", "")
        if len(t) < 5: lost[ev + " (no place in the log)"] = lost.get(ev + " (no place in the log)", 0) + 1; continue
        xyz = [float(x) for x in t[2:5]]; w = pos[min(F, key=lambda x: abs(x - f))]; ear = [w["p"][0], w["p"][1] + 1.62, w["p"][2]]; d = math.dist(xyz, ear)
        rnd = random.Random(zlib.crc32(f"{clip}{i}{j}".encode())); c = pick(ev, rnd)
        if not c: lost[ev] = lost.get(ev, 0) + 1; continue
        k, v, p, att = c; v0, lo, hi = next((x[1:] for x in KNOWN if re.search(x[0], ev)), (1, 1, 1)); v *= v0; p = min(2, max(.5, p * rnd.uniform(lo, hi)))
        g = LEVEL * min(1, v) * max(0, 1 - d / (att * max(1, v)))
        if g <= 0: far[ev] = far.get(ev, 0) + 1; continue
        if k not in ob or not obj(k).is_file(): lost[ev] = lost.get(ev, 0) + 1; continue
        a = wav(k); n = int(len(a) / p); a = np.interp(np.arange(n) * p, np.arange(len(a)), a) if p != 1 else a
        ang = math.atan2(-(xyz[0] - ear[0]), xyz[2] - ear[2]) - math.radians(w["r"][0]); side = math.sin(ang) * min(1, max(0, math.hypot(xyz[0] - ear[0], xyz[2] - ear[2]) - 1) / 2)      # +1 = right ear
        s = int(f / fps * SR); L = min(len(a), len(mix) - s)
        if s < 0 or L <= 0: continue
        mix[s:s + L, 0] += a[:L] * g * math.sqrt((1 - side) / 2); mix[s:s + L, 1] += a[:L] * g * math.sqrt((1 + side) / 2); used[ev] = used.get(ev, 0) + 1
mix = mix[:int(dur * SR)]
pk = np.abs(mix).max()
if pk > .98: mix = np.where(np.abs(mix) > .6, np.sign(mix) * (.6 + .38 * np.tanh((np.abs(mix) - .6) / .38)), mix)      # only the loudest moments bend, nothing cracks
out.write_bytes((mix * 32767).astype("<i2").tobytes())
db = 20 * math.log10(max(float(np.sqrt((mix ** 2).mean())), 1e-9))
print(f"{out}  {dur:.2f} s, {db:.0f} dB\n  played:", dict(sorted(used.items(), key=lambda x: -x[1]))); print("  too far away to hear, left out:", far or "none"); print("  not possible (no file or unknown):", lost or "none")
sys.exit(1 if db < -80 else 0)
