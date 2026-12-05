# HANDOFF: run the ShoeBilly_ vertical 3D animated Shorts channel (snapshot 2026-12-05 17:50 UTC)

This single file is everything: the strategy, the rules, the exact operating procedure, every script verbatim, and the live state
(published log + idea bank). Built by Claude (Sonnet 5.5) in a cloud sandbox. Latest copy of this file:
https://raw.githubusercontent.com/pbisjoint/missed-call-text-back-ai/channel-videos/HANDOFF.md

## 0. What to tell the AI that receives this (paste this first)
"Read HANDOFF.md fully. You are the producer of a YouTube Shorts channel. Do exactly what section 4 says, one short per day, using the
code in section 7 unchanged unless a test render proves a fix is needed. First run the section 3 environment check and tell me honestly
which tools you have and which you do not. Never assume a tool exists: test it. If a tool is missing, use the fallback in section 3.
Never skip the quality gate (section 5). Never post unverified facts. Plan before acting; be efficient."

## 1. Honest limits (read before promising anything)
- The original runs in a Linux sandbox with: shell, internet allowlist (PyPI, GitHub, polyhaven.com, huggingface.co), 2 CPU cores,
  a 252 GB disk with only ~2.5 GB free (so delete intermediates), Python 3.13 (Blender `bpy` 5.3.0 wheel) and Python 3.12 (Chatterbox TTS + faster-whisper), ffmpeg 6.1.
- One short = ~800 Cycles frames at 540x960, 4 spp (about 4.2 s a frame on 2 cores, ~55 min) plus ~10 min of TTS and ~10 min of assembly.
  Background jobs die when a chat turn ends: keep the turn alive, poll with sleeps under 10 minutes, rendering resumes (frames are skipped if they exist).
- If the receiving AI has NO shell, no internet, or cannot pip-install `bpy`, it cannot render. It can still do topics, scripts, validation,
  captions/titles/descriptions, and the upload payload; give the user the commands from section 3/4 to run the render on their own PC.
  Do not claim to have rendered or uploaded anything that you did not actually execute and verify (check files exist, check the post id).
- Upload used Zernio (a social posting API, YouTube account id below). Zernio cannot set "paid promotion"; the user confirms it says No in YouTube Studio.
- Secrets are NOT in this file: GitHub push access and the Zernio key/connection must be provided by the user.

## 2. Channel facts and standing settings
- Channel: YouTube @shoebilly_67 ("ShoeBilly_"). Style: Zack D. Films (29.9M subs): vertical 9:16, 3D animated fact Shorts, 60 fps, colour-highlight
  on the spoken word, smash zooms, whip cuts, bloom, 3D number text, big captions with the current word coloured.
- Hard rules: max 1 public short per day, slot 12:30 PM America/New_York, upload exactly once, CC0/CC-BY assets only, every number confirmed by
  2 credible non-Wikipedia sources, never repeat a premise, no unverified facts, no copied characters/brands.
- Upload settings every time: Entertainment (categoryId 24), paid promotion No, AI disclosure No (containsSyntheticMedia false), not made for kids,
  visibility public, scheduled 12:30:00 America/New_York. Zernio YouTube accountId 6b099843ce60fbbd120eeddd.
- Title: Title Case, ONE emotion emoji at the end, 30-50 chars (<=100). Description: hook line + keyword, 2-3 verified fact lines with source names,
  3-5 hashtags including #Shorts. Tags list.
- Hosting: GitHub repo pbisjoint/missed-call-text-back-ai, branch `channel-videos` ONLY (never main): shorts/YYYY-MM-DD_slug.mp4, state/published.json,
  state/idea_bank.json, pipeline/*. Public URL pattern https://raw.githubusercontent.com/pbisjoint/missed-call-text-back-ai/channel-videos/shorts/<file>
  (Zernio pulls the video from that URL; confirm it returns HTTP 200 before posting).
- Commit trailer used by Claude (change to your own attribution): Co-Authored-By: ... / Claude-Session: ...

## 2b. Strategy and diagnosis (from the 2026-12-05 analysis doc, condensed; numbers checked then)
- Our five shorts: manhole covers 23 s, 31,720 views, like 1.22%, avg watch 12.3 s (54% of length), hook 5 words; hydrant codes 25 s, 2,492 views, 12.4 s, hook 11;
  oil barrel 34 s, 1,396 views, 10.7 s, hook 10; airplane window 22 s, 1,236 views, 8.2 s, hook 8; centennial bulb 29 s, 521 first-day views, hook 14.
  The 12.7x view gap came from the feed serving it to more people, not from longer watching. 96.6-97.1% of views come from the Shorts feed.
- Our like rate 1.0-1.5% vs Zack median 4.7% (24 recent shorts). Zack views range 271K-14.4M (53x spread): variance is normal. The manhole script
  was the shortest (68 words), shortest hook (5 words) and answered in sentence 2.
- Zack is a staffed studio (ideation 20+ pitches/week, script 65-95 words, researchers reject Wikipedia/blogs as primary, 3D animators in Blender,
  20-45 s clips). Top recent shorts show a physical stunt/experiment; emotional/moral stories earn higher like rate (7.1% vs 4.2%) but not the biggest views.
- Platform rules: Shorts views now count on start/replay; engaged views drive Partner Program pay. Templated/generic/repetitive content and content designed
  to upset or emotionally manipulate is ineligible for monetization (YouTube Help "inauthentic content", TechCrunch 2026-07-20). So: vary look per short,
  every short has its own storyline, people stories must inform not manipulate.
- Plan adopted (RULES v7 below): hook <=7 words; answer in sentence 2, then proof, then one twist; 65-80 words (see length note); demo shot; look cards;
  idea bank of 40 scored pitches; 10-short A/B test of lane A (object riddles) vs lane B (true people/animal stories) in order A B B A A B B A A B, read at 7 days
  (median views and like rate), then ask the user before changing the mix; stay at 1 short/day; log 48 h and 7 d metrics; ask the user for Studio
  "Viewed vs Swiped away" percentages. Description test (plan item 6) was NOT adopted.

## 3. Environment: check, then install (test every tool, never assume)
```bash
# check
python3 --version; ffmpeg -version | head -1; nproc; df -h . | tail -1; python3 -c "import numpy, PIL; print('np/pil ok')"
# Blender as a python module (worked with Python 3.13; large download; other Python versions untested)
python3 -m venv venv && venv/bin/pip install bpy==5.3.0 numpy pillow
# TTS + word timing (separate venv, Python 3.12 worked)
python3.12 -m venv venv_tts && venv_tts/bin/pip install chatterbox-tts==0.1.7 faster-whisper==1.2.1 soundfile numpy torch==2.6.0
# system: ffmpeg (with libx264, minterpolate), fonts Montserrat (captions) -> path used in captions60.py FONTS list; install any Montserrat/Poppins bold TTF and edit FONTS
mkdir -p work/scripts work/assets work/out && cd work   # copy the scripts from section 7 into work/scripts
```
Fallbacks: no `bpy` -> render is impossible there, hand the render to the user's PC (Blender 4.x/5.x also works if you adapt `zshorts.py`; EEVEE failed headless on the sandbox, Cycles CPU works).
No Chatterbox -> any TTS that outputs per-line wav works; then produce `timings.json` ([{id,text,start,end}]) and `words.json` ([{w,s,e}]) in the same format and run the same mastering chain
(highpass 80, EQ, compressor, loudnorm -16 LUFS / TP -1.5). No Zernio -> use YouTube Studio manual upload with the same title/description/tags and scheduling.
Poly Haven downloads need a non-default User-Agent header (default python UA gets 403). Assets: Poly Haven models/HDRIs/textures (CC0, downloaded on demand by zshorts.py into assets/ph),
Quaternius LowPoly animated men (CC0, people lane; assets/q_animatedmen from quaternius.com).

## 4. Operating procedure for ONE day's short (do in order; this is what the daily scheduled run does)
A. Slot: the short publishes TODAY at 12:30 America/New_York. Skip if state/published.json already has today's date. (Claude's chain also reschedules itself the first thing each run; in another system use your own daily trigger.)
B. State: pull the repo; read state/published.json, state/idea_bank.json, pipeline/RULES_v7.md (section 6 below).
C. Disk: if under 3 GB free, delete old render intermediates in work/out (frame folders `*_frames`, qa dirs), never scripts/assets/venvs.
D. Metrics log: for every published.json entry without a "baseline" object that is >=2 days old and lacks metrics_48h (>=7 days, no metrics_7d): pull views, likes, comments (Zernio analytics or YouTube Studio), like_rate = likes/views, average view duration if available; write them into that entry. Ask the user for Studio Viewed vs Swiped away % once per new entry.
E. Topic: `python3 pipeline/check_script.py --schedule` (expected lane A/B and allowed looks) then `--pick` (best eligible pitch). RE-VERIFY every number with 2 credible non-Wikipedia sources (web search); reject failing pitches (status "rejected" + reason). Download the hero model (Poly Haven slug in `hero`) and LOOK at a test frame before building. After picking: mark pitch "used" with date; add >=3 new scored pitches; keep >=30 candidates. Reject defamatory, medical-advice, tragedy-exploiting, private-person topics.
F. Script: write `voN/lines.json` = [{"id","text","gap"}] (hook, then sentences; gaps 0.3 s, hook 0.35). Write `voN/manifest.json` (lane, test_group, look_id, hero, answer_key, demo_shot{desc,start_s,seconds}, facts[{claim,sources[]}], numbers_verified_twice). Run `python3 pipeline/check_script.py voN/lines.json voN/manifest.json` until `RESULT: PASS`.
G. Voice (v2): `venv_tts/bin/python scripts/cb_vo.py voN` (defaults 0.35 0.5 0.7 7; `CB_PRESET=hype` for 0.60/0.35/0.8). It re-generates any take whose words do not match the script (3 tries), evens the pace between lines, masters with two-pass loudnorm, then runs align_words.py itself (script-matched words.json) and writes voice_report.json: READ IT (attempts, wer, tempo). Optional per-line `say` respelling or pronunciations.json for names. Update manifest demo_shot.start_s from timings.
H. Scene: copy scripts/short_ducks.py to a new scene script (it is the latest template; it imports zshorts.py). Change VO, LOOK_ID, shot list, props, 3D text and key moments; follow the look card; calm camera (cam_shot, no shake). Run `venv/bin/python scene.py plan` (writes out/sb_meta.json). ALWAYS render low-res QA stills of every shot first (`stills <outdir> 360 640 12 <frames...>`), LOOK at them, fix clipping/whitish glow/tiny subjects/text cut off, then render full: `nohup venv/bin/python scene.py anim out/<name>_frames 540 960 4 1 <N> > log 2>&1 &` (resumable).
I. Assemble: `CAP_ACCENT=<look caption_accent> python3 scripts/assemble60b.py out/<name>_frames voN out/<name>.mp4 540 960 out/sb_meta.json` (30->60 fps minterpolate, zooms, whips, bloom, captions, sfx, -16 LUFS).
J. Gate: `python3 scripts/gate60.py out/<name>.mp4 out/sb_meta.json <demo_start_s> <demo_seconds>` must print no FAIL; also view ~12 sampled frames (hook visible by 2 s, captions legible, text inside frame, nothing clipped) and re-check facts against the script. Fix once and recheck; if still failing do NOT publish, report.
K. Upload exactly ONCE: copy mp4 to shorts/YYYY-MM-DD_slug.mp4, commit+push to channel-videos, confirm the raw URL is 200. Check the posts list first (no duplicate). Create the post: content, media_items [{type:video,url:RAW_URL}], platforms [{platform:youtube, accountId:6b099843ce60fbbd120eeddd, platformSpecificData:{title, visibility:public, categoryId:"24", madeForKids:false, containsSyntheticMedia:false}}], scheduled_for today 12:30:00 timezone America/New_York (if already past, next day's slot), tags, unique idempotency_key. Never retry with a new key.
L. Log: update state/published.json (date, slug, title, topic, category, slot, zernio_post_id, file, lane, test_group, look_id, hook_words, script_words, answer_key, demo_shot, hero), push, then report: title, post id, slot, sources, gate results, test position (n of 10, group, look), metrics logged, reminder to confirm "Paid promotion: No" in Studio.

## 5. Quality gate (all must hold)
60 fps, 540x960, 26-48 s, -16 LUFS +/-1.5, true peak <= -1 dBFS, hook moves in first second, no duplicate frames, no camera shake, demo shot >= 2.0 s and moving, captions legible, text inside 9:16 frame (portrait horizontal FOV: frame width = distance*20.25/lens), nothing clipped, facts match the script, check_script PASS, look differs from the last two.

## 5b. Lessons learned (do not relearn)
- EEVEE fails headless; Cycles CPU + OIDN, denoising_quality FAST, 4 spp, 540x960 is the working budget. Render low-res stills of every shot first, always.
- Detailed real CC0 hero models (Poly Haven) are mandatory; procedural blobs were rejected by the user ("terrible 3D models"). Check imported model scale: a Poly Haven rock field was 60 m wide and swallowed the camera (black frames). Bisect black renders by hiding objects.
- Glow only on the object's own material colour, peak <= 0.9, never on the whole object (blows out white).
- Text near the camera is blurred by DOF unless the fstop is high or it sits at the focus distance. Keep 3D text inside the 9:16 frame.
- Duck beak axis: model forward is -Y at yaw 0 (faces camera at yaw ~ -25 deg from a camera at -Y).
- Whisper may transcribe numerals ("28,800" -> "28", "1992"); scene scripts use alias lists in word().
- Voice speed is about 2.9 words/s, so 26 s needs >= ~74 words (the validator prints the estimate).
- Background jobs die at the end of a chat turn; keep polling in the same turn. Disk fills: delete old `*_frames`.
- No camera shake; calm cameras. Vary look per short (looks.json). People lane: public/historical figures or animals only, inform, never exploit tragedy.
- Zernio cannot set paid promotion; Windsor upload is rate-limited (not used).

## 6. RULES v7 (verbatim, state/rules)
# RULES v7 (from 2026-12-05). Overrides the zach-shorts-creator skill (v6) where they conflict.

Approved by the user on 2026-12-05 ("whatever gets the millions of views") after the strategy doc
"Zack D. Films strategy and our channel diagnosis" (https://claude.ai/artifact/RikYLNWnRtDDt1K2NCQieb).
Still fixed: 1 public short per day max, 12:30 PM America/New_York slot, Zernio upload exactly once,
Entertainment (24), paid promotion No, AI disclosure No, not made for kids, CC0/CC-BY assets only,
every number confirmed by 2 credible sources (Wikipedia and blogs are not primary), never repeat a premise.

## 1. Script
- Sentence 1 is the hook: 7 words or fewer, a question or claim about something viewers have seen.
  No "Did you know", "Today", "Welcome", "In this video".
- Sentence 2 states the ANSWER (or the startling fact) outright. It must contain the manifest `answer_key`.
- Then proof (1 to 2 sentences, a number or mechanism), then ONE twist as the last sentence. Stop there:
  no recap, no call to action.
- 65 to 80 words total, 5 to 10 sentences, numbers written as words (no digits). Speech runs about 2.9 words per second, so the 26 s gate needs about 74+ words (check_script.py prints the estimate); 65-73 word scripts fail the gate.
- Titles unchanged: Title Case, ONE emotion emoji at the end, 30 to 50 characters, <= 100.

## 2. Demonstration shot (mandatory)
Every short has one shot where the hero physically does the thing that proves the answer (square cover
drops through its hole; tape hook slides in and out; ducks scatter). At least 2.0 s on screen, hero
centred, camera calm, nothing else moving. Record it in the manifest as demo_shot {desc, start_s, seconds}.

## 3. Look card (variation between shorts)
Pick a look from pipeline/looks.json that differs from the last 2 published shorts (different look_id AND
different hdri from the last one). The look sets: HDRI + sun, glow accent, number colour, caption accent
colour (env CAP_ACCENT=#RRGGBB read by captions60.py), camera pattern. Values are starting points: QA stills
decide the final exposure. Camera patterns: push-in (slow dolly, ease in/out), slow-orbit (<= 35 degrees
over the shot, eased), low-hero (camera at ~0.25 x hero height, slow rise). NO handheld shake
(cam_shot shake=0). A punch-in zoom of <= 6 frames on the answer word is allowed.
Do not reuse the same scene skeleton ordering twice in a row: change the shot order or the prop layout.

## 4. Lanes and the 10-short test
- Group A = lane "object" (everyday object or famous question). Group B = lane "people" (true story,
  person or animal at the centre, a visible event, public record).
- Test order for the first 10 test shorts: A B B A A B B A A B (indexed by how many published.json entries
  already carry a test_group). check_script.py prints the expected group.
- People-story rules: two credible sources per fact; no private individuals (documented public figures or
  historical figures only); no medical advice; no tragedy exploitation, nothing built to upset or manipulate
  viewers; inform, do not mourn. Skip pitches whose risk field says "skip".
- After 10 test shorts have 7 days of data: compare median views and median like rate per group, report to the
  user in the daily message, and ask before changing the mix. Default after the test if the groups split:
  keep both, people lane at 1 in 4.

## 5. Topic selection
- Pick from state/idea_bank.json: status "candidate", lane = expected group, model_ok true, total >= 16 of 21
  (best total first; famous bonus breaks ties). Pitch scores are estimates made on 2026-12-05 and Verifiable is
  preliminary: RE-VERIFY every fact with 2 credible sources today; if a fact fails, mark the pitch
  status "rejected" with a reason and take the next one.
- Criteria (0-3 each): visual, hook, verifiable, twist, fresh, seen (everyone has seen it / knows the story),
  oneimg (the answer shows in one image). famous bonus: +1 if it is a famous question, riddle or interview classic.
- The hero must be a detailed real CC0 model (Poly Haven slug in `hero`). Download it, render a test frame, look
  at it before rendering. No model, no short.
- Refill: after picking, add at least 3 new scored pitches so the bank keeps >= 30 candidates; set the used
  pitch status "used" with the date.

## 6. Metrics log (48 hours and 7 days)
Every daily run, for each published.json entry WITHOUT a "baseline" object (baseline = pre-v7 shorts, already
recorded) that is >= 2 days old and has no metrics_48h (and >= 7 days old
with no metrics_7d): pull views, likes, comments from Zernio analytics (analytics_get_analytics), compute
like_rate = likes / views, and try ONE Windsor youtube get_data call for average view duration (skip silently on
quota errors, never retry). Write metrics_48h / metrics_7d = {logged_at, views, likes, comments, like_rate,
avg_watch_s or null}. If an entry was logged this run, end the final message with ONE line asking the user for
that short's Studio "Viewed vs Swiped away" percentages.

## 7. Gate additions (in addition to the v6 gate)
check_script.py passes (script + manifest); demo shot visible >= 2 s in the sampled frames; the look differs
from the last two; no camera shake; numbers inside the 9:16 frame; facts match the script.

## 8. published.json entry fields (new)
lane, test_group (A/B), look_id, hook_words, script_words, answer_key, demo_shot, hero (slug),
metrics_48h, metrics_7d, studio (viewed_pct / swiped_pct, filled only when the user supplies them).

## 7. Code (verbatim). Put each file at the stated name; scripts expect /home/claude/work paths (edit CACHE/ZS_CACHE and the `base` path in check_script.py for your machine).

### 7.1 Scene helpers (Blender/bpy): reset, sky, sun, ground, props, Poly Haven downloader
`zshorts.py`

````python
"""zshorts.py - headless-Blender (bpy) helpers for Zach-D-style 3D shorts.
Import from a script run with:  venv/bin/python -I your_scene.py   (bpy is a pip wheel)
"""
import os, json, math, random, urllib.request, hashlib
import bpy
from mathutils import Vector, Matrix

UA = {"User-Agent": "zach-shorts-creator/1.0"}          # Poly Haven 403s the default python UA
CACHE = os.environ.get("ZS_CACHE", "/home/claude/work/assets")


# ---------- downloads (Poly Haven, CC0) ----------
def _get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=90).read()

def _json(url):
    return json.loads(_get(url))

def _dl(url, dest):
    if not os.path.exists(dest):
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "wb") as f:
            f.write(_get(url))
    return dest

def ph_list(kind, category=None):
    """kind: models|textures|hdris. Returns {asset_id: info}."""
    q = f"https://api.polyhaven.com/assets?t={kind}" + (f"&c={category}" if category else "")
    return _json(q)

def ph_hdri(aid, res="1k"):
    u = _json(f"https://api.polyhaven.com/files/{aid}")["hdri"][res]["hdr"]["url"]
    return _dl(u, f"{CACHE}/ph/{aid}_{res}.hdr")

def ph_tex(aid, res="1k"):
    f = _json(f"https://api.polyhaven.com/files/{aid}")
    out = {}
    for key, name in (("Diffuse", "diff"), ("Rough", "rough")):
        if key in f and res in f[key]:
            fmt = "jpg" if "jpg" in f[key][res] else "png"
            out[name] = _dl(f[key][res][fmt]["url"], f"{CACHE}/ph/{aid}/{name}_{res}.{fmt}")
    return out

def ph_model(aid, res="1k"):
    g = _json(f"https://api.polyhaven.com/files/{aid}")["gltf"][res]["gltf"]
    d = f"{CACHE}/ph/{aid}_{res}"
    main = _dl(g["url"], f"{d}/{os.path.basename(g['url'])}")
    for rel, v in g.get("include", {}).items():
        _dl(v["url"], f"{d}/{rel}")
    return main


# ---------- scene ----------
def reset(w=540, h=960, fps=24, samples=12):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s = bpy.context.scene
    s.render.resolution_x, s.render.resolution_y, s.render.resolution_percentage = w, h, 100
    s.render.fps = fps
    s.render.engine = "CYCLES"
    s.cycles.device = "CPU"
    s.cycles.samples = samples
    s.cycles.use_denoising = True
    s.render.threads_mode = "FIXED"
    s.render.threads = os.cpu_count() or 2
    s.render.image_settings.file_format = "PNG"
    bpy.context.preferences.edit.keyframe_new_interpolation_type = "LINEAR"
    return s

def sky(hdr, strength=1.0, rot_deg=0):
    w = bpy.data.worlds.new("sky")
    bpy.context.scene.world = w
    w.use_nodes = True
    n, l = w.node_tree.nodes, w.node_tree.links
    env = n.new("ShaderNodeTexEnvironment")
    env.image = bpy.data.images.load(hdr)
    mp = n.new("ShaderNodeMapping")
    mp.inputs["Rotation"].default_value[2] = math.radians(rot_deg)
    tc = n.new("ShaderNodeTexCoord")
    l.new(tc.outputs["Generated"], mp.inputs["Vector"])
    l.new(mp.outputs["Vector"], env.inputs["Vector"])
    bg = n["Background"]
    bg.inputs["Strength"].default_value = strength
    l.new(env.outputs["Color"], bg.inputs["Color"])

def ground(tex, size=80, tile=24):
    bpy.ops.mesh.primitive_plane_add(size=size)
    o = bpy.context.object
    m = bpy.data.materials.new("ground")
    m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    bsdf = n["Principled BSDF"]
    tc, mp = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeMapping")
    mp.inputs["Scale"].default_value = (tile, tile, tile)
    l.new(tc.outputs["UV"], mp.inputs["Vector"])
    def img(path, cs):
        t = n.new("ShaderNodeTexImage")
        t.image = bpy.data.images.load(path)
        t.image.colorspace_settings.name = cs
        l.new(mp.outputs["Vector"], t.inputs["Vector"])
        return t
    if "diff" in tex:
        l.new(img(tex["diff"], "sRGB").outputs["Color"], bsdf.inputs["Base Color"])
    if "rough" in tex:
        l.new(img(tex["rough"], "Non-Color").outputs["Color"], bsdf.inputs["Roughness"])
    o.data.materials.append(m)
    return o

def prop(path, loc=(0, 0, 0), rot_z=0, scale=1.0):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=path)
    new = [o for o in bpy.data.objects if o not in before]
    root = bpy.data.objects.new("prop_root", None)
    bpy.context.scene.collection.objects.link(root)
    for o in new:
        if o.parent is None:
            o.parent = root
    root.location, root.rotation_euler.z, root.scale = loc, math.radians(rot_z), (scale,) * 3
    return root

def _world_bounds(objs):
    pts = [o.matrix_world @ Vector(c) for o in objs if o.type == "MESH" for c in o.bound_box]
    return (Vector((min(p[i] for p in pts) for i in range(3))),
            Vector((max(p[i] for p in pts) for i in range(3))))

def rig_facing(arm):
    """Angle (radians, world XY) a rig faces at yaw 0, from heel->toe of 'foot' bones.
    Quaternius FBX faces -Y (-pi/2). Returns pi/2 (Blender +Y) only if no foot bones found - then verify visually."""
    vs = []
    for b in arm.data.bones:
        n = b.name.lower()
        if "foot" in n and not n.endswith("_end") and "pole" not in n:
            v = arm.matrix_world.to_3x3() @ (b.tail_local - b.head_local)
            vs.append(Vector((v.x, v.y, 0.0)))
    if not vs:
        return math.pi / 2
    f = sum(vs, Vector((0, 0, 0)))
    return math.atan2(f.y, f.x)

def character(path, action="Run", height=1.8, total_frames=96):
    """Import rigged char (.fbx/.glb), normalise to `height` m, feet on z=0,
    loop the named action (substring match) over total_frames via an NLA strip.
    Returns a root empty you can keyframe (location / rotation_euler.z)."""
    before = set(bpy.data.objects)
    (bpy.ops.import_scene.fbx if path.lower().endswith(".fbx") else bpy.ops.import_scene.gltf)(filepath=path)
    new = [o for o in bpy.data.objects if o not in before]
    arm = next(o for o in new if o.type == "ARMATURE")
    # FBX importer quirk: materials arrive with Alpha=0 (character renders invisible). Force opaque.
    for o in new:
        if o.type == "MESH":
            for slot in o.material_slots:
                b = slot.material.node_tree.nodes.get("Principled BSDF") if slot.material and slot.material.use_nodes else None
                if b is not None and not b.inputs["Alpha"].is_linked:
                    b.inputs["Alpha"].default_value = 1.0
    root = bpy.data.objects.new("char_root", None)
    bpy.context.scene.collection.objects.link(root)
    root["facing"] = rig_facing(arm)          # angle (rad) the rig faces at yaw 0, from heel->toe foot bones
    root["arm"] = arm.name
    for o in new:
        if o.parent is None:
            o.parent = root
    bpy.context.view_layer.update()
    lo, hi = _world_bounds(new)
    k = height / max(hi.z - lo.z, 1e-6)
    root.scale = (k, k, k)
    bpy.context.view_layer.update()
    lo, _ = _world_bounds(new)
    root.location.z -= lo.z
    act = next(a for a in bpy.data.actions if action.lower() in a.name.lower())
    arm.animation_data_create()
    arm.animation_data.action = act
    tr = arm.animation_data.nla_tracks.new()
    a0, a1 = act.frame_range
    st = tr.strips.new(act.name, int(a0), act)
    st.repeat = max(1.0, math.ceil(total_frames / max(a1 - a0, 1)))
    arm.animation_data.action = None
    return root

def key_path(obj, pts, face=True, yaw_offset=0.0):
    """pts: [(frame,(x,y,z)),...]. Linear move; optionally yaw to face travel direction."""
    facing = obj.get("facing", math.pi / 2)
    for (f0, p0), (f1, p1) in zip(pts, pts[1:]):
        if face:
            obj.rotation_euler.z = math.atan2(p1[1] - p0[1], p1[0] - p0[0]) - facing + math.radians(yaw_offset)
            obj.keyframe_insert("rotation_euler", frame=f0)
    for f, p in pts:
        obj.location = (p[0], p[1], obj.location.z if len(p) < 3 else p[2])
        obj.keyframe_insert("location", frame=f)

def camera(follow, keys, lens=24, shake=0.05, aim_height=1.0, f_end=96):
    """keys: [(frame,(x,y,z)),...] camera positions; Track-To follows `follow`.
    Smoothstep between keys + sin-noise handheld shake, keyed every frame."""
    cd = bpy.data.cameras.new("cam"); cd.lens = lens
    cam = bpy.data.objects.new("cam", cd)
    bpy.context.scene.collection.objects.link(cam)
    aim = bpy.data.objects.new("aim", None)
    bpy.context.scene.collection.objects.link(aim)
    c = cam.constraints.new("TRACK_TO"); c.target = aim
    c.track_axis, c.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"
    for f in range(1, f_end + 1):
        bpy.context.scene.frame_set(f)
        for (f0, p0), (f1, p1) in zip(keys, keys[1:]):
            if f0 <= f <= f1:
                t = (f - f0) / max(f1 - f0, 1); t = t * t * (3 - 2 * t)
                p = [p0[i] + (p1[i] - p0[i]) * t for i in range(3)]
                break
        else:
            p = list(keys[-1][1])
        j = [shake * (math.sin(f * 0.9 + i * 2.1) + 0.5 * math.sin(f * 2.3 + i)) for i in range(3)]
        cam.location = Vector(p) + Vector(j)
        cam.keyframe_insert("location", frame=f)
        aim.location = follow.location + Vector((0, 0, aim_height))
        aim.keyframe_insert("location", frame=f)
    bpy.context.scene.camera = cam
    return cam

def _scene_fingerprint():
    """sha256 over the running scene script + every file named in PROVENANCE_FILES (colon separated, e.g. timings.json:words.json) + resolution/fps/samples."""
    import hashlib, sys
    h = hashlib.sha256(); s = bpy.context.scene
    files = [os.path.abspath(sys.argv[0])] + [f for f in os.environ.get("PROVENANCE_FILES", "").split(":") if f]
    for f in files:
        if os.path.isfile(f): h.update(open(f, "rb").read())
    h.update(f"{s.render.resolution_x}x{s.render.resolution_y}@{s.render.fps}:{getattr(s.cycles, 'samples', 0)}".encode())
    return h.hexdigest()

def render(out_dir, start=1, end=96, step=2, prefix="f_"):
    """step=2 renders every 2nd frame (draft/cloud budget); rebuild fps with ffmpeg.
    Resumable renders (use_overwrite False) keep old frames, so the output dir carries a .provenance.json: if the scene script / inputs changed since the
    frames were written, the render stops instead of mixing old and new pictures. Set FRESH_FRAMES=1 to wipe the stale frames and start over."""
    import json, glob
    os.makedirs(out_dir, exist_ok=True)
    s = bpy.context.scene
    fp = _scene_fingerprint(); pp = os.path.join(out_dir, ".provenance.json")
    if os.path.isfile(pp):
        old = json.load(open(pp)).get("fingerprint")
        if old != fp:
            if os.environ.get("FRESH_FRAMES") == "1":
                for f in glob.glob(os.path.join(out_dir, prefix + "*.png")): os.remove(f)
            else:
                raise SystemExit(f"STALE FRAMES in {out_dir}: the scene script or its inputs changed since these frames were rendered. "
                                 f"Delete the folder or re-run with FRESH_FRAMES=1. (Mixing old and new frames makes visible jumps.)")
    json.dump({"fingerprint": fp, "script": os.path.basename(__import__("sys").argv[0])}, open(pp, "w"))
    s.frame_start, s.frame_end, s.frame_step = start, end, step
    s.render.filepath = os.path.join(out_dir, prefix)
    bpy.ops.render.render(animation=True)

def render_stills(out_dir, frames, prefix="s_"):
    """Cheap look-before-you-render: a few single frames to inspect."""
    os.makedirs(out_dir, exist_ok=True)
    s = bpy.context.scene
    for f in frames:
        s.frame_set(f)
        s.render.filepath = os.path.join(out_dir, f"{prefix}{f:04d}.png")
        bpy.ops.render.render(write_still=True)


# ---------- v2: look, fog, multi-camera shots, rolling prop, QA ----------
def look(s, mblur=True):
    vs = s.view_settings
    vs.view_transform = "AgX"
    for cand in ("AgX - Punchy", "Punchy"):      # enum list is dynamic: just try assigning
        try:
            vs.look = cand
            break
        except Exception:
            pass
    c = s.cycles
    c.max_bounces, c.diffuse_bounces, c.glossy_bounces, c.transmission_bounces, c.volume_bounces = 4, 2, 2, 2, 1
    c.caustics_reflective = c.caustics_refractive = False
    c.sample_clamp_indirect = 8.0
    if mblur:
        s.render.use_motion_blur = True
        s.render.motion_blur_shutter = 0.3

def fog(density=0.007, size=(120, 40, 14), center=(0, 4, 6.9), color=(0.85, 0.9, 1.0)):
    """Finite fog box (a WORLD volume extends to infinity and turns the whole sky black - verified)."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=center)
    o = bpy.context.object; o.scale = size; o.name = "fog_box"
    o.visible_shadow = False
    m = bpy.data.materials.new("fog"); m.use_nodes = True
    n, l = m.node_tree.nodes, m.node_tree.links
    n.remove(n["Principled BSDF"])
    v = n.new("ShaderNodeVolumeScatter")
    v.inputs["Density"].default_value = density
    v.inputs["Color"].default_value = (*color, 1.0)
    v.inputs["Anisotropy"].default_value = 0.3
    l.new(v.outputs["Volume"], n["Material Output"].inputs["Volume"])
    o.data.materials.append(m)
    return o

def camera_shot(follow, keys, f_start, f_end, name, lens=24, shake=0.04, aim_height=1.0, rel=True, fstop=2.8):
    """One camera per shot, bound to the timeline by a marker (so renders cut between shots).
    keys [(frame,(x,y,z))]: offsets from `follow` if rel else world positions."""
    s = bpy.context.scene
    cd = bpy.data.cameras.new(name); cd.lens = lens
    cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop
    cam = bpy.data.objects.new(name, cd); s.collection.objects.link(cam)
    aim = bpy.data.objects.new(name + "_aim", None); s.collection.objects.link(aim)
    cd.dof.focus_object = aim
    c = cam.constraints.new("TRACK_TO"); c.target = aim
    c.track_axis, c.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"
    for f in range(f_start, f_end + 1):
        s.frame_set(f)
        p = list(keys[-1][1])
        for (f0, p0), (f1, p1) in zip(keys, keys[1:]):
            if f0 <= f <= f1:
                t = (f - f0) / max(f1 - f0, 1); t = t * t * (3 - 2 * t)
                p = [p0[i] + (p1[i] - p0[i]) * t for i in range(3)]
                break
        j = [shake * (math.sin(f * 0.9 + i * 2.1) + 0.5 * math.sin(f * 2.3 + i)) for i in range(3)]
        base = follow.location.copy() if rel else Vector((0, 0, 0))
        cam.location = base + Vector(p) + Vector(j)
        cam.keyframe_insert("location", frame=f)
        aim.location = follow.location + Vector((0, 0, aim_height))
        aim.keyframe_insert("location", frame=f)
    m = s.timeline_markers.new(name, frame=f_start); m.camera = cam
    if s.camera is None:
        s.camera = cam
    return cam

def _descendants(root):
    out, stack = [], [root]
    while stack:
        o = stack.pop(); out.append(o); stack.extend(o.children)
    return out

def rolling_barrel(path, scale, pts):
    """Giant barrel on its side rolling along +X (axis along Y). pts [(frame, x)]. Returns (pivot, radius)."""
    s = bpy.context.scene
    r = prop(path, scale=scale); r.rotation_euler.x = math.pi / 2
    bpy.context.view_layer.update()
    lo, hi = _world_bounds(_descendants(r))
    R = (hi.z - lo.z) / 2
    r.location += Vector((0, 0, R)) - (lo + hi) / 2
    P = bpy.data.objects.new("roll_pivot", None); s.collection.objects.link(P)
    P.location = (0, 0, R); bpy.context.view_layer.update()
    r.parent = P; r.matrix_parent_inverse = P.matrix_world.inverted()
    for f, x in pts:
        P.location = (x, 0, R); P.rotation_euler = (0, x / R, 0)
        P.keyframe_insert("location", frame=f); P.keyframe_insert("rotation_euler", frame=f)
    return P, R

def qa_facing(root, frame):
    """dot(rig forward, velocity) at `frame`: must be > 0.95 for a character running forward."""
    s = bpy.context.scene
    s.frame_set(frame); p0 = root.matrix_world.translation.copy(); yaw = root.matrix_world.to_euler().z
    s.frame_set(frame + 1); v = root.matrix_world.translation - p0; v.z = 0
    if v.length < 1e-6:
        return None
    fa = root["facing"] + yaw
    return round(Vector((math.cos(fa), math.sin(fa), 0)).dot(v.normalized()), 3)

def qa_framing(objs, frame):
    """(camera, xmin, xmax, ymin, ymax) of the subject in 0-1 camera space; ymax-ymin = screen height fraction."""
    from bpy_extras.object_utils import world_to_camera_view
    s = bpy.context.scene; s.frame_set(frame); cam = s.camera
    dg = bpy.context.evaluated_depsgraph_get(); xs, ys = [], []
    for o in objs:
        if o.type != "MESH":
            continue
        ev = o.evaluated_get(dg)
        for c in ev.bound_box:
            v = world_to_camera_view(s, cam, ev.matrix_world @ Vector(c)); xs.append(v.x); ys.append(v.y)
    return cam.name, round(min(xs), 2), round(max(xs), 2), round(min(ys), 2), round(max(ys), 2)


def facade(path, x0, x1, y, floors=3, flip=False, seed=3):
    """Assemble a real building front from the Poly Haven modular_urban_apartments_facade kit
    (the kit file is a CATALOG of 3 m modules laid out side by side, not a building)."""
    rnd = random.Random(seed)
    root = prop(path); bpy.context.view_layer.update()
    by = {o.name: o for o in _descendants(root) if o.type == "MESH"}
    ctr = lambda o: (lambda lo, hi: (lo + hi) / 2)(*_world_bounds([o]))
    made = []
    def put(name, target):
        o = by[name]; c = ctr(o); n = o.copy(); n.data = o.data
        bpy.context.scene.collection.objects.link(n); n.parent = None
        M = Matrix.Translation(Vector(target)) @ (Matrix.Rotation(math.pi, 4, "Z") if flip else Matrix.Identity(4)) \
            @ Matrix.Translation(-c) @ o.matrix_world
        n.matrix_world = M; made.append(n)
    def module(wall, extra, target):
        put(wall, target)
        for e in extra:                       # keep each extra piece's original offset from its wall
            put(e, Vector(target) + (ctr(by[e]) - ctr(by[wall])))
    cols = int((x1 - x0) // 3)
    for i in range(cols):
        x = x0 + 1.5 + 3 * i
        if i % 4 == 2:
            module("wall_door_centered_small_01", ["door_centered_small_01"], (x, y, 1.5))
        else:
            module("wall_standard_standard_01", [], (x, y, 1.5))
        put("cornice_standard_standard_01", Vector((x, y, 1.5)) + (ctr(by["cornice_standard_standard_01"]) - ctr(by["wall_standard_standard_01"])))
        for k in range(1, floors + 1):
            v = rnd.choice(["large", "small", "double"])
            module(f"wall_window_centered_{v}_0{k}", [f"window_centered_{v}_0{k}"], (x, y, 1.5 + 3 * k))
    top = Vector((x0 + 1.5, y, 1.5 + 3 * floors))
    for i in range(cols):
        put("crown_standard_standard_01", Vector((x0 + 1.5 + 3 * i, y, 1.5 + 3 * floors)) + (ctr(by["crown_standard_standard_01"]) - ctr(by["wall_standard_standard_01"])))
    for o in _descendants(root):
        o.hide_render = True; o.hide_viewport = True
    return made


# ---------------------------------------------------------------- v3 additions
def sun(elev=20.0, azim=200.0, strength=4.0, color=(1.0, 0.82, 0.62), angle=3.0):
    """Key light. (elev, azim) = where the sun IS in the sky (azim 0 = +X, 90 = +Y). Low warm sun = long shadows + rim light."""
    e, a = math.radians(elev), math.radians(azim)
    d = Vector((math.cos(e) * math.cos(a), math.cos(e) * math.sin(a), math.sin(e)))
    ld = bpy.data.lights.new("sun", "SUN"); ld.energy = strength; ld.color = color; ld.angle = math.radians(angle)
    o = bpy.data.objects.new("sun", ld); bpy.context.scene.collection.objects.link(o)
    o.rotation_euler = Vector((0, 0, -1)).rotation_difference(-d).to_euler(); return o

def block(center, size, tex, tile=0.4):
    """Textured box (dead-end wall etc.). tex = ph_tex() dict."""
    bpy.ops.mesh.primitive_cube_add(size=1, location=center); o = bpy.context.object; o.scale = size
    bpy.ops.object.transform_apply(scale=True)   # object-space texture coords then equal metres
    m = bpy.data.materials.new("block"); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; b = n["Principled BSDF"]
    tc, mp = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (tile, tile, tile)
    l.new(tc.outputs["Object"], mp.inputs["Vector"])
    for k, cs, sock in (("diff", "sRGB", "Base Color"), ("rough", "Non-Color", "Roughness")):
        if k in tex:
            t = n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(tex[k]); t.image.colorspace_settings.name = cs
            t.projection = "BOX"; t.projection_blend = 0.25          # box-project: no stretching on the sides of a wall
            l.new(mp.outputs["Vector"], t.inputs["Vector"]); l.new(t.outputs["Color"], b.inputs[sock])
    o.data.materials.append(m); return o

def clone_prop(root):
    """Copy a prop hierarchy sharing mesh data + materials (cheap instances). Original should be hidden by the caller."""
    sc = bpy.context.scene; new_root = bpy.data.objects.new("clone", None); sc.collection.objects.link(new_root)
    new_root.matrix_basis = root.matrix_basis.copy()
    def rec(o, parent):
        n = o.copy(); n.hide_render = False; n.hide_viewport = False; sc.collection.objects.link(n); n.parent = parent; n.matrix_parent_inverse = o.matrix_parent_inverse.copy()
        for c in o.children: rec(c, n)
    for c in root.children: rec(c, new_root)
    return new_root

def hide_tree(root):
    for o in _descendants(root): o.hide_render = True; o.hide_viewport = True

def barrel_template(path, scale=1.0):
    """Lying-on-its-side barrel with its bounding-box centre at the origin. Returns (template_root, radius). Roll axis = Y."""
    r = prop(path, scale=scale); r.rotation_euler.x = math.pi / 2; bpy.context.view_layer.update()
    lo, hi = _world_bounds(_descendants(r)); R = (hi.z - lo.z) / 2; r.location -= (lo + hi) / 2; r.location.z += 0
    bpy.context.view_layer.update(); return r, R

def sim_roll(x0, xf, f0, v0=0.0, vmax=3.3, acc=5.0, dec=4.0, f_end=None, fps=24):
    """Per-frame x position of a rolling body: accelerates to vmax, brakes smoothly to stop exactly at xf. {frame: x}."""
    dt, x, v, f, out = 1.0 / fps, x0, v0, f0, {}
    while True:
        out[f] = x
        left = xf - x
        if left <= 1e-3 or (f_end and f >= f_end): break
        v = min(v + acc * dt, vmax, math.sqrt(2 * dec * max(left, 0.0)) + 0.05)
        x = min(x + v * dt, xf); f += 1
    out[f] = xf; return out

def roll_instance(template, R, x0, y, keys, frame_first=1, glow=None):
    """Instance a template barrel, roll along +X using keys {frame: x}. Before the first key it sits at x0 (static)."""
    s = bpy.context.scene; P = bpy.data.objects.new("roll", None); s.collection.objects.link(P)
    c = clone_prop(template); c.parent = P
    if glow is not None:   # emissive 'special' barrel
        m = bpy.data.materials.new("glow"); m.use_nodes = True; n = m.node_tree.nodes; b = n["Principled BSDF"]
        b.inputs["Base Color"].default_value = (0.01, 0.02, 0.012, 1); b.inputs["Metallic"].default_value = 0.6; b.inputs["Roughness"].default_value = 0.35
        b.inputs["Emission Color"].default_value = (*glow, 1); b.inputs["Emission Strength"].default_value = 0.45
        for o in _descendants(c):
            if o.type == "MESH": o.data = o.data.copy(); o.data.materials.clear(); o.data.materials.append(m)
    fs = sorted(keys); first = fs[0]
    if first > frame_first:
        P.location = (x0, y, R); P.rotation_euler = (0, x0 / R, 0); P.keyframe_insert("location", frame=frame_first); P.keyframe_insert("rotation_euler", frame=frame_first)
    for f in fs:
        x = keys[f]; P.location = (x, y, R); P.rotation_euler = (0, x / R, 0)
        P.keyframe_insert("location", frame=f); P.keyframe_insert("rotation_euler", frame=f)
    return P

def character_seq(path, segs, height=1.8):
    """Character with a SEQUENCE of actions. segs = [(action, start_frame, end_frame)]. Pops between actions: hide on a cut."""
    root = character(path, action=segs[0][0], height=height, total_frames=int(segs[-1][2]))
    arm = next(o for o in _descendants(root) if o.type == "ARMATURE")
    for t in list(arm.animation_data.nla_tracks): arm.animation_data.nla_tracks.remove(t)
    tr = arm.animation_data.nla_tracks.new()
    for name, a, b in segs:
        act = next(x for x in bpy.data.actions if name.lower() in x.name.lower()); a0, a1 = act.frame_range
        st = tr.strips.new(act.name, int(a), act); st.repeat = max((b - a) / max(a1 - a0, 1), 0.1)
    arm.animation_data.action = None; return root
````

### 7.2 Latest scene template (rubber-duck short; plan | stills | anim)
`short_ducks.py`

````python
"""Short: the 1992 bath-toy spill (Friendly Floatees). usage: short_ducks.py plan | stills <out> <w> <h> <spp> <frames..> | anim <out> <w> <h> <spp> [start end]
Timeline = 30 fps real frames; 60 fps comes from interpolation + 60 fps post effects (assemble60b.py). RULES v7: calm camera (no shake), demo shot = toys pour out and spread."""
import sys, os, json, math, re, random
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
FPS = 30; VO = "vo9"; LOOK_ID = "L4-sunset-gold"
T = {t["id"]: t for t in json.load(open(f"{VO}/timings.json"))}; WD = json.load(open(f"{VO}/words.json"))
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
def word(c, after=0.0, before=1e9, default=None):
    cands = tuple(norm(x) for x in (c if isinstance(c, (tuple, list)) else (c,)))
    for x in WD:
        if norm(x["w"]) in cands and after - 1e-6 <= x["s"] <= before: return x["s"]
    if default is not None: return default
    raise KeyError(c)
def fr(t): return int(round(t * FPS)) + 1
END_T = T["twist"]["end"] + 0.9; N = fr(END_T)
CUT = {"S1": 0.0, "S2": T["storm"]["start"] - 0.10, "S3": T["count"]["start"] - 0.10, "S4": T["alaska"]["start"] - 0.10,
       "S5": T["model"]["start"] - 0.10, "S6": T["predict"]["start"] - 0.10, "S7": T["twist"]["start"] - 0.10}
ORDER = list(CUT); SHOT = {}
for i, n in enumerate(ORDER):
    a = fr(CUT[n]); b = (fr(CUT[ORDER[i + 1]]) - 1) if i + 1 < len(ORDER) else N; SHOT[n] = (a, b)
# ---- key moments (seconds)
t_ducks = word("ducks", 0, T["hook"]["end"], T["hook"]["start"] + 0.4)
t_storm = word("storm", T["storm"]["start"] - 0.05, T["storm"]["end"], T["storm"]["start"] + 1.2)
t_year = word(("1992", "nineteen", "nineteenninetytwo", "ninetytwo"), T["storm"]["start"] - 0.05, T["storm"]["end"], T["storm"]["start"] + 0.2)
t_cont = word("container", T["storm"]["start"] - 0.05, T["storm"]["end"], T["storm"]["start"] + 2.4)
t_28 = word(("28800", "28", "twentyeight", "twentyeightthousand"), T["count"]["start"] - 0.05, T["count"]["end"], T["count"]["start"] + 0.1)
t_yellow = word("yellow", T["count"]["start"] - 0.05, T["count"]["end"], T["count"]["end"] - 1.0)
t_ten = word("ten", T["alaska"]["start"] - 0.05, T["alaska"]["end"], T["alaska"]["start"] + 0.1)
t_2000 = word(("2000", "2", "two"), T["alaska"]["start"] + 1.5, T["alaska"]["end"], T["alaska"]["end"] - 1.2)
t_sight = word("sightings", T["model"]["start"] - 0.05, T["model"]["end"], T["model"]["start"] + 1.6)
t_model = word("model", T["model"]["start"] + 1.0, T["model"]["end"] + 0.3, T["model"]["end"] - 0.7)
t_pred = word("predicted", T["predict"]["start"] - 0.05, T["predict"]["end"], T["predict"]["start"] + 0.3)
t_next = word("next", T["predict"]["start"] - 0.05, T["predict"]["end"] + 0.3, T["predict"]["end"] - 0.3)
t_hi = word("hawaii", T["twist"]["start"] - 0.05, T["twist"]["end"], T["twist"]["start"] + 1.8)
t_au = word("australia", T["twist"]["start"] - 0.05, T["twist"]["end"] + 0.3, T["twist"]["end"] - 0.6)
if sys.argv[1] == "plan":
    print("N", N, "dur", round(END_T, 2)); [print(n, a, b, round((b - a + 1) / FPS, 2), "s") for n, (a, b) in SHOT.items()]
    print("moments", {k: round(v, 2) for k, v in dict(ducks=t_ducks, storm=t_storm, year=t_year, cont=t_cont, n28=t_28, yellow=t_yellow, ten=t_ten, n2000=t_2000, sight=t_sight, model=t_model, pred=t_pred, nxt=t_next, hi=t_hi, au=t_au).items()})
    GL = [t_ducks, t_yellow, t_pred, t_hi]; NU = [t_year, t_28, t_ten, t_2000, t_model, t_hi, t_au]
    ZM = [[t_ducks, 0.18, 1.22], [t_cont, 0.16, 1.12], [t_28, 0.16, 1.14], [t_2000, 0.16, 1.10], [t_pred, 0.18, 1.12], [t_hi, 0.18, 1.14]]
    os.makedirs("out", exist_ok=True)
    json.dump({"order": ORDER, "shots": {n: list(SHOT[n]) for n in ORDER}, "glows": GL, "nums": NU, "zoom": ZM, "shake": [], "whip": ORDER[1:], "boom": T["twist"]["end"] + 0.05,
               "cuts": [SHOT[n][0] for n in ORDER]}, open("out/sb_meta.json", "w")); sys.exit()
import zshorts as z, bpy
from mathutils import Vector
mode, out = sys.argv[1], sys.argv[2]; W, H, SPP = (int(x) for x in sys.argv[3:6]); A = z.CACHE
LOOK = next(l for l in json.load(open("/home/claude/host/pipeline/looks.json")) if l["id"] == LOOK_ID)
ACC = tuple(LOOK["accent"]); NUMC = tuple(LOOK["number_color"]); YEL = (1.0, 0.72, 0.04)
s = z.reset(W, H, fps=FPS, samples=SPP); z.look(s, mblur=False)
s.cycles.denoising_quality = "FAST"; s.cycles.denoising_input_passes = "RGB"; s.render.use_persistent_data = True
SKY_ROT = float(os.environ.get("SKY_ROT", 300)); SKY_STR = LOOK["hdri_strength"]
z.sky(z.ph_hdri(LOOK["hdri"]), strength=SKY_STR, rot_deg=SKY_ROT)
SUN = LOOK["sun"]; sun = z.sun(elev=SUN["elev"], azim=float(os.environ.get("SUN_AZ", SUN.get("azim", 250))), strength=SUN["strength"], color=tuple(SUN["color"]), angle=2.5)
bg = s.world.node_tree.nodes["Background"].inputs["Strength"]
rnd = random.Random(9)
def K(sock, frame, val, prop="default_value"):
    setattr(sock, prop, val) if prop == "default_value" else None; sock.keyframe_insert(prop, frame=frame)
# ---------------- water (opaque dark teal, animated noise bump; calmer for open shots, rougher in the storm shot)
wm = bpy.data.materials.new("water"); wm.use_nodes = True; wn, wl = wm.node_tree.nodes, wm.node_tree.links; wb = wn["Principled BSDF"]
wb.inputs["Base Color"].default_value = (0.012, 0.10, 0.16, 1); wb.inputs["Roughness"].default_value = 0.05; wb.inputs["Metallic"].default_value = 0.0; wb.inputs["IOR"].default_value = 1.33
tc = wn.new("ShaderNodeTexCoord"); mp = wn.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1, 1, 1); wl.new(tc.outputs["Object"], mp.inputs["Vector"])
n1 = wn.new("ShaderNodeTexNoise"); n1.noise_dimensions = "4D"; n1.inputs["Scale"].default_value = 2.2; n1.inputs["Detail"].default_value = 3.0; n1.inputs["Roughness"].default_value = 0.5
n2 = wn.new("ShaderNodeTexNoise"); n2.noise_dimensions = "4D"; n2.inputs["Scale"].default_value = 14.0; n2.inputs["Detail"].default_value = 6.0; n2.inputs["Roughness"].default_value = 0.55
for nn in (n1, n2): wl.new(mp.outputs["Vector"], nn.inputs["Vector"])
mx = wn.new("ShaderNodeMath"); mx.operation = "ADD"; wl.new(n1.outputs["Fac"], mx.inputs[0]); wl.new(n2.outputs["Fac"], mx.inputs[1])
bump = wn.new("ShaderNodeBump"); bump.inputs["Distance"].default_value = 0.08; bump.inputs["Strength"].default_value = 0.45; wl.new(mx.outputs[0], bump.inputs["Height"]); wl.new(bump.outputs["Normal"], wb.inputs["Normal"])
K(n1.inputs["W"], 1, 0.0); K(n1.inputs["W"], N, 9.0); K(n2.inputs["W"], 1, 0.0); K(n2.inputs["W"], N, 14.0)
bpy.ops.mesh.primitive_plane_add(size=400); water = bpy.context.object; water.data.materials.append(wm); water.name = "water"
# ---------------- helpers
def mat(name, col, rough=0.35, metal=0.0, emit=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if emit: b.inputs["Emission Color"].default_value = (*emit[0], 1); b.inputs["Emission Strength"].default_value = emit[1]
    return m
def own_mats(root):
    ms = []
    for o in z._descendants(root):
        if o.type == "MESH":
            o.data = o.data.copy()
            for i, m in enumerate(o.data.materials):
                nm = m.copy(); o.data.materials[i] = nm; ms.append(nm)
    return ms
def glow_mats(ms, frames, color, peak=0.9):
    f0, f1, f2 = frames
    for m in ms:
        b = next((n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED"), None)
        if b is None: continue
        b.inputs["Emission Color"].default_value = (*color, 1)
        for f, v in ((f0 - 1, 0.0), (f0, 0.0), (f1, peak), (f1 + 6, peak * 0.7), (f2, 0.0)):
            b.inputs["Emission Strength"].default_value = v; b.inputs["Emission Strength"].keyframe_insert("default_value", frame=f)
def G(ms, t, hold=1.0, color=YEL, peak=0.9): glow_mats(ms, (fr(t), fr(t + 0.2), fr(t + hold)), color, peak)
def num(txt, loc, t_in, hold=1.6, size=0.3, color=NUMC, rotz=0.0, rotx=90.0):
    cu = bpy.data.curves.new("t_" + txt, "FONT"); cu.body = txt; cu.size = size; cu.extrude = 0.03; cu.align_x = "CENTER"; cu.bevel_depth = 0.01
    ob = bpy.data.objects.new("t_" + txt, cu); s.collection.objects.link(ob); ob.location = loc; ob.rotation_euler = (math.radians(rotx), 0, rotz)
    m = bpy.data.materials.new("m_" + txt); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = (*color, 1); em.inputs["Strength"].default_value = 1.1
    o = nt.nodes.new("ShaderNodeOutputMaterial"); nt.links.new(em.outputs[0], o.inputs[0]); cu.materials.append(m)
    f0 = fr(t_in)
    for f, k in ((f0 - 1, 0.001), (f0, 0.001), (f0 + 4, 1.25), (f0 + 7, 1.0), (fr(t_in + hold), 1.0), (fr(t_in + hold) + 3, 0.001)):
        ob.scale = (k, k, k); ob.keyframe_insert("scale", frame=f)
    ob.scale = (0.001,) * 3; return ob
def pop(ob, t_in, t_out, peak=1.0):          # scale pop in/out for any object
    f0, f1 = fr(t_in), fr(t_out)
    for f, k in ((f0 - 1, 0.001), (f0, 0.001), (f0 + 4, peak * 1.2), (f0 + 7, peak), (f1, peak), (f1 + 3, 0.001)):
        ob.scale = (k, k, k); ob.keyframe_insert("scale", frame=f)
# ---------------- duck template (real CC0 Poly Haven model); beak axis found by test frame -> DUCK_YAW0
tmpl = z.prop(z.ph_model("rubber_duck_toy")); bpy.context.view_layer.update(); z.hide_tree(tmpl)
DUCK_YAW0 = float(os.environ.get("DUCK_YAW0", 0.0))
def duck(x, y, zz=0.0, sc=1.0, yaw=0.0):
    r = z.clone_prop(tmpl); r.location = (x, y, zz); r.scale = (sc,) * 3; r.rotation_euler.z = yaw + math.radians(DUCK_YAW0); return r
# blue turtle (procedural, half-sunk), one shared mesh for all instances
def make_turtle_mesh():
    parts = []
    def add(kind, loc, scl):
        if kind == "sph": bpy.ops.mesh.primitive_uv_sphere_add(radius=1.0, segments=24, ring_count=14, location=loc)
        o = bpy.context.object; o.scale = scl; bpy.ops.object.transform_apply(scale=True); parts.append(o)
    add("sph", (0, 0, 0.04), (0.085, 0.105, 0.05)); add("sph", (0, 0.125, 0.045), (0.032, 0.040, 0.030))
    for sx in (-1, 1):
        add("sph", (sx * 0.088, 0.07, 0.02), (0.040, 0.022, 0.012)); add("sph", (sx * 0.075, -0.075, 0.02), (0.034, 0.020, 0.012))
    bpy.ops.object.select_all(action="DESELECT")
    for p in parts: p.select_set(True)
    bpy.context.view_layer.objects.active = parts[0]; bpy.ops.object.join(); o = bpy.context.object; o.data.materials.append(mat("turtle", (0.04, 0.22, 0.95), 0.28))
    try: o.data.polygons.foreach_set("use_smooth", [True] * len(o.data.polygons))
    except Exception: pass
    m = o.data; bpy.data.objects.remove(o, do_unlink=True); return m
TURTLE = make_turtle_mesh()
def turtle(x, y, zz=0.0, sc=1.0, yaw=0.0):
    o = bpy.data.objects.new("turtle", TURTLE); s.collection.objects.link(o); o.location = (x, y, zz); o.scale = (sc,) * 3; o.rotation_euler.z = yaw; return o
# ============ SET A (x=0..): open ocean. hero duck (S1), falling container (S2), spill (S3)
hero = duck(0.0, 0.0, 0.0, 1.0, math.radians(-25)); hm = own_mats(hero)
G(hm, t_ducks, 1.4, YEL, 0.9)
for f in range(1, SHOT["S2"][0] + 1, 3):         # bobbing hero
    ph = f * 0.22; hero.location.z = 0.012 * math.sin(ph); hero.rotation_euler.x = 0.05 * math.sin(ph + 0.8); hero.rotation_euler.y = 0.04 * math.sin(ph * 0.8 + 2.0)
    hero.keyframe_insert("location", frame=f); hero.keyframe_insert("rotation_euler", frame=f)
CT = z.ph_tex("container_side"); CL, CW, CH = 3.0, 0.60, 0.62                      # stylised container (toys are huge relative to a real one)
cont = bpy.data.objects.new("cont", None); s.collection.objects.link(cont)
def slab(c, sz, tile=0.9, parent=cont):
    o = z.block(c, sz, CT, tile); o.parent = parent; return o
slab((0, 0, -CH / 2 + 0.015), (CL, CW, 0.03)); slab((0, 0, CH / 2 - 0.015), (CL, CW, 0.03)); slab((0, CW / 2 - 0.015, 0), (CL, 0.03, CH)); slab((0, -CW / 2 + 0.015, 0), (CL, 0.03, CH)); slab((-CL / 2 + 0.015, 0, 0), (0.03, CW, CH))
DOORS = []
for sy in (1, -1):                                   # two doors hinged on the far corners, swing open to +X
    hinge = bpy.data.objects.new("hinge", None); s.collection.objects.link(hinge); hinge.parent = cont; hinge.location = (CL / 2, sy * CW / 2, 0)
    d = z.block((0, 0, 0), (0.03, CW / 2, CH), CT, 0.9); d.parent = hinge; d.location = (0, -sy * CW / 4, 0); DOORS.append((hinge, sy))
t_open = T["count"]["start"] - 0.05
for hinge, sy in DOORS:
    for f, a in ((fr(t_open) - 1, 0), (fr(t_open), 0), (fr(t_open) + 14, 100)):
        hinge.rotation_euler.z = math.radians(a) * sy; hinge.keyframe_insert("rotation_euler", frame=f)
a2, b2 = SHOT["S2"]; a3, b3 = SHOT["S3"]; f_hit = fr(t_cont + 0.55)
for f, k in ((a2 - 1, 1.0), (a2, 0.001)): hero.scale = (k,) * 3; hero.keyframe_insert("scale", frame=f)      # hero duck leaves frame before the container lands
# cargo ship deck at the left (static silhouette): hull + two stacked containers; the loose container slides off the edge
bpy.ops.mesh.primitive_cube_add(size=1, location=(-5.6, 0.0, 0.6)); hull = bpy.context.object; hull.scale = (8.4, 2.6, 1.8); hull.data.materials.append(mat("hull", (0.42, 0.05, 0.04), 0.55, 0.3))
for (cx_, cz_) in ((-6.4, 1.5 + CH / 2 + 0.01), (-6.4, 1.5 + CH * 1.5 + 0.02), (-4.0, 1.5 + CH / 2 + 0.01), (-9.4, 1.5 + CH / 2 + 0.01), (-9.4, 1.5 + CH * 1.5 + 0.02), (-6.4, 1.5 + CH * 2.5 + 0.03), (-4.0, 1.5 + CH * 1.5 + 0.02)): z.block((cx_, 0.0, cz_), (CL, CW, CH), CT, 0.9)
t_s0, t_edge, t_hit = t_cont - 1.4, t_cont - 0.30, t_cont + 0.55; Z0 = 1.5 + CH / 2 + 0.02; X0, XE = -2.9, -1.35
def cont_pose(t):
    if t < t_s0: return (X0, 0.0, Z0), (0, 0, 0)
    if t < t_edge:
        u = (t - t_s0) / (t_edge - t_s0); return (X0 + (XE - X0) * u * u, 0.0, Z0), (0, math.radians(14 * u * u), 0)
    if t < t_hit:
        u = (t - t_edge) / (t_hit - t_edge); return (XE + (0.0 - XE) * u, 0.0, Z0 + (0.10 - Z0) * u * u), (math.radians(12 * u), math.radians(14 + 10 * u), math.radians(-6 * u))
    return None
for f in range(1, N + 1, 2):                          # container: static on the deck, slides, falls, then floats and rocks
    t = (f - 1) / FPS; pose = cont_pose(t) if f < a3 + 200 else None
    if f < a2 - 2: cont.location = (X0, 0.0, Z0 + 20.0); cont.rotation_euler = (0, 0, 0)       # off-screen until the S2 cut
    elif pose is not None: cont.location, cont.rotation_euler = pose
    else:
        k = (f - f_hit) * 0.20; dec = math.exp(-(f - f_hit) / 70.0)
        cont.location = (0.0, 0.0, 0.10 - 0.04 * dec * math.sin(k * 1.3) - 0.03 * (1 - dec)); cont.rotation_euler = (math.radians(9 + 4 * dec * math.sin(k)), math.radians(3 * math.sin(k * 0.7 + 1)), math.radians(-6))
    cont.keyframe_insert("location", frame=f); cont.keyframe_insert("rotation_euler", frame=f)
# impact: ripple rings + spray
rings_m = mat("ring", (0.9, 0.95, 1.0), 0.3, emit=((0.9, 0.95, 1.0), 0.5))
for j in range(3):
    bpy.ops.mesh.primitive_torus_add(major_radius=1.0, minor_radius=0.025, major_segments=64, minor_segments=8, location=(0, 0, 0.01)); rg = bpy.context.object; rg.data.materials.append(rings_m)
    t0 = f_hit + 3 * j
    for f, k in ((t0 - 1, 0.001), (t0, 0.2), (t0 + 36, 3.4 + 0.5 * j), (t0 + 44, 0.001)): rg.scale = (k, k, k); rg.keyframe_insert("scale", frame=f)
spray_m = mat("spray", (0.95, 0.97, 1.0), 0.25)
for j in range(70):
    a = rnd.uniform(0, 2 * math.pi); r0 = rnd.uniform(0.2, 0.7); v = rnd.uniform(1.4, 3.0); vz = rnd.uniform(2.0, 4.6); rad = rnd.uniform(0.012, 0.03)
    bpy.ops.mesh.primitive_uv_sphere_add(radius=rad, segments=10, ring_count=6, location=(0, 0, 0)); sp = bpy.context.object; sp.data.materials.append(spray_m)
    for k in range(0, 26, 2):
        tt = k / FPS; x = (r0 + v * tt * 0.5) * math.cos(a); y = (r0 + v * tt * 0.5) * math.sin(a); zz = 0.05 + vz * tt - 4.9 * tt * tt
        sp.location = (x, y, max(zz, 0.0)); sc = 1.0 if zz > -0.02 else 0.001; sp.scale = (sc,) * 3
        sp.keyframe_insert("location", frame=f_hit + k); sp.keyframe_insert("scale", frame=f_hit + k)
    sp.scale = (0.001,) * 3; sp.keyframe_insert("scale", frame=f_hit - 1); sp.keyframe_insert("scale", frame=f_hit + 28)
# toys pour out of the open doors (DEMO SHOT): staggered release, fan out, drift on the current, bob
TOYS = []
def toy_track(obj, t_rel, spawn, ang, spd, drift, f_last, yaw0, base_z=0.0):
    f_rel = fr(t_rel)
    ex = CL / 2 + 0.05; sx0, sy0 = spawn
    for f in range(1, f_last + 1, 2):
        if f <= f_rel:
            x, y, zz, sc = sx0, sy0, 0.0, 1.0 if f >= a3 - 3 else 0.001
            if f < a3 - 3: obj.scale = (0.001,) * 3
            else: obj.scale = (1.0,) * 3
        else:
            tau = (f - f_rel) / FPS; k = 1.3
            run = spd * (1 - math.exp(-k * tau)) / k
            x = sx0 + run * math.cos(ang) + drift[0] * tau; y = sy0 + run * math.sin(ang) + drift[1] * tau
            zz = base_z + 0.012 * math.sin(f * 0.21 + yaw0) + (0.09 * math.sin(min(tau, 0.45) / 0.45 * math.pi) if tau < 0.45 else 0.0)
            obj.scale = (1.0,) * 3
        obj.location = (x, y, zz); obj.rotation_euler.x = 0.05 * math.sin(f * 0.19 + yaw0); obj.rotation_euler.z = yaw0 + (f - f_rel) * 0.012 * (1 if yaw0 > 0 else -1) * (1 if f > f_rel else 0)
        obj.keyframe_insert("location", frame=f); obj.keyframe_insert("rotation_euler", frame=f); obj.keyframe_insert("scale", frame=f)
NT = 170
for i in range(NT):
    t_rel = t_open + 0.20 + rnd.uniform(0, 1.9); ang = rnd.uniform(-0.75, 0.75) + (0.15 if i % 2 else -0.15); spd = rnd.uniform(0.9, 3.4)
    spawn = (rnd.uniform(1.15, 1.7), rnd.uniform(-0.22, 0.22)); yaw0 = rnd.uniform(-3.1, 3.1)
    if i % 4 == 3: o = turtle(0, 0, 0, 1.0, yaw0)
    else: o = duck(0, 0, 0, 1.0, yaw0)
    toy_track(o, t_rel, spawn, ang, spd, (0.14, rnd.uniform(-0.03, 0.05)), b3 + 40, yaw0); TOYS.append(o)
# storm lighting for S2 only (dimmer, rougher water), back to golden light at the S3 cut
K(bg, 1, SKY_STR); K(bg, a2 - 1, SKY_STR); K(bg, a2 + 3, SKY_STR * 0.30); K(bg, a3 - 2, SKY_STR * 0.30); K(bg, a3 + 6, SKY_STR)
sd = sun.data; sd.keyframe_insert("energy", frame=1)
for f, v in ((a2 - 1, SUN["strength"]), (a2 + 3, SUN["strength"] * 0.25), (a3 - 2, SUN["strength"] * 0.25), (a3 + 6, SUN["strength"])): sd.energy = v; sd.keyframe_insert("energy", frame=f)
for f, v in ((a2 - 1, 0.45), (a2 + 3, 1.0), (a3 - 2, 1.0), (a3 + 6, 0.45)): bump.inputs["Strength"].default_value = v; bump.inputs["Strength"].keyframe_insert("default_value", frame=f)
num("1992", (0.0, -0.9, 1.15), t_year, hold=2.0, size=0.42, color=NUMC)
num("28,800", (2.2, 0.0, 1.15), t_28, hold=2.4, size=0.80, color=NUMC)
# ============ SET B (x=60): beach for S4 (arrival) and S7 (years later)
BX, BY0, SLOPE = 60.0, 2.0, 0.07
gnd = z.ground(z.ph_tex("damp_beach_sand"), size=70, tile=55); gnd.location = (BX, BY0, 0.0); gnd.rotation_euler.x = math.atan(SLOPE)
_gm = gnd.data.materials[0].node_tree; _gb = next(n for n in _gm.nodes if n.type == "BSDF_PRINCIPLED")
_lk = next(l for l in _gm.links if l.to_socket == _gb.inputs["Base Color"]); _bc = _gm.nodes.new("ShaderNodeBrightContrast"); _bc.inputs["Bright"].default_value = 0.12; _bc.inputs["Contrast"].default_value = 0.25
_tn = _gm.nodes.new("ShaderNodeMixRGB"); _tn.blend_type = "MULTIPLY"; _tn.inputs["Fac"].default_value = 1.0; _tn.inputs["Color2"].default_value = (1.05, 0.80, 0.55, 1)
_gm.links.new(_lk.from_socket, _bc.inputs["Color"]); _gm.links.new(_bc.outputs["Color"], _tn.inputs["Color1"]); _gm.links.new(_tn.outputs["Color"], _gb.inputs["Base Color"])
a4, b4 = SHOT["S4"]; a7, b7 = SHOT["S7"]
def beach_z(y): return max(SLOPE * (y - BY0), 0.0)
arrivers = []
for i in range(34):                                   # S4: toys wash in towards the sand and rest (staggered)
    x = BX + rnd.uniform(-1.8, 1.8); y_start = BY0 - rnd.uniform(0.5, 2.6); y_rest = BY0 + rnd.uniform(0.15, 1.6) + (0.0 if i % 3 else -0.5); yaw = rnd.uniform(-3.1, 3.1)
    o = turtle(x, y_start, 0, 1.0, yaw) if i % 5 == 4 else duck(x, y_start, 0, 1.0, yaw); t_arr = CUT["S4"] + rnd.uniform(-1.2, 2.4)
    for f in range(1, N + 1, 2):
        if f < a4 - 3 or f > b4 + 4: o.location = (x, y_start, -2.0); o.scale = (0.001,) * 3
        else:
            u = min(max((f / FPS - t_arr) / 2.6, 0), 1); e = u * u * (3 - u * 2) if u < 1 else 1.0; y = y_start + (y_rest - y_start) * e
            o.location = (x + 0.05 * math.sin(f * 0.17 + i), y, max(0.012 * math.sin(f * 0.23 + i) * (1 - e), 0) + beach_z(y)); o.scale = (1.0,) * 3
            o.rotation_euler.z = yaw + 0.25 * math.sin(f * 0.07 + i); o.rotation_euler.x = 0.06 * math.sin(f * 0.19 + i) * (1 - e) + (math.atan(SLOPE) * e)
        o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f); o.keyframe_insert("scale", frame=f)
    arrivers.append(o)
num("10 MONTHS", (BX, BY0 + 2.6, 0.62), t_ten, hold=1.7, size=0.50, color=NUMC)
num("2,000 MILES", (BX, BY0 + 2.6, 0.62), t_2000, hold=1.9, size=0.42, color=NUMC)
hero7 = duck(BX + 0.05, BY0 + 0.55, beach_z(BY0 + 0.55), 1.0, math.radians(25)); h7m = own_mats(hero7); hero7.rotation_euler.x = math.atan(SLOPE)
for m in h7m:                                         # years in the sun: pale, bleached duck (true detail, IFLScience + Amusing Planet)
    nt_ = m.node_tree; b = next((n for n in nt_.nodes if n.type == "BSDF_PRINCIPLED"), None)
    if b is None: continue
    lk_ = next((l for l in nt_.links if l.to_socket == b.inputs["Base Color"]), None); mixn = nt_.nodes.new("ShaderNodeMixRGB"); mixn.blend_type = "MIX"; mixn.inputs["Fac"].default_value = 0.62
    mixn.inputs["Color2"].default_value = (0.93, 0.91, 0.78, 1)
    if lk_: nt_.links.new(lk_.from_socket, mixn.inputs["Color1"])
    else: mixn.inputs["Color1"].default_value = b.inputs["Base Color"].default_value
    nt_.links.new(mixn.outputs["Color"], b.inputs["Base Color"])
hero7.scale = (0.001,) * 3
for f, k in ((a7 - 2, 0.001), (a7, 1.0)): hero7.scale = (k,) * 3; hero7.keyframe_insert("scale", frame=f)
num("HAWAII", (BX - 0.67, BY0 + 1.51, 0.60), t_hi, hold=t_au - t_hi - 0.03, size=0.22, color=NUMC, rotz=0.6435)
num("AUSTRALIA", (BX - 0.67, BY0 + 1.51, 0.60), t_au, hold=1.9, size=0.14, color=ACC, rotz=0.6435)
# ============ SET C (x=120): current-model chart for S5 / S6
CX, CZ = 120.0, 0.35
bpy.ops.mesh.primitive_plane_add(size=26, location=(CX, 0, CZ)); board = bpy.context.object
bm = bpy.data.materials.new("board"); bm.use_nodes = True; bnn, bll = bm.node_tree.nodes, bm.node_tree.links; bbs = bnn["Principled BSDF"]; bbs.inputs["Roughness"].default_value = 0.4
ck = bnn.new("ShaderNodeTexChecker"); ck.inputs["Color1"].default_value = (0.010, 0.030, 0.075, 1); ck.inputs["Color2"].default_value = (0.016, 0.042, 0.095, 1); ck.inputs["Scale"].default_value = 26
bll.new(ck.outputs["Color"], bbs.inputs["Base Color"]); board.data.materials.append(bm)
line_m = mat("flow", ACC, 0.4, emit=(ACC, 2.2))
for j, (ax, ay, rot) in enumerate(((1.0, 1.7, 0), (1.5, 2.5, 0), (2.0, 3.2, 0), (1.25, 2.1, 25), (1.8, 2.9, -20))):
    bpy.ops.curve.primitive_bezier_circle_add(radius=1.0, location=(CX, 0.0, CZ + 0.02)); cu = bpy.context.object; cu.scale = (ax, ay, 1); cu.rotation_euler.z = math.radians(rot)
    cu.data.bevel_depth = 0.014; cu.data.use_fill_caps = False; cu.data.materials.append(line_m); cu.data.bevel_factor_start = 0.0
    f0 = fr(CUT["S5"]) + 3 * j
    for f, v in ((f0 - 1, 0.0), (f0 + 30, 1.0)): cu.data.bevel_factor_end = v; cu.data.keyframe_insert("bevel_factor_end", frame=f)
coast_m = mat("coast", (0.85, 0.70, 0.42), 0.8)
bpy.ops.mesh.primitive_cube_add(size=1, location=(CX, 3.55, CZ + 0.02)); coast = bpy.context.object; coast.scale = (6.0, 0.35, 0.04); coast.data.materials.append(coast_m)
pin_m = mat("pin", (1.0, 0.45, 0.05), 0.3, emit=((1.0, 0.45, 0.05), 1.2))
for j in range(12):
    bpy.ops.mesh.primitive_uv_sphere_add(radius=0.13, segments=16, ring_count=10, location=(CX - 1.6 + j * 0.30 + rnd.uniform(-0.05, 0.05), 3.2 + rnd.uniform(-0.1, 0.1), CZ + 0.10)); pn = bpy.context.object; pn.data.materials.append(pin_m)
    pop(pn, t_sight + 0.07 * j, T["model"]["end"] + 0.2)
def ellipse_pos(a, b, ph, rot=0.0): x = a * math.cos(ph); y = b * math.sin(ph); return (CX + x * math.cos(rot) - y * math.sin(rot), x * math.sin(rot) + y * math.cos(rot))
for i in range(12):                                   # toys circling the gyre
    a_, b_ = (1.0, 1.7) if i % 2 else (1.5, 2.5); o = duck(0, 0, CZ, 1.5, 0.0) if i % 3 else turtle(0, 0, CZ, 1.8, 0.0); ph0 = i * 2 * math.pi / 12
    for f in range(1, N + 1, 2):
        vis = a4 <= f <= b7 and f >= SHOT["S5"][0] - 2 and f <= SHOT["S6"][1]
        ph = ph0 + f * 0.035 * (1 if i % 2 else 0.7); x, y = ellipse_pos(a_, b_, ph); o.location = (x, y, CZ if vis else -3.0); o.scale = ((1.5 if i % 3 else 1.8) if vis else 0.001,) * 3
        o.rotation_euler.z = ph + math.pi; o.keyframe_insert("location", frame=f); o.keyframe_insert("rotation_euler", frame=f); o.keyframe_insert("scale", frame=f)
ring_m = mat("target", (1.0, 0.45, 0.05), 0.3, emit=((1.0, 0.45, 0.05), 2.4))
bpy.ops.mesh.primitive_torus_add(major_radius=0.45, minor_radius=0.025, major_segments=64, minor_segments=8, location=(CX + 0.9, 3.0, CZ + 0.06)); tgt = bpy.context.object; tgt.data.materials.append(ring_m)
for f, k in ((fr(t_pred) - 1, 0.001), (fr(t_pred), 0.001), (fr(t_pred) + 5, 1.6), (fr(t_pred) + 10, 1.0), (fr(t_pred) + 16, 1.25), (fr(t_pred) + 22, 1.0), (SHOT["S6"][1] + 1, 1.0), (SHOT["S6"][1] + 4, 0.001)):
    tgt.scale = (k,) * 3; tgt.keyframe_insert("scale", frame=f)
land = duck(CX + 0.9, 3.0, CZ + 0.02, 1.6, math.radians(180)); land.scale = (0.001,) * 3
t_land = t_next - 0.2
for f, k in ((fr(t_land) - 1, 0.001), (fr(t_land), 1.6), (SHOT["S6"][1] + 1, 1.6), (SHOT["S6"][1] + 3, 0.001)): land.scale = (k,) * 3; land.keyframe_insert("scale", frame=f)
for f, y in ((fr(t_land) - 1, 1.9), (fr(t_land) + 8, 3.0)): land.location = (CX + 0.9, y, CZ + 0.02); land.keyframe_insert("location", frame=f)
num("PREDICTED", (CX, 1.3, CZ + 0.6), t_pred, hold=2.0, size=0.30, color=(1.0, 0.45, 0.05), rotx=62.0)
num("OCEAN MODEL", (CX, -1.6, CZ + 0.6), t_model, hold=1.9, size=0.30, color=NUMC, rotx=62.0)
# ================= cameras (one per shot, bound by markers). NO shake (shake=0).
def ease(t): return t * t * (3 - 2 * t)
def lerp(p, q, t): return [p[i] + (q[i] - p[i]) * t for i in range(3)]
def cam_shot(name, posf, aimf, lens=30, fstop=3.2):
    a, b = SHOT[name]; cd = bpy.data.cameras.new(name); cd.lens = lens; cd.dof.use_dof = True; cd.dof.aperture_fstop = fstop
    cam = bpy.data.objects.new(name, cd); s.collection.objects.link(cam); aim = bpy.data.objects.new(name + "_aim", None); s.collection.objects.link(aim); cd.dof.focus_object = aim
    c = cam.constraints.new("TRACK_TO"); c.target = aim; c.track_axis, c.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"
    for f in range(a, b + 1):
        u = (f - a) / max(b - a, 1); cam.location = Vector(posf(u, f)); cam.keyframe_insert("location", frame=f); aim.location = aimf(u, f); aim.keyframe_insert("location", frame=f)
    m = s.timeline_markers.new(name, frame=a); m.camera = cam
    if s.camera is None: s.camera = cam
mv = lambda p, q, k=1.0: (lambda u, f: lerp(p, q, ease(min(u * k, 1))))
cam_shot("S1", mv((-0.50, -0.95, 0.11), (-0.30, -0.78, 0.20)), mv((0.0, 0.0, 0.13), (0.0, 0.0, 0.18)), lens=40, fstop=2.8)                      # low-hero rise
cam_shot("S2", mv((-2.6, -8.2, 1.6), (-1.4, -7.4, 1.5)), mv((-2.2, 0.0, 1.4), (-0.3, 0.0, 0.5), 0.9), lens=26, fstop=9.0)
cam_shot("S3", mv((0.5, -5.4, 1.0), (1.5, -4.8, 1.3)), mv((2.1, 0.4, 0.12), (2.6, 0.6, 0.10)), lens=26, fstop=9.0)
cam_shot("S4", mv((BX - 0.4, BY0 - 4.8, 0.46), (BX + 0.3, BY0 - 4.0, 0.38)), mv((BX, BY0 + 0.6, 0.10), (BX, BY0 + 1.0, 0.12)), lens=34, fstop=7.0)
cam_shot("S5", mv((CX, -2.2, 10.0), (CX, -1.4, 9.0)), mv((CX, 0.4, CZ), (CX, 0.6, CZ)), lens=34, fstop=11.0)
cam_shot("S6", mv((CX, -1.4, 9.0), (CX, 0.4, 8.0)), mv((CX, 0.6, CZ), (CX + 0.5, 2.2, CZ)), lens=34, fstop=11.0)
cam_shot("S7", mv((BX + 0.85, BY0 - 0.5, 0.10), (BX + 0.45, BY0 - 0.15, 0.22)), mv((BX + 0.05, BY0 + 0.55, 0.16), (BX + 0.05, BY0 + 0.55, 0.20)), lens=40, fstop=6.0)
s.frame_start, s.frame_end = 1, N
if mode == "stills":
    os.makedirs(out, exist_ok=True)
    for f in (int(x) for x in sys.argv[6:]):
        s.frame_set(f); s.render.filepath = f"{out}/s_{f:04d}.png"; bpy.ops.render.render(write_still=True)
else:
    a = int(sys.argv[6]) if len(sys.argv) > 6 else 1; b = int(sys.argv[7]) if len(sys.argv) > 7 else N
    os.makedirs(out, exist_ok=True); s.render.use_overwrite = False; z.render(out, start=a, end=b, step=1, prefix="f_")
````

### 7.3 Voice: Chatterbox TTS + mastering + word timings
`cb_vo.py`

````python
"""usage: cb_vo.py <outdir> [exaggeration] [cfg_weight] [temperature] [seed]
Chatterbox narration, v2 (fixes found in the audit of the v1 script and the ChatGPT "Ashen" copy of it).

Reads <outdir>/lines.json [{id,text,gap, optional: say, exaggeration, cfg, temperature}] and writes
  vo_raw.wav        un-mastered timeline (24 kHz)
  vo.wav            mastered 48 kHz, two-pass loudnorm to -16 LUFS / -1.5 dBTP (v1 was single-pass, drifted +-0.4 LU)
  timings.json      per line start/end/attempts/wer/rate
  words.json        word timings matched to the SCRIPT words (per-line Whisper + reconcile, via align_words.py; CB_WORDS=0 to skip)
  voice_report.json what happened to every take, so a bad voice is never a mystery

What v2 adds over v1
  1. Whisper decode through ffmpeg/numpy. v1 let faster-whisper decode with PyAV, and av==19 + faster-whisper==1.2.1 (the pinned pair)
     crashes with "open() got an unexpected keyword argument 'metadata_errors'" AFTER 8 minutes of synthesis.
  2. Every take is checked: transcript vs script (word error rate, numbers normalised), speech rate, hallucinated tail.
     A bad take is re-generated with a new seed (CB_TRIES, default 3); the best take wins. v1 shipped whatever came out.
  3. Even pacing: each line is time-stretched (pitch preserved) toward the median speech rate, clamped to 0.93x-1.12x.
     v1 lines ranged from 2.4 to 3.7 words/s, which the ear hears as the narrator speeding up and slowing down.
  4. Energy-based trimming relative to each take's own peak (v1 used a fixed absolute threshold that clipped soft endings),
     raised-cosine fades, per-take peak normalisation before the mix (no clipping into the compressor).
  5. Optional: say (respelling for TTS only, captions keep text), pronunciations.json {word: respelling},
     CB_REF=<wav> reference voice, per-line exaggeration/cfg/temperature overrides, CB_PRESET=calm|hype.
Env: CB_TRIES=3 CB_VERIFY=1 CB_WPS=<target words/s or 0 to disable> CB_WORDS=1 CB_REF= CB_PRESET=calm CB_GAP_SCALE=1.0 CB_MAX_WER=0.20
Test hook: CB_FAKE_DIR=<dir with <id>.<attempt>.wav> replaces the model (used by the tests, never needed in production)."""
import os, sys, json, re, subprocess, difflib
os.environ.setdefault("TQDM_DISABLE", "1")
import numpy as np, soundfile as sf

PRESETS = {"calm": (0.35, 0.5, 0.7), "hype": (0.60, 0.35, 0.8)}   # exaggeration, cfg_weight, temperature
out = sys.argv[1]; preset = PRESETS.get(os.environ.get("CB_PRESET", "calm"), PRESETS["calm"])
ex = float(sys.argv[2]) if len(sys.argv) > 2 else preset[0]; cfg = float(sys.argv[3]) if len(sys.argv) > 3 else preset[1]
tp = float(sys.argv[4]) if len(sys.argv) > 4 else preset[2]; seed = int(sys.argv[5]) if len(sys.argv) > 5 else 7
TRIES = max(1, int(os.environ.get("CB_TRIES", 3))); VERIFY = os.environ.get("CB_VERIFY", "1") == "1"; MAXWER = float(os.environ.get("CB_MAX_WER", 0.20))
WPS = float(os.environ.get("CB_WPS", -1)); GAP_SCALE = float(os.environ.get("CB_GAP_SCALE", 1.0)); REF = os.environ.get("CB_REF") or None
lines = json.load(open(os.path.join(out, "lines.json")))
pron_p = os.path.join(out, "pronunciations.json"); PRON = json.load(open(pron_p)) if os.path.isfile(pron_p) else {}
FAKE = os.environ.get("CB_FAKE_DIR")
SR = 24000
if not FAKE:
    import torch
    from chatterbox.tts import ChatterboxTTS
    model = ChatterboxTTS.from_pretrained(device="cpu"); SR = model.sr

# ---------------------------------------------------------------- helpers
def ffmpeg_f32(arr, sr, filt):
    """run a float32 mono array through an ffmpeg filter and return float32 (pitch-preserving atempo etc.)."""
    r = subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(sr), "-ac", "1", "-i", "-", "-af", filt, "-f", "f32le", "-ar", str(sr), "-ac", "1", "-"],
                       input=arr.astype(np.float32).tobytes(), capture_output=True, check=True)
    return np.frombuffer(r.stdout, dtype=np.float32).copy()
def to16k(arr, sr):
    from scipy.signal import resample_poly
    from math import gcd
    g = gcd(16000, sr); return resample_poly(arr, 16000 // g, sr // g).astype(np.float32)
_wm = None
def whisper():
    global _wm
    if _wm is None:
        from faster_whisper import WhisperModel
        _wm = WhisperModel("base.en", device="cpu", compute_type="int8")
    return _wm
def transcribe(arr16, words=True):
    segs, _ = whisper().transcribe(arr16, word_timestamps=words, language="en", beam_size=5, condition_on_previous_text=False)   # numpy in: PyAV is never involved
    return [w for sg in segs for w in sg.words]
NUMW = set("zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen twenty thirty forty fifty sixty seventy eighty ninety hundred thousand million billion percent oh".split())
def norm_tokens(text):
    t = text.lower().replace("-", " ").replace("%", " percent ")
    toks = re.sub(r"[^a-z0-9 ]", " ", t).split(); res = []
    for w in toks:
        n = "NUM" if (w in NUMW or any(c.isdigit() for c in w)) else w
        if n == "NUM" and res and res[-1] == "NUM": continue
        res.append(n)
    return res
def wer(ref, hyp):
    a, b = norm_tokens(ref), norm_tokens(hyp)
    if not a: return 0.0
    d = list(range(len(b) + 1))
    for i in range(1, len(a) + 1):
        prev, d[0] = d[0], i
        for j in range(1, len(b) + 1):
            cur = min(d[j] + 1, d[j - 1] + 1, prev + (a[i - 1] != b[j - 1])); prev, d[j] = d[j], cur
    return d[len(b)] / len(a)
def trim_energy(w, floor_db=-45.0, lead_s=0.03, tail_s=0.10, hop=0.005):
    """trim to the first/last 5 ms frame within floor_db of this take's own peak; keep a little lead/tail for breath and consonant releases."""
    h = max(1, int(hop * SR)); n = len(w) // h
    if n == 0: return w
    e = np.sqrt(np.mean(w[:n * h].reshape(n, h) ** 2, axis=1) + 1e-12); peak = e.max()
    idx = np.where(e > peak * 10 ** (floor_db / 20))[0]
    if len(idx) == 0: return w
    a = max(int(idx[0] * h - lead_s * SR), 0); b = min(int((idx[-1] + 1) * h + tail_s * SR), len(w)); return w[a:b]
def fade(w, fi_s=0.012, fo_s=0.045):
    fi, fo = int(fi_s * SR), int(fo_s * SR)
    if len(w) > fi + fo:
        w[:fi] *= 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, fi)); w[-fo:] *= 0.5 + 0.5 * np.cos(np.linspace(0, np.pi, fo))
    return w
def tts_text(L):
    t = L.get("say") or L["text"]
    for k, v in PRON.items(): t = re.sub(rf"\b{re.escape(k)}\b", v, t)
    return t
def synth(L, attempt):
    if FAKE:
        p = os.path.join(FAKE, f"{L['id']}.{attempt}.wav")
        if not os.path.isfile(p): p = os.path.join(FAKE, f"{L['id']}.0.wav")
        a, s = sf.read(p, dtype="float32"); assert s == SR, "fake take must be 24 kHz"; return a if a.ndim == 1 else a[:, 0]
    import torch
    torch.manual_seed(seed + attempt * 101)
    kw = dict(exaggeration=L.get("exaggeration", ex), cfg_weight=L.get("cfg", cfg), temperature=L.get("temperature", tp))
    if REF: kw["audio_prompt_path"] = REF
    return model.generate(tts_text(L), **kw).squeeze().numpy().astype(np.float32)

# ---------------------------------------------------------------- take every line (with checks)
takes, report = [], []
for L in lines:
    nwords = len(L["text"].split()); best = None; log = []
    for att in range(TRIES):
        w = synth(L, att); w = w / max(float(np.abs(w).max()), 1e-6) * 0.7                      # per-take peak normalise (-3 dBFS)
        w = trim_energy(w); d = len(w) / SR; rate = nwords / d; wr = 0.0; tail_cut = False; why = []
        if VERIFY:
            ws = transcribe(to16k(w, SR)); hyp = " ".join(x.word for x in ws); wr = wer(L["text"], hyp)
            if ws and d - ws[-1].end > 0.45: w = w[: int((ws[-1].end + 0.25) * SR)]; d = len(w) / SR; rate = nwords / d; tail_cut = True   # hallucinated tail
            if wr > MAXWER: why.append(f"wer {wr:.2f}")
        if not 1.6 <= rate <= 5.0: why.append(f"rate {rate:.2f} w/s")
        log.append({"attempt": att, "wer": round(wr, 3), "dur": round(d, 2), "rate": round(rate, 2), "tail_cut": tail_cut, "rejected": why})
        score = wr + (0.5 if why else 0.0)
        if best is None or score < best[0]: best = (score, w, wr)
        if not why: best = (score, w, wr); break
    takes.append(best[1]); report.append({"id": L["id"], "text": L["text"], "attempts": log, "chosen_wer": round(best[2], 3)})

# ---------------------------------------------------------------- even pacing: stretch each line toward the median rate
rates = [len(L["text"].split()) / (len(w) / SR) for L, w in zip(lines, takes)]
target = WPS if WPS > 0 else float(np.median(rates))
for i, (L, w) in enumerate(zip(lines, takes)):
    if WPS == 0: break
    f = float(np.clip(target / rates[i], 0.93, 1.12))
    if abs(f - 1) > 0.02: takes[i] = fade(ffmpeg_f32(w, SR, f"atempo={f:.4f}")); report[i]["tempo"] = round(f, 3)

# ---------------------------------------------------------------- timeline
t, tracks, timings = 0.4, [], []
for L, w, r in zip(lines, takes, report):
    w = fade(w.copy()); d = len(w) / SR
    timings.append({"id": L["id"], "text": L["text"], "start": round(t, 3), "end": round(t + d, 3), "attempts": len(r["attempts"]), "wer": r["chosen_wer"], "rate": round(len(L["text"].split()) / d, 2)})
    tracks.append((t, w)); print("LINE", L["id"], round(d, 2), "attempts", len(r["attempts"]), "wer", r["chosen_wer"], flush=True); t += d + L["gap"] * GAP_SCALE
buf = np.zeros(int((t + 0.8) * SR), dtype=np.float32)
for s, w in tracks: a = int(s * SR); buf[a:a + len(w)] += w
sf.write(os.path.join(out, "vo_raw.wav"), buf, SR)

# ---------------------------------------------------------------- master: EQ + compression, then TWO-PASS loudnorm (linear) to -16 LUFS / -1.5 dBTP
chain = "highpass=f=80,equalizer=f=250:width_type=q:w=1:g=-1.5,acompressor=threshold=-21dB:ratio=3:attack=4:release=70:makeup=4,equalizer=f=3200:width_type=q:w=1:g=2.5,lowpass=f=11000"
pre = os.path.join(out, "vo_pre.wav")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(out, "vo_raw.wav"), "-af", chain, "-ar", "48000", pre], check=True)
p1 = subprocess.run(["ffmpeg", "-nostats", "-i", pre, "-af", "loudnorm=I=-16:TP=-1.5:LRA=7:print_format=json", "-f", "null", "-"], capture_output=True, text=True, check=True).stderr
m = json.loads(p1[p1.rindex("{"): p1.rindex("}") + 1])
ln = (f"loudnorm=I=-16:TP=-1.5:LRA=7:measured_I={m['input_i']}:measured_TP={m['input_tp']}:measured_LRA={m['input_lra']}:measured_thresh={m['input_thresh']}:offset={m['target_offset']}:linear=true")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", pre, "-af", ln, "-ar", "48000", os.path.join(out, "vo.wav")], check=True); os.remove(pre)
json.dump(timings, open(os.path.join(out, "timings.json"), "w"), indent=1)

# ---------------------------------------------------------------- word timings: per-line Whisper (script line as prompt) reconciled to the SCRIPT tokens
nwords = 0
if os.environ.get("CB_WORDS", "1") == "1":
    here = os.path.dirname(os.path.abspath(__file__))
    r = subprocess.run([sys.executable, os.path.join(here, "align_words.py"), out], capture_output=True, text=True)
    if r.returncode == 0 and os.path.isfile(os.path.join(out, "words.json")):
        nwords = len(json.load(open(os.path.join(out, "words.json")))); print(r.stdout.strip().splitlines()[-1], flush=True)
    else:                                                    # fallback: whole-file transcription (ffmpeg decode), '90' '%' merged
        print("align_words.py failed, using the plain transcript:", (r.stderr or "")[-300:], flush=True)
        raw16 = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", os.path.join(out, "vo.wav"), "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
        words = []
        for w in transcribe(np.frombuffer(raw16, dtype=np.float32).copy()):
            tok = {"w": w.word.strip(), "s": round(w.start, 3), "e": round(w.end, 3)}
            if tok["w"] in ("%", "%.", "%,") and words: words[-1]["w"] += tok["w"]; words[-1]["e"] = tok["e"]
            else: words.append(tok)
        json.dump(words, open(os.path.join(out, "words.json"), "w"), indent=1); nwords = len(words)
json.dump({"settings": {"exaggeration": ex, "cfg": cfg, "temperature": tp, "seed": seed, "preset": os.environ.get("CB_PRESET", "calm"), "target_wps": round(target, 2),
           "verify": VERIFY, "tries": TRIES, "ref": REF}, "lines": report, "loudnorm_in": {"I": m["input_i"], "TP": m["input_tp"], "LRA": m["input_lra"]}},
          open(os.path.join(out, "voice_report.json"), "w"), indent=1)
print("WORDS", nwords, "END", round(t, 2), flush=True)
````

### 7.4 Word alignment (per-line Whisper, reconciled to the script tokens)
`align_words.py`

````python
"""align_words.py <vo_dir>  ->  raw_words.json (per-line Whisper, clamped to each line's window) then words.json (script-matched).
Per-line decoding (idea from the ChatGPT repo): each narrated line is transcribed on its own audio slice with the script line as
initial_prompt, so a word can never drift into the neighbouring line. Decodes with ffmpeg (avoids the PyAV crash).
Run inside venv_tts:  python3 scripts/align_words.py vo9"""
import os, sys, json, subprocess
os.environ.setdefault("TQDM_DISABLE", "1")
import numpy as np, soundfile as sf
d = sys.argv[1]; tmp = os.path.join(d, "vo16k.wav")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(d, "vo.wav"), "-ac", "1", "-ar", "16000", tmp], check=True)
audio, _ = sf.read(tmp, dtype="float32"); lines = json.load(open(os.path.join(d, "timings.json")))
from faster_whisper import WhisperModel
wm = WhisperModel("base.en", device="cpu", compute_type="int8", cpu_threads=2)
raw = []
for L in lines:
    st = max(0, round((L["start"] - 0.05) * 16000)); en = min(len(audio), round((L["end"] + 0.05) * 16000))
    segs, _ = wm.transcribe(audio[st:en], word_timestamps=True, language="en", beam_size=5, condition_on_previous_text=False, initial_prompt=L["text"])
    for sg in segs:
        for w in sg.words or []:
            if not w.word.strip(): continue
            b = max(L["start"], st / 16000 + w.start); e = min(L["end"], max(b, st / 16000 + w.end))
            raw.append({"word": w.word.strip(), "start": round(b, 4), "end": round(e, 4), "probability": float(w.probability), "line": L["id"]})
json.dump(raw, open(os.path.join(d, "raw_words.json"), "w"), indent=1); print(len(raw), "raw words")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import align_reconcile; align_reconcile.run(d)
````

### 7.4b Script-token reconciliation
`align_reconcile.py`

````python
"""align_reconcile.py <vo_dir> - make words.json trustworthy.
Takes the raw Whisper words (raw_words.json, or words.json the first time), merges split tokens ("1" + ",000", "hand" + "-blown"),
assigns each word to its script line by time, then matches EVERY scripted word to measured speech (strict, from the ChatGPT repo's
reconcile_words.py). Output words.json holds the SCRIPT's own words ("nineteen", "oh", "one") with measured start/end,
so scene scripts can look up cues by plain script words. Fails loudly if a scripted word has no measured speech.
No timing is ever invented."""
import sys, os, json, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from reconcile_words import reconcile
def run(d):
    lines = json.load(open(os.path.join(d, "lines.json"))); tim = json.load(open(os.path.join(d, "timings.json")))
    rawp = os.path.join(d, "raw_words.json")
    if not os.path.exists(rawp): os.replace(os.path.join(d, "words.json"), rawp)
    raw = json.load(open(rawp)); merged = []
    for w in raw:                                   # merge split tokens
        t = w["w"] if "w" in w else w["word"]
        item = {"word": t, "start": w.get("s", w.get("start")), "end": w.get("e", w.get("end")), "probability": w.get("probability", 0.9)}
        if "line" in w: item["line"] = w["line"]
        if merged and merged[-1].get("line") == item.get("line") and (t[:1] in ",-." and t[1:2].isalnum() or (re.fullmatch(r"\d", merged[-1]["word"][-1:]) and t[:1] == ",")):
            merged[-1]["word"] += t; merged[-1]["end"] = item["end"]
        elif merged and merged[-1].get("line") == item.get("line") and merged[-1]["word"].startswith("$") and re.fullmatch(r"(thousand|million|billion|trillion)[.,]?", t.lower()):
            merged[-1]["word"] += " " + t; merged[-1]["end"] = item["end"]                     # "$1.5" + "million" -> one measured interval
        else: merged.append(item)
    for w in merged:                                 # line by time (only when the aligner did not already set it)
        if "line" in w: continue
        for T in tim:
            if T["start"] - 0.08 <= w["start"] <= T["end"] + 0.12: w["line"] = T["id"]; break
        else: w["line"] = min(tim, key=lambda T: abs(T["start"] - w["start"]))["id"]
    project = {"_lines": [{"id": l["id"], "text": l["text"]} for l in lines]}
    words, rep = reconcile(project, merged)
    for x in words: x["w"], x["s"], x["e"] = x["word"], x["start"], x["end"]      # legacy keys used by assemble60b/captions60/scene scripts
    json.dump(words, open(os.path.join(d, "words.json"), "w"), indent=1); json.dump(rep, open(os.path.join(d, "transcript_qa.json"), "w"), indent=1)
    print("RECONCILED", len(words), "caption words;", "all script words matched:", rep["all_script_words_matched"], "| low confidence:", len(rep["low_confidence_matches"]))
    if not rep["all_script_words_matched"]: raise SystemExit("script words missing from speech")


if __name__ == "__main__": run(sys.argv[1])
````

### 7.4c Spoken-form generator for numerals (50%, 21st, $1.5 million, 1990s)
`reconcile_words.py`

````python
"""Strict script/transcript reconciliation using observed word intervals only."""
import functools,json,re,math
from pathlib import Path

ONES="zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split()
TENS="zero ten twenty thirty forty fifty sixty seventy eighty ninety".split()
def spell(n):
    if n<20:return ONES[n]
    if n<100:return TENS[n//10]+(" "+ONES[n%10] if n%10 else "")
    if n<1000:return ONES[n//100]+" hundred"+(" "+spell(n%100) if n%100 else "")
    for size,name in ((10**12,"trillion"),(10**9,"billion"),(10**6,"million"),(10**3,"thousand")):
        if n>=size:return spell(n//size)+" "+name+(" "+spell(n%size) if n%size else "")
    return str(n)
ORD_IRREG={"one":"first","two":"second","three":"third","five":"fifth","eight":"eighth","nine":"ninth","twelve":"twelfth"}
def spell_ordinal(n):
    words=spell(n).split(); last=words[-1]
    if last in ORD_IRREG:words[-1]=ORD_IRREG[last]
    elif last.endswith("y"):words[-1]=last[:-1]+"ieth"
    else:words[-1]=last+"th"
    return " ".join(words)
def spell_decimal(txt):
    whole,_,frac=txt.partition(".")
    out=spell(int(whole.replace(",","") or 0)) if whole else "zero"
    return out+" point "+" ".join(ONES[int(c)] for c in frac) if frac else out
def norm(s):return re.sub(r"[^a-z0-9]","",s.casefold())
def _int_spoken(n):
    out=[spell(n)]
    if n in (100,1000,1000000,1000000000):out.append("a "+spell(n).split(" ",1)[1] if " " in spell(n) else spell(n))   # "a hundred", "a thousand"
    if 1100<=n<=2099:
        hi,lo=n//100,n%100
        out.append(spell(hi)+" hundred"+(" "+spell(lo) if lo else ""))
        if lo==0:out.append(spell(hi)+" hundred")
        elif lo<10:out+= [spell(hi)+" oh "+spell(lo),spell(hi)+" o "+spell(lo)]    # year style: nineteen oh one
        else:out.append(spell(hi)+" "+spell(lo))                                   # nineteen twenty four
    return out
def _int_forms(n):return {norm(x) for x in _int_spoken(n)}
def word_forms(s):
    """All spoken spellings a transcriber may print for one token: plain, digits, %, $, decimals, ordinals, decades, hyphenated numeric compounds, ranges."""
    raw=s.casefold().strip(" \t.,;:!?\"'()[]")
    out={norm(raw)}
    if re.fullmatch(r"[\d,]+",raw) and raw.replace(",",""):out|=_int_forms(int(raw.replace(",","")))
    m=re.fullmatch(r"([\d,]*\.\d+|[\d,]+)\s*%",raw)                       # 50%  3.5%
    if m:
        body=m.group(1);out.add(norm(spell_decimal(body)+" percent"))
        if "." not in body:out.add(norm(spell(int(body.replace(",","")))+" percent"))
    m=re.fullmatch(r"\$([\d,]*\.?\d+)(?:\s*(thousand|million|billion|trillion|k|m|b))?",raw)   # $5  $1.5 million
    if m:
        unit={"k":"thousand","m":"million","b":"billion"}.get(m.group(2),m.group(2));body=m.group(1)
        out.add(norm(spell_decimal(body)+(" "+unit if unit else "")+" dollars"));out.add(norm(spell_decimal(body)+(" "+unit if unit else "")+" dollar"))
        if "." in body and unit:out.add(norm(spell_decimal(body)+" "+unit+" dollars"))
    m=re.fullmatch(r"(\d{1,3}(?:,\d{3})*|\d+)\.(\d+)",raw)                 # 3.5  0.25
    if m:out.add(norm(spell_decimal(raw.replace(",",""))))
    m=re.fullmatch(r"(\d+)(st|nd|rd|th)",raw.replace(",",""))                 # 21st
    if m:out.add(norm(spell_ordinal(int(m.group(1)))))
    m=re.fullmatch(r"(\d{3,4})s",raw)                                          # 1990s
    if m:
        n=int(m.group(1))
        if n%10==0 and 1100<=n<=2099:
            hi,lo=n//100,n%100;tens=TENS[lo//10]
            out.add(norm(spell(hi)+" "+tens[:-1]+"ies" if tens.endswith("y") else spell(hi)+" "+tens+"s"))
            if lo==0:out.add(norm(spell(hi)+" hundreds"))
    if "-" in raw and re.search(r"\d",raw) and not re.fullmatch(r"[\d,]+[–—-][\d,]+",raw):   # 1,000-year-old
        parts=[p for p in re.split(r"[-–—]",raw) if p]
        if parts:
            acc={""}
            for p in parts:acc={a+b for a in acc for b in word_forms(p)}
            out|=acc
    # A transcribed numeric range is one measured interval, not invented sub-word timings.
    m=re.fullmatch(r"([\d,]+)[–—-]([\d,]+)",raw)
    if m:
        a,b=(int(m.group(i).replace(",","")) for i in (1,2))
        out.update(norm(x+" to "+y) for x in _int_spoken(a) for y in _int_spoken(b))
    return out

def forms(tokens):
    result={""}
    for token in tokens:result={a+b for a in result for b in word_forms(token)}
    return result

def reconcile_line(text,raw,line):
    expected=text.split()
    n,m=len(expected),len(raw)
    if not n or not m:raise ValueError(f"Missing observed speech for line {line}")
    for w in raw:
        if not (math.isfinite(float(w["start"])) and math.isfinite(float(w["end"])) and w["end"]>=w["start"]):
            raise ValueError(f"Invalid measured word interval in line {line}")
    if any(a["start"]>b["start"] for a,b in zip(raw,raw[1:])):raise ValueError(f"Unordered measured words in line {line}")
    # Precompute only small contiguous group spellings. No approximate substitution is accepted.
    ef={(i,k):forms(expected[i:i+k]) for i in range(n) for k in range(1,min(8,n-i)+1)}
    rf={(j,k):forms([w["word"] for w in raw[j:j+k]]) for j in range(m) for k in range(1,min(4,m-j)+1)}
    @functools.lru_cache(None)
    def solve(i,j):
        if i==n:
            return (sum(2+float(x.get("probability",0)) for x in raw[j:]),tuple(("skip",k,1) for k in range(j,m)))
        if j==m:return None
        candidates=[]
        # Unexpected raw words are retained in the report, never displayed as scripted captions.
        tail=solve(i,j+1)
        if tail is not None:candidates.append((tail[0]+2+float(raw[j].get("probability",0)),(("skip",j,1),)+tail[1]))
        for k in range(1,min(8,n-i)+1):
            for q in range(1,min(4,m-j)+1):
                if not (ef[i,k]&rf[j,q]):continue
                tail=solve(i+k,j+q)
                if tail is None:continue
                cost=.025*(k+q-2)+.002*sum(1-float(w.get("probability",0)) for w in raw[j:j+q])
                candidates.append((tail[0]+cost,(("match",i,k,j,q),)+tail[1]))
        return min(candidates,key=lambda x:x[0]) if candidates else None
    result=solve(0,0)
    if result is None:
        raise ValueError(f"Line {line} cannot be matched to every scripted token using observed intervals: expected={text!r}; observed={' '.join(w['word'] for w in raw)!r}")
    out=[];extras=[];low=[]
    for op in result[1]:
        if op[0]=="skip":
            extras.append(dict(raw[op[1]]));continue
        _,i,k,j,q=op;chunk=raw[j:j+q]
        canonical=" ".join(expected[i:i+k])
        # Preserve a numeric transcription as a single displayed interval where possible.
        display=chunk[0]["word"] if q==1 and k>1 and re.search(r"\d",chunk[0]["word"]) else canonical
        probability=min(float(w.get("probability",0)) for w in chunk)
        item={"word":display,"start":chunk[0]["start"],"end":max(w["end"] for w in chunk),"probability":probability,"line":line,"script_text":canonical,"observed":[w["word"] for w in chunk],"expected_tokens":k}
        out.append(item)
        if probability<.35:low.append({"script_text":canonical,"probability":probability,"start":item["start"],"end":item["end"]})
    assert sum(w["expected_tokens"] for w in out)==n
    return out,extras,low

def reconcile(project,raw):
    clean=[];report={"expected_words":sum(len(l["text"].split()) for l in project["_lines"]),"raw_words":len(raw),"lines":[],"unexpected_words":[],"low_confidence_matches":[],"requires_listener_review":True,"timings_invented":False}
    for l in project["_lines"]:
        words,extras,low=reconcile_line(l["text"],[w for w in raw if w["line"]==l["id"]],l["id"])
        clean.extend(words);report["unexpected_words"].extend(extras)
        report["low_confidence_matches"].extend(dict(x,line=l["id"]) for x in low)
        report["lines"].append({"line":l["id"],"matched_expected_words":sum(w["expected_tokens"] for w in words),"unexpected_raw_words":len(extras)})
    if any(x["start"]>y["start"] for x,y in zip(clean,clean[1:])):raise ValueError("Non-monotonic reconciled words")
    report["caption_intervals"]=len(clean)
    report["matched_expected_words"]=sum(w["expected_tokens"] for w in clean)
    report["all_script_words_matched"]=report["expected_words"]==report["matched_expected_words"]
    report["high_confidence_unexpected"]=[w for w in report["unexpected_words"] if float(w.get("probability",0))>=.65]
    return clean,report
````

### 7.5 Captions (current word coloured by CAP_ACCENT)
`captions60.py`

````python
"""Word-by-word karaoke captions (current spoken word in yellow) rendered as a transparent PNG sequence at 24 fps.
usage: captions.py <vo_dir> <out_dir> <w> <h> <duration_s>   (needs PIL: use system python3)"""
import sys, os, re, json, difflib
from PIL import Image, ImageDraw, ImageFont
FPS = int(os.environ.get("CAPFPS", 24)); WHITE = (255, 255, 255, 255)
def _accent():
    h = os.environ.get("CAP_ACCENT", "#FFE11A").lstrip("#")
    try: return (int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)
    except Exception: return (255, 225, 26, 255)
YELLOW = _accent()   # current-word colour; override per look with CAP_ACCENT=#RRGGBB
FONTS = ["/usr/share/fonts/truetype/google-fonts/ofl/montserrat/Montserrat[wght].ttf", "/usr/share/fonts/truetype/google-fonts/Poppins-Bold.ttf",
         "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"]
def font(size):
    for p in FONTS:
        if os.path.exists(p):
            f = ImageFont.truetype(p, size)
            try: f.set_variation_by_name("ExtraBold")
            except Exception: pass
            return f
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
def word_times(vo_dir):
    lines = json.load(open(os.path.join(vo_dir, "timings.json"))); wh = json.load(open(os.path.join(vo_dir, "words.json")))
    sw = []                                                     # script words with line index
    for li, L in enumerate(lines):
        for w in L["text"].split(): sw.append({"w": w, "line": li, "s": None, "e": None})
    a, b = [norm(x["w"]) for x in sw], [norm(x["w"]) for x in wh]
    for i, j, n in difflib.SequenceMatcher(None, a, b, autojunk=False).get_matching_blocks():
        for k in range(n): sw[i + k]["s"], sw[i + k]["e"] = wh[j + k]["s"], wh[j + k]["e"]
    for i, x in enumerate(sw):                                  # interpolate unmatched words inside their line window
        if x["s"] is None:
            p = next((k for k in range(i - 1, -1, -1) if sw[k]["s"] is not None and sw[k]["line"] == x["line"]), None)
            q = next((k for k in range(i + 1, len(sw)) if sw[k]["s"] is not None and sw[k]["line"] == x["line"]), None)
            L = lines[x["line"]]; t0 = sw[p]["e"] if p is not None else L["start"]; t1 = sw[q]["s"] if q is not None else L["end"]
            run = [k for k in range(len(sw)) if sw[k]["s"] is None and sw[k]["line"] == x["line"] and (p is None or k > p) and (q is None or k < q)]
            idx = run.index(i); step = (t1 - t0) / len(run); x["s"], x["e"] = t0 + idx * step, t0 + (idx + 1) * step
    return sw, lines
def chunks(sw, W=360, maxw=3):
    f = font(int(W * 0.13)); out, cur = [], []
    wid = lambda ws: sum(f.getlength(t) for t in ws) + f.getlength(" ") * (len(ws) - 1)
    for x in sw:
        x["t"] = re.sub(r"[.,!?;:]", "", x["w"]).upper()
        if cur and (wid([c["t"] for c in cur] + [x["t"]]) > W * 0.88 or len(cur) >= maxw or cur[-1]["line"] != x["line"]): out.append(cur); cur = []
        cur.append(x)
        if re.search(r"[.!?,]$", x["w"]): out.append(cur); cur = []
    if cur: out.append(cur)
    return out
def draw_chunk(W, H, chunk, active, scale=1.0):
    words = [c["t"] for c in chunk]; size = int(W * 0.13 * scale); f = font(size); sp = f.getlength(" "); ws = [f.getlength(t) for t in words]; tot = sum(ws) + sp * (len(words) - 1)
    while tot > W * 0.86 and size > 12:   # auto-shrink so long words never clip
        size = int(size * 0.92); f = font(size); sp = f.getlength(' '); ws = [f.getlength(t) for t in words]; tot = sum(ws) + sp * (len(words) - 1)
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); x = (W - tot) / 2; y = int(H * 0.64); sw_ = max(3, int(size * 0.16))
    for i, t in enumerate(words):
        col = YELLOW if i == active else WHITE
        d.text((x + 2, y + 4), t, font=f, fill=(0, 0, 0, 150), stroke_width=sw_, stroke_fill=(0, 0, 0, 150))       # soft drop shadow
        d.text((x, y), t, font=f, fill=col, stroke_width=sw_, stroke_fill=(0, 0, 0, 255)); x += ws[i] + sp
    return im
if __name__ == "__main__":
    vo, out, W, H, D = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), float(sys.argv[5]); os.makedirs(out, exist_ok=True)
    sw, lines = word_times(vo); ch = chunks(sw, W); n = int(D * FPS) + FPS; blank = Image.new("RGBA", (W, H), (0, 0, 0, 0)); cache = {}
    for i, c in enumerate(ch):                                  # chunk window: first word start -> (hold to next chunk if close)
        c0 = c[0]["s"]; c1 = c[-1]["e"] + 0.18
        if i + 1 < len(ch) and ch[i + 1][0]["s"] - c[-1]["e"] < 1.2: c1 = ch[i + 1][0]["s"] - 0.01      # hold through short pauses: never a blank gap
        for x in c: x["_w"] = (c0, c1)
        c.append({"_chunk": (c0, c1)}) if False else None
    for fi in range(n):
        t = fi / FPS; state = None
        for c in ch:
            c0, c1 = c[0]["_w"]
            if c0 <= t < c1:
                act = max([k for k, x in enumerate(c) if x["s"] <= t] or [0]); pop = min((t - c0) * 24, 3.0)
                scale = [0.82, 1.08, 1.0, 1.0][int(pop)]; state = (id(c), act, scale); chunk = c; break
        if state is None: im = blank
        else:
            if state not in cache: cache[state] = draw_chunk(W, H, chunk, state[1], state[2])
            im = cache[state]
        im.save(os.path.join(out, f"cap_{fi + 1:04d}.png"))
    print("captions", len(ch), "chunks,", n, "frames")
````

### 7.6 Assembly to 60 fps with zooms, whips, bloom, captions, sfx, loudness
`assemble60b.py`

````python
"""usage: assemble60.py <frames30_dir> <vo_dir> <final.mp4> <w> <h> <shots_json>   (system python3; PIL+numpy)
frames30: f_%04d.png at 30 fps real frames. shots_json: {"order":[names],"shots":{name:[a,b]}}.
Per shot: ffmpeg minterpolate 30->60, then true-60fps post: drift zoom, smash zooms, shake, whip blur at cuts, glow bloom; captions + sound."""
import sys, os, json, subprocess, tempfile, re, math, random
import numpy as np
from PIL import Image, ImageFilter, ImageChops
frames, vodir, final, W, H, SJ = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5]), json.load(open(sys.argv[6]))
HERE = os.path.dirname(os.path.abspath(__file__)); tmp = tempfile.mkdtemp(prefix="asm60_")
run = lambda *a, **k: subprocess.run(list(a), check=True, **k)
T = {t["id"]: t for t in json.load(open(os.path.join(vodir, "timings.json")))}; WD = json.load(open(os.path.join(vodir, "words.json")))
norm = lambda w: re.sub(r"[^a-z0-9]", "", w.lower())
def word(w, after=0.0):
    w = ALIAS.get(w, w)
    for x in WD:
        if norm(x["w"]) == w and x["s"] >= after - 1e-6: return x["s"]
    raise KeyError(w)
order, SH = SJ["order"], SJ["shots"]
# ---- 1) interpolate each shot 30 -> 60 fps
clips, starts, n60 = [], [], 0
for k, n in enumerate(order):
    a, b = SH[n]; cnt = b - a + 1; clip = os.path.join(tmp, f"c{k}.mkv")
    run("ffmpeg", "-y", "-loglevel", "error", "-framerate", "30", "-start_number", str(a), "-i", os.path.join(frames, "f_%04d.png"), "-frames:v", str(cnt),
        "-vf", "minterpolate=fps=60:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1,tpad=stop_mode=clone:stop=4", "-frames:v", str(2 * cnt), "-c:v", "libx264", "-crf", "8", "-preset", "ultrafast", "-pix_fmt", "yuv420p", clip)
    clips.append(clip); starts.append(n60); n60 += 2 * cnt
D = n60 / 60.0; print("frames60", n60, "dur", round(D, 2), flush=True)
open(os.path.join(tmp, "list.txt"), "w").write("".join(f"file '{c}'\n" for c in clips)); joined = os.path.join(tmp, "joined.mkv")
run("ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", os.path.join(tmp, "list.txt"), "-c", "copy", joined)
# ---- 2) events (seconds): smash zooms (t, dur, peak), shakes (t, dur, px), whip cuts
ZOOM = [tuple(x) for x in SJ["zoom"]]; SHAKE = [tuple(x) for x in SJ["shake"]]; WHIP = set(SJ["whip"])
cutf = {n: starts[i] for i, n in enumerate(order)}
ease = lambda t: t * t * (3 - 2 * t)
def hblur(im, frac):
    if frac < 0.004: return im
    w = max(int(W * (1 - frac)), 8); return im.resize((w, H), Image.BILINEAR).resize((W, H), Image.BILINEAR)
def bloom(im):
    sm = im.resize((W // 3, H // 3), Image.BILINEAR); arr = np.asarray(sm).astype(np.float32) / 255
    lum = arr.max(axis=2); sat = arr.max(axis=2) - arr.min(axis=2)
    mask = np.clip((lum - 0.80) * 5, 0, 1) * np.clip(sat * 2.4, 0.15, 1)
    hot = Image.fromarray((arr * mask[..., None] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(7)).resize((W, H), Image.BILINEAR)
    return ImageChops.screen(im, Image.eval(hot, lambda v: min(255, int(v * 1.35))))
shot_of = np.zeros(n60, dtype=int)
for i, st in enumerate(starts): shot_of[st:(starts[i + 1] if i + 1 < len(starts) else n60)] = i
# ---- 3) captions at 60 fps
capdir = os.path.join(tmp, "caps"); env = dict(os.environ, CAPFPS="60"); run("python3", os.path.join(HERE, "captions60.py"), vodir, capdir, str(W), str(H), f"{D:.3f}", env=env)
# ---- 4) sound design
S = []; ms = lambda x: int(max(x, 0) * 1000)
for n in order:
    if n in WHIP: S.append(("whoosh", "anoisesrc=d=0.5:c=pink:a=0.7,highpass=f=600,lowpass=f=7000,afade=t=in:d=0.2,afade=t=out:st=0.2:d=0.3", cutf[n] / 60 - 0.17, 0.5))
for t0, dur, pk in ZOOM: S.append(("thud", "sine=f=62:d=0.28,afade=t=out:st=0.02:d=0.26", t0 - 0.02, 1.9)); S.append(("zip", "anoisesrc=d=0.22:c=white:a=0.5,highpass=f=2500,afade=t=out:st=0.02:d=0.2", t0 - 0.06, 0.25))
for g in SJ.get("glows", []): S.append(("ding", "sine=f=1568:d=0.7,afade=t=out:st=0.01:d=0.69", g, 0.28)); S.append(("ding2", "sine=f=2349:d=0.5,afade=t=out:st=0.01:d=0.49", g + 0.05, 0.15))
for tn in SJ.get("nums", []): S.append(("pop", "sine=f=520:d=0.12,afade=t=out:st=0.01:d=0.11", tn, 0.5))
S.append(("boom", "sine=f=46:d=1.2,afade=t=out:st=0.04:d=1.1", SJ["boom"], 2.6))
si, parts = [], []
for i, (lab, src, dl, g) in enumerate(S):
    si += ["-f", "lavfi", "-i", src]; d = ms(dl); parts.append(f"[{i + 1}]adelay={d}|{d},volume={g}[a{i}]")
fc = ";".join(parts) + ";[0]anull[vo];[vo]" + "".join(f"[a{i}]" for i in range(len(S))) + f"amix=inputs={len(S) + 1}:normalize=0,alimiter=limit=0.85:level=0,atrim=0:{D:.3f}[a]"
sfx = os.path.join(tmp, "audio.wav"); run("ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(vodir, "vo.wav"), *si, "-filter_complex", fc, "-map", "[a]", sfx)
# ---- 5) true-60fps effects pass -> encoder
dec = subprocess.Popen(["ffmpeg", "-loglevel", "error", "-i", joined, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
grade = "eq=contrast=1.06:saturation=1.12,vignette=PI/6,unsharp=5:5:0.5,fade=t=out:st=%.3f:d=0.15,format=yuv420p" % (D - 0.15)
enc = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-framerate", "60", "-i", "-", "-i", sfx, "-vf", grade,
                        "-c:v", "libx264", "-crf", "16", "-preset", "veryfast", "-r", "60", "-c:a", "aac", "-b:a", "160k", "-shortest", final], stdin=subprocess.PIPE)
random.seed(3); fsz = W * H * 3
for i in range(n60):
    buf = dec.stdout.read(fsz)
    if len(buf) < fsz: break
    im = Image.frombytes("RGB", (W, H), buf); k = shot_of[i]; name = order[k]; t = i / 60.0; ts = t - starts[k] / 60.0
    shot_len = ((starts[k + 1] if k + 1 < len(starts) else n60) - starts[k]) / 60.0
    zoom = 1.0 + 0.035 * ts / max(shot_len, 0.1)                                # nothing holds still: drift push
    for t0, dur, pk in ZOOM:
        if starts[k] / 60.0 <= t0 <= t: zoom = max(zoom, 1.0 + (pk - 1.0) * ease(min((t - t0) / dur, 1.0)) + 0.02 * ts)
    dx = dy = 0.0
    for t0, dur, px in SHAKE:
        if t0 <= t < t0 + dur: d = 1 - (t - t0) / dur; dx += px * d * math.sin((t - t0) * 140); dy += px * d * math.cos((t - t0) * 170) * 0.8
    lf = i - starts[k]; lt = (starts[k + 1] if k + 1 < len(starts) else n60) - 1 - i      # frames since shot start / until its end
    shiftx, blurf = 0.0, 0.0
    if name in WHIP and lf < 6: p = (6 - lf) / 7.0; shiftx = -W * 0.55 * p * p * (1 if k % 2 else -1); blurf = 0.20 * p
    if k + 1 < len(order) and order[k + 1] in WHIP and lt < 6: p = (6 - lt) / 7.0; shiftx = W * 0.55 * p * p * (1 if (k + 1) % 2 else -1); blurf = 0.20 * p
    tx, ty = dx - shiftx, dy
    im = im.transform((W, H), Image.AFFINE, (1 / zoom, 0, W / 2 - (W / 2 + tx) / zoom, 0, 1 / zoom, H / 2 - (H / 2 + ty) / zoom), resample=Image.BILINEAR)
    im = hblur(im, blurf); im = bloom(im)
    cp = os.path.join(capdir, f"cap_{i + 1:04d}.png")
    if os.path.exists(cp): im = im.convert("RGBA"); im.alpha_composite(Image.open(cp)); im = im.convert("RGB")
    enc.stdin.write(im.tobytes())
enc.stdin.close(); enc.wait()
r = subprocess.run(["ffmpeg", "-nostats", "-i", final, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
I = re.findall(r"I:\s+(-?[\d.]+) LUFS", r); Pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r)
print(f"WROTE {final} {D:.2f}s loudness={I[-1] if I else '?'} LUFS peak={Pk[-1] if Pk else '?'} dBFS")
````

### 7.7 Script validator and daily scheduler/picker
`check_script.py`

````python
#!/usr/bin/env python3
"""RULES v7 validator for a short's script and manifest (stdlib only).

usage:
  check_script.py LINES_JSON MANIFEST_JSON [--published PATH] [--looks PATH]   -> PASS/FAIL list, exit 0/1
  check_script.py --schedule [--published PATH] [--looks PATH]                 -> expected group + allowed looks

LINES_JSON is the voice script (list of {"id","text","gap"}) or a plain .txt file.
MANIFEST_JSON fields: lane (object|people), test_group (A|B), look_id, hero (Poly Haven slug),
  answer_key (phrase that must appear in sentence 2), demo_shot {desc,start_s,seconds},
  facts [{claim, sources:[url,url,...]}], numbers_verified_twice (true)
"""
import sys, os, re, json
from urllib.parse import urlparse

HERE = os.path.dirname(os.path.abspath(__file__))
ORDER = "ABBAABBAAB"
LANE = {"A": "object", "B": "people"}
BANNED_OPEN = ("did you know", "today", "welcome", "in this video", "hey guys", "so,")
CTA = ("follow", "subscribe", "like and", "comment below", "share this", "see you")


def words(s):
    return re.findall(r"[A-Za-z0-9'’-]+", s)


def load_lines(path):
    if path.endswith(".json"):
        d = json.load(open(path))
        return " ".join(x["text"] if isinstance(x, dict) else str(x) for x in d)
    return open(path).read()


ABBR = ("Mr.", "Mrs.", "Ms.", "Dr.", "St.", "vs.", "Jr.", "Sr.", "No.", "U.S.", "a.m.", "p.m.")


def sentences(text):
    t = text.strip()
    for i, a in enumerate(ABBR):
        t = t.replace(a, a.replace(".", f"\u2024"))          # protect abbreviation dots
    parts = re.split(r"(?<=[.!?])\s+", t)
    return [p.replace("\u2024", ".").strip() for p in parts if p.strip()]


def domain(u):
    """registrable domain: science.nasa.gov and www.nasa.gov both count as nasa.gov (one source)."""
    h = (urlparse(u).netloc.lower() if "//" in u else u.lower()).split(":")[0]
    parts = h.split(".")
    if len(parts) >= 3 and parts[-2] in ("co", "com", "org", "ac", "gov", "net") and len(parts[-1]) == 2:
        return ".".join(parts[-3:])
    return ".".join(parts[-2:]) if len(parts) >= 2 else h


def load_published(p):
    try:
        return json.load(open(p))
    except Exception:
        return []


def schedule(published):
    n = sum(1 for e in published if e.get("test_group"))
    exp = ORDER[n] if n < len(ORDER) else None
    return n, exp


def allowed_looks(published, looks):
    used = [e.get("look_id") for e in published if e.get("look_id")]
    last2 = used[-2:]
    hd = {l["id"]: l["hdri"] for l in looks}
    last_hdri = hd.get(used[-1]) if used else None
    ok = [l["id"] for l in looks if l["id"] not in last2 and l["hdri"] != last_hdri]
    return ok, last2


def main(argv):
    pub_path = os.path.join(os.path.dirname(HERE), "state", "published.json")
    looks_path = os.path.join(HERE, "looks.json")
    args = []
    i = 0
    while i < len(argv):
        if argv[i] == "--published":
            pub_path = argv[i + 1]; i += 2
        elif argv[i] == "--looks":
            looks_path = argv[i + 1]; i += 2
        else:
            args.append(argv[i]); i += 1
    published = load_published(pub_path)
    looks = json.load(open(looks_path))

    if args and args[0] == "--pick":
        n, exp = schedule(published)
        bank = json.load(open(os.path.join(os.path.dirname(HERE), "state", "idea_bank.json")))
        lane = LANE.get(exp, "object")
        el = [i for i in bank if i["status"] == "candidate" and i["lane"] == lane and i["model_ok"] and i["total"] >= 16 and "skip" not in i["risk"].lower()]
        el.sort(key=lambda i: (-i["total"], -i.get("famous_bonus", 0)))
        print(f"lane {lane}: {len(el)} eligible (risk text containing 'skip' is excluded)")
        for i in el[:5]:
            print(f"  {i['id']} total {i['total']} hero {i['hero']} risk: {i['risk']} | {i['hook']}")
        return 0

    if args and args[0] == "--schedule":
        n, exp = schedule(published)
        ok, last2 = allowed_looks(published, looks)
        print(f"test shorts so far: {n}/10")
        print(f"expected group today: {exp} ({LANE.get(exp)})" if exp else "test complete: read results, ask the user before changing the mix")
        print(f"last two looks: {last2}; allowed looks: {ok}")
        return 0

    if len(args) < 2:
        print(__doc__); return 2
    text = load_lines(args[0])
    m = json.load(open(args[1]))
    sents = sentences(text)
    fails, notes = [], []

    def check(cond, msg):
        (notes if cond else fails).append(("PASS " if cond else "FAIL ") + msg)

    wc = len(words(text))
    check(65 <= wc <= 80, f"script words {wc} (need 65-80)")
    check(5 <= len(sents) <= 10, f"sentences {len(sents)} (need 5-10)")
    est = wc / 2.92 + 0.9
    check(est >= 26.0, f"estimated video length {est:.1f} s (gate needs 26-48 s; about 74+ words)")
    check(not re.search(r"\d", text), "no digits in script (numbers as words)")
    hook_w = len(words(sents[0])) if sents else 99
    check(hook_w <= 7, f"hook has {hook_w} words (max 7): {sents[0] if sents else ''}")
    check(not any(re.match(r"\s*" + re.escape(b) + r"\b", sents[0].lower()) for b in BANNED_OPEN) if sents else False, "hook has no banned opener")
    key = (m.get("answer_key") or "").lower().strip()
    check(bool(key) and len(sents) > 1 and key in sents[1].lower(), f"answer_key '{key}' appears in sentence 2")
    check(not any(re.search(r"\b" + re.escape(c) + r"\b", sents[-1].lower()) for c in CTA) if sents else False, "last sentence is the twist, no call to action")

    check(m.get("lane") in ("object", "people"), "lane is object or people")
    n, exp = schedule(published)
    if exp:
        check(m.get("test_group") == exp and m.get("lane") == LANE[exp], f"test_group {m.get('test_group')} matches schedule (expected {exp}, test short {n + 1}/10)")
    else:
        notes.append("NOTE test complete (10 shorts); report results, do not change the mix without the user")

    ok_looks, last2 = allowed_looks(published, looks)
    check(m.get("look_id") in ok_looks, f"look {m.get('look_id')} differs from last two {last2} and last hdri (allowed: {ok_looks})")

    hero = m.get("hero") or ""
    base = "/home/claude/work/assets/ph"
    have = os.path.isdir(os.path.join(base, hero)) or os.path.isdir(os.path.join(base, hero + "_1k"))
    check(bool(hero) and have, f"hero model '{hero}' is downloaded in assets/ph")

    d = m.get("demo_shot") or {}
    check(bool(d.get("desc")) and float(d.get("seconds", 0)) >= 2.0, f"demo shot defined and >= 2.0 s ({d.get('seconds')})")

    facts = m.get("facts") or []
    check(len(facts) >= 1, f"{len(facts)} facts listed")
    for f in facts:
        doms = {domain(u) for u in f.get("sources", [])}
        wiki = any("wikipedia.org" in x for x in doms)
        check(len(doms) >= 2 and len(doms - {x for x in doms if "wikipedia.org" in x}) >= 2,
              f"fact has 2+ distinct non-Wikipedia sources: {f.get('claim', '')[:60]}")
    check(m.get("numbers_verified_twice") is True, "numbers_verified_twice is true")

    for x in notes + fails:
        print(x)
    print("RESULT:", "PASS" if not fails else f"FAIL ({len(fails)})")
    return 0 if not fails else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
````

### 7.8 Video quality gate
`gate60.py`

````python
"""usage: gate60.py <final.mp4> <meta.json> [demo_start_s demo_seconds]  -> prints PASS/FAIL lines, writes <final.mp4>.gate.json, exit 1 on any FAIL.
Checks: 60 fps, 540x960, duration 26-48 s, loudness -16 +/-1.5 LUFS, true peak <= -1 dBFS, hook moves, frames unique (consecutive-duplicate ratio),
no camera shake in meta, demo shot visibly moves for >= 2.0 s."""
import sys, os, json, re, subprocess
import numpy as np
mp4, meta = sys.argv[1], json.load(open(sys.argv[2]))
demo = (float(sys.argv[3]), float(sys.argv[4])) if len(sys.argv) > 4 else None
pr = json.loads(subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height,r_frame_rate,nb_frames", "-show_entries", "format=duration", "-of", "json", mp4], capture_output=True, text=True).stdout)
st = pr["streams"][0]; dur = float(pr["format"]["duration"]); W, H = st["width"], st["height"]; fr = st["r_frame_rate"]
raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", mp4, "-vf", "scale=108:192,format=gray", "-f", "rawvideo", "-"], capture_output=True).stdout
a = np.frombuffer(raw, np.uint8).reshape(-1, 192, 108).astype(np.float32); n = len(a)
d = np.abs(np.diff(a, axis=0)).mean(axis=(1, 2)); dup = float((d < 0.02).mean())
fps_v = (lambda q: float(q[0]) / float(q[1]))(fr.split("/")) if "/" in fr else float(fr)
run = best = 0                                                   # longest run of consecutive near-identical frames = a frozen picture
for x in (d < 0.02):
    run = run + 1 if x else 0; best = max(best, run)
frozen_s = best / max(fps_v, 1)
r = subprocess.run(["ffmpeg", "-nostats", "-i", mp4, "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
I = re.findall(r"I:\s+(-?[\d.]+) LUFS", r); Pk = re.findall(r"Peak:\s+(-?[\d.]+) dBFS", r); lufs = float(I[-1]) if I else -99; peak = float(Pk[-1]) if Pk else 0
hook_move = float(np.abs(a[min(6, n - 1)] - a[0]).mean() + np.abs(a[min(30, n - 1)] - a[0]).mean())
res = {"fps_is_60": fr == "60/1", "size_ok": (W, H) == (540, 960), "duration_26_48": 26.0 <= dur <= 48.0, "loudness_ok": abs(lufs + 16) <= 1.5, "peak_ok": peak <= -1.0,
       "hook_moves": hook_move > 1.0, "frames_unique": dup < 0.06, "no_frozen_picture": frozen_s <= 0.5, "no_shake": not meta.get("shake")}
if demo:
    s0, s1 = int(demo[0] * 60), min(int((demo[0] + demo[1]) * 60), n - 1)
    res["demo_moves_2s"] = demo[1] >= 2.0 and float(d[s0:s1].mean()) > 0.4
res.update(duration=round(dur, 2), lufs=lufs, peak_dbfs=peak, frames=n, dup_ratio=round(dup, 3), frozen_run_s=round(frozen_s, 2), hook_move=round(hook_move, 2))
for k, v in res.items():
    print(("PASS " if v is True else "FAIL " if v is False else "INFO ") + f"{k}: {v}")
json.dump(res, open(mp4 + ".gate.json", "w"), indent=1); sys.exit(0 if all(v for v in res.values() if isinstance(v, bool)) else 1)
````

## 8. Data

### 8.1 Look cards (HDRI, sun, accents; L4 also needs SKY_ROT=300 in the scene script, sun azimuth 250)
`looks.json`

````json
[
  {"id": "L1-dusk-lot", "hdri": "abandoned_parking", "hdri_strength": 0.75,
   "sun": {"elev": 19, "azim": 205, "strength": 4.4, "color": [1.0, 0.84, 0.64]},
   "accent": [0.12, 0.45, 1.0], "number_color": [0.0, 0.9, 1.0], "caption_accent": "#FFE11A", "camera": "push-in",
   "note": "the look of every short so far"},
  {"id": "L2-clear-sky", "hdri": "kloofendal_48d_partly_cloudy_puresky", "hdri_strength": 1.0,
   "sun": {"elev": 38, "azim": 140, "strength": 3.8, "color": [1.0, 0.97, 0.9]},
   "accent": [1.0, 0.45, 0.05], "number_color": [1.0, 0.62, 0.08], "caption_accent": "#FF9626", "camera": "slow-orbit"},
  {"id": "L3-studio-white", "hdri": "studio_small_09", "hdri_strength": 1.2,
   "sun": {"elev": 55, "azim": 20, "strength": 2.2, "color": [0.9, 0.95, 1.0]},
   "accent": [0.9, 0.1, 0.8], "number_color": [1.0, 0.2, 0.85], "caption_accent": "#B2FF40", "camera": "low-hero"},
  {"id": "L4-sunset-gold", "hdri": "industrial_sunset_02_puresky", "hdri_strength": 0.9,
   "sun": {"elev": 9, "azim": 250, "strength": 5.0, "color": [1.0, 0.62, 0.35]},
   "accent": [0.0, 0.85, 0.75], "number_color": [0.0, 0.95, 0.8], "caption_accent": "#FF7A30", "camera": "slow-orbit"},
  {"id": "L5-overcast-cool", "hdri": "overcast_soil_puresky", "hdri_strength": 1.1,
   "sun": {"elev": 45, "azim": 90, "strength": 1.2, "color": [0.85, 0.92, 1.0]},
   "accent": [1.0, 0.2, 0.1], "number_color": [1.0, 0.3, 0.15], "caption_accent": "#40E0FF", "camera": "push-in"},
  {"id": "L6-night-neon", "hdri": "dikhololo_night", "hdri_strength": 0.5,
   "sun": {"elev": 12, "azim": 300, "strength": 1.5, "color": [0.55, 0.65, 1.0]},
   "accent": [0.2, 1.0, 0.35], "number_color": [0.3, 1.0, 0.4], "caption_accent": "#FF4D94", "camera": "low-hero"},
  {"id": "L7-dawn-peach", "hdri": "kiara_1_dawn", "hdri_strength": 1.0,
   "sun": {"elev": 14, "azim": 100, "strength": 3.4, "color": [1.0, 0.78, 0.62]},
   "accent": [0.6, 0.3, 1.0], "number_color": [0.75, 0.45, 1.0], "caption_accent": "#7DF9C2", "camera": "push-in"}
]
````

### 8.2 Published log
`published.json`

````json
[
 {
  "date": "2026-11-26",
  "slot_et": "12:30",
  "topic": "hydrant cap colors NFPA 291",
  "category": "everyday-objects",
  "title": "The Secret Code On Fire Hydrants 🤔",
  "video_id": "r78gmXtXu34",
  "file": "shorts/2026-11-26_hydrant-color-codes_v2.mp4",
  "note": "v2 (fixed numbers/glow), uploaded manually by user; old upload _BtYt38VLPg removed",
  "lane": "object",
  "test_group": null,
  "look_id": "L1-dusk-lot",
  "script_words": 71,
  "hook_words": 11,
  "baseline": {
   "views": 2492,
   "like_rate_pct": 0.96,
   "avg_watch_s": 12.4,
   "watch_share_pct": 49,
   "note": "pre-v7; views/likes from Zernio synced 2026-12-04 21:29 UTC, watch time from Windsor Shorts feed"
  },
  "studio": {
   "viewed_pct": null,
   "swiped_pct": null
  }
 },
 {
  "date": "2026-11-27",
  "slug": "oil-barrel-42-gallons",
  "title": "Why Oil Barrels Hold 42 Gallons",
  "topic": "oil barrel 42 gallons: Richard III wine tierce, 1866 Pennsylvania producers",
  "category": "strange true history",
  "video_id": null,
  "slot": "2026-11-27 12:30 America/New_York",
  "status": "published via Zernio at 2026-11-27 12:30 ET (post 6b09988490a0690d720347f0); user reports ~1k views",
  "zernio_post_id": "6b09988490a0690d720347f0",
  "lane": "object",
  "test_group": null,
  "look_id": "L1-dusk-lot",
  "script_words": 92,
  "hook_words": 10,
  "baseline": {
   "views": 1396,
   "like_rate_pct": 1.29,
   "avg_watch_s": 10.7,
   "watch_share_pct": 31,
   "note": "pre-v7; views/likes from Zernio synced 2026-12-04 21:29 UTC, watch time from Windsor Shorts feed"
  },
  "studio": {
   "viewed_pct": null,
   "swiped_pct": null
  }
 },
 {
  "date": "2026-11-28",
  "slug": "manhole-covers-round",
  "title": "Why Are Manhole Covers Round? 🕳️",
  "topic": "manhole covers round: square falls through diagonal, circle constant width, 300 lb",
  "category": "everyday-objects",
  "video_id": null,
  "slot": "2026-11-28 12:30 America/New_York",
  "status": "scheduled via Zernio for 2026-11-28 12:30 ET",
  "file": "shorts/2026-11-28_manhole-covers-round.mp4",
  "zernio_post_id": "6b0a3d75d8514647db996a43",
  "lane": "object",
  "test_group": null,
  "look_id": "L1-dusk-lot",
  "script_words": 68,
  "hook_words": 5,
  "baseline": {
   "views": 31720,
   "like_rate_pct": 1.22,
   "avg_watch_s": 12.3,
   "watch_share_pct": 54,
   "note": "pre-v7; views/likes from Zernio synced 2026-12-04 21:29 UTC, watch time from Windsor Shorts feed"
  },
  "studio": {
   "viewed_pct": null,
   "swiped_pct": null
  }
 },
 {
  "date": "2026-11-29",
  "slug": "airplane-window-hole",
  "title": "Why Airplane Windows Have A Tiny Hole",
  "topic": "airplane window breather hole: middle pane, outer pane bears pressure, vents moisture",
  "category": "how-things-work",
  "video_id": null,
  "slot": "2026-11-29 12:30 America/New_York",
  "status": "scheduled via Zernio for 2026-11-29 12:30 ET",
  "file": "shorts/2026-11-29_airplane-window-hole.mp4",
  "zernio_post_id": "6b0aa3b561a3d908c1622b02",
  "lane": "object",
  "test_group": null,
  "look_id": "L1-dusk-lot",
  "script_words": 70,
  "hook_words": 8,
  "baseline": {
   "views": 1236,
   "like_rate_pct": 1.46,
   "avg_watch_s": 8.2,
   "watch_share_pct": 37,
   "note": "pre-v7; views/likes from Zernio synced 2026-12-04 21:29 UTC, watch time from Windsor Shorts feed"
  },
  "studio": {
   "viewed_pct": null,
   "swiped_pct": null
  },
  "look_id_note": "abandoned_parking HDRI confirmed in hydrant, barrel, manhole, bulb scene scripts; window scene script has no sky line, so L1 is assumed there"
 },
 {
  "date": "2026-12-04",
  "slug": "centennial-light-bulb",
  "title": "The Lightbulb That Never Died",
  "topic": "Centennial Light Livermore fire station burning since 1901 (Guinness), Phoebus cartel 1924 capped bulbs at 1,000 hours",
  "category": "history-science",
  "video_id": null,
  "slot": "2026-12-04 12:30 America/New_York",
  "status": "published (Zernio, 2026-12-04 12:30 ET)",
  "file": "shorts/2026-12-04_centennial-light-bulb_v2.mp4",
  "zernio_post_id": "6b12e6373a7fbbca4bb9b556",
  "lane": "object",
  "test_group": null,
  "look_id": "L1-dusk-lot",
  "script_words": 88,
  "hook_words": 14,
  "baseline": {
   "views": 521,
   "like_rate_pct": 1.34,
   "avg_watch_s": null,
   "watch_share_pct": null,
   "note": "pre-v7; views/likes from Zernio synced 2026-12-04 21:29 UTC, watch time from Windsor Shorts feed; views are first-day only"
  },
  "studio": {
   "viewed_pct": null,
   "swiped_pct": null
  }
 },
 {
  "date": "2026-12-05",
  "slug": "rubber-ducks-ocean-1992",
  "title": "The Ducks That Crossed an Ocean",
  "topic": "1992 Ever Laurel container spill, 28,800 bath toys (7,200 ducks), Alaska landfall ~10 months later, Ebbesmeyer/Ingraham ocean-current model, later Hawaii/Australia",
  "category": "science-history",
  "video_id": null,
  "slot": "2026-12-05 12:30 America/New_York",
  "status": "scheduled (Zernio, 2026-12-05 12:30 ET)",
  "file": "shorts/2026-12-05_rubber-ducks-ocean.mp4",
  "zernio_post_id": "6b1392743d77ff0d6eb75792",
  "lane": "object",
  "test_group": "A",
  "test_n": 1,
  "look_id": "L4-sunset-gold",
  "hero": "rubber_duck_toy",
  "answer_key": "bath toys",
  "script_words": 75,
  "hook_words": 6,
  "demo_shot": {
   "start_s": 6.83,
   "seconds": 4.4
  },
  "gate": {
   "duration_s": 26.63,
   "lufs": -16.4,
   "peak_dbfs": -1.3,
   "dup_ratio": 0.0
  },
  "known_flaw": "AUSTRALIA label slides partly off-frame in the final ~0.4 s",
  "baseline": {
   "views": null,
   "like_rate_pct": null,
   "avg_watch_s": null,
   "watch_share_pct": null
  },
  "studio": {
   "viewed_pct": null,
   "swiped_pct": null
  }
 },
 {
  "date": "2026-12-06",
  "slug": "microwave-candy-bar-1945",
  "title": "The Melted Candy Bar That Invented Microwaves 🍫",
  "topic": "1945 Percy Spencer (Raytheon) notices candy melting near a radar magnetron, popcorn test, patent filed Oct 8 1945, refrigerator-sized first ovens, ~90% of US homes",
  "category": "science-history",
  "video_id": null,
  "slot": "2026-12-06 12:30 America/New_York",
  "status": "scheduled (Zernio, 2026-12-06 12:30 ET)",
  "file": "shorts/2026-12-06_microwave-candy-bar-1945.mp4",
  "zernio_post_id": "6b144e942c096ae224c79b0d",
  "lane": "people",
  "test_group": "B",
  "test_n": 2,
  "look_id": "L2-clear-sky",
  "hero": "vintage_microwave",
  "answer_key": "magnetron",
  "script_words": 78,
  "hook_words": 6,
  "demo_shot": {
   "start_s": 10.1,
   "seconds": 4.0
  },
  "gate": {
   "duration_s": 29.03,
   "lufs": -16.5,
   "peak_dbfs": -1.2,
   "dup_ratio": 0.0
  },
  "known_flaw": "voice made with the v1 Chatterbox script: uneven pace between lines (2.4-3.7 words/s) and ~0.65 s sentence gaps; v2 voice script (take checks, even pacing) first used on the next short",
  "baseline": {
   "views": null,
   "like_rate_pct": null,
   "avg_watch_s": null,
   "watch_share_pct": null
  },
  "studio": {
   "viewed_pct": null,
   "swiped_pct": null
  }
 }
]
````

### 8.3 Idea bank (scored pitches)
`idea_bank.json`

````json
[
 {
  "id": "A01",
  "lane": "object",
  "hook": "Why do baseballs have stitches?",
  "answer": "108 double-stitched red seams hold the cover on and give the ball its grip and spin",
  "demo_shot": "a fastball's seams catch air and the ball curves",
  "hero": "baseball_01",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 2,
   "verifiable": 3,
   "twist": 2,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 19,
  "famous_bonus": 0,
  "sources_to_check": [
   "MLB",
   "Rawlings"
  ],
  "risk": "ok",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A02",
  "lane": "object",
  "hook": "Why do soccer balls have patches?",
  "answer": "Twelve pentagons and twenty hexagons make a near-sphere out of flat panels",
  "demo_shot": "flat panels fold up into the ball",
  "hero": "football",
  "model_ok": true,
  "scores": {
   "visual": 2,
   "hook": 2,
   "verifiable": 3,
   "twist": 2,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 18,
  "famous_bonus": 0,
  "sources_to_check": [
   "FIFA",
   "Britannica"
  ],
  "risk": "confirm the football model is a soccer ball",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A03",
  "lane": "object",
  "hook": "Why does a tape measure hook wobble?",
  "answer": "It is loose by exactly the hook's thickness so inside and outside readings both come out right",
  "demo_shot": "hook slides in for an outside edge, out for an inside edge",
  "hero": "measuring_tape_01",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 3,
   "verifiable": 2,
   "twist": 3,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 20,
  "famous_bonus": 1,
  "sources_to_check": [
   "Stanley",
   "engineering explainer"
  ],
  "risk": "ok",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A04",
  "lane": "object",
  "hook": "Why do smoke alarms chirp at night?",
  "answer": "Cold night air drops the battery voltage below the alarm's low-battery threshold",
  "demo_shot": "battery voltage bar sags as the temperature falls",
  "hero": "fire_alarm",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 3,
   "verifiable": 2,
   "twist": 3,
   "fresh": 3,
   "seen": 3,
   "oneimg": 2
  },
  "total": 19,
  "famous_bonus": 1,
  "sources_to_check": [
   "NFPA",
   "alarm maker FAQ"
  ],
  "risk": "ok",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A05",
  "lane": "object",
  "hook": "Why are tires black?",
  "answer": "Carbon black is mixed into the rubber to make it strong and heat-resistant",
  "demo_shot": "a pale rubber ring turns black and survives a wear test",
  "hero": "old_tyre",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 2,
   "verifiable": 2,
   "twist": 3,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 19,
  "famous_bonus": 0,
  "sources_to_check": [
   "tire maker",
   "ACS"
  ],
  "risk": "check the 1912 claim before using",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A06",
  "lane": "object",
  "hook": "Why do highway barriers look like that?",
  "answer": "The sloped base lifts a car's tires so it slides along the wall instead of smashing it",
  "demo_shot": "a tire rides up the slope and the car turns parallel",
  "hero": "concrete_road_barrier",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 2,
   "verifiable": 2,
   "twist": 2,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 18,
  "famous_bonus": 0,
  "sources_to_check": [
   "FHWA",
   "NJDOT"
  ],
  "risk": "ok",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A07",
  "lane": "object",
  "hook": "Why do power lines have orange balls?",
  "answer": "They make the wires visible to low-flying aircraft",
  "demo_shot": "a plane's view: invisible wire, then bright balls appear",
  "hero": "modular_electricity_poles",
  "model_ok": true,
  "scores": {
   "visual": 2,
   "hook": 2,
   "verifiable": 3,
   "twist": 2,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 18,
  "famous_bonus": 0,
  "sources_to_check": [
   "FAA",
   "utility"
  ],
  "risk": "ok",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A08",
  "lane": "object",
  "hook": "Why are some streetlights orange?",
  "answer": "Sodium lamps give a lot of light for little power and spare astronomers' skies",
  "demo_shot": "orange vs white light spectrum over a street",
  "hero": "street_lamp_01",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 2,
   "verifiable": 2,
   "twist": 3,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 19,
  "famous_bonus": 0,
  "sources_to_check": [
   "Flagstaff dark-sky",
   "IDA"
  ],
  "risk": "ok",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A09",
  "lane": "object",
  "hook": "Thousands of ducks crossed the ocean.",
  "answer": "A 1992 container spill sent 28,800 bath toys drifting and mapped ocean currents",
  "demo_shot": "ducks scatter across a map of the Pacific",
  "hero": "rubber_duck_toy",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 3,
   "verifiable": 2,
   "twist": 3,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 20,
  "famous_bonus": 1,
  "sources_to_check": [
   "NOAA",
   "Ebbesmeyer interviews"
  ],
  "risk": "count and year need two sources",
  "verified": false,
  "status": "used",
  "pitched": "2026-12-05",
  "used": "2026-12-05",
  "slug": "rubber-ducks-ocean-1992"
 },
 {
  "id": "A10",
  "lane": "object",
  "hook": "Why does a spray can rattle?",
  "answer": "A steel ball inside mixes the settled pigment back into the paint",
  "demo_shot": "the ball shakes the paint from clear to uniform colour",
  "hero": "spray_paint_bottles",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 2,
   "verifiable": 3,
   "twist": 2,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 19,
  "famous_bonus": 0,
  "sources_to_check": [
   "can maker",
   "chemistry reference"
  ],
  "risk": "ok",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A11",
  "lane": "object",
  "hook": "Why are bananas curved?",
  "answer": "They grow upward toward light, bending against gravity",
  "demo_shot": "a banana hand grows and bends toward the sun",
  "hero": "bananas",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 3,
   "verifiable": 2,
   "twist": 3,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 20,
  "famous_bonus": 1,
  "sources_to_check": [
   "botany source",
   "grower association"
  ],
  "risk": "ok",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A12",
  "lane": "object",
  "hook": "Why do onions make you cry?",
  "answer": "Cutting releases a gas that reacts with your eye's moisture",
  "demo_shot": "sliced onion releases a cloud that reaches an eye",
  "hero": "yellow_onion",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 2,
   "verifiable": 3,
   "twist": 2,
   "fresh": 3,
   "seen": 3,
   "oneimg": 2
  },
  "total": 18,
  "famous_bonus": 0,
  "sources_to_check": [
   "ACS",
   "Science 2002 study"
  ],
  "risk": "ok",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A13",
  "lane": "object",
  "hook": "Why does cooking gas smell like eggs?",
  "answer": "Gas is naturally odorless; companies add a smelly chemical so leaks are noticed",
  "demo_shot": "clear gas cloud turns visible yellow when scent is added",
  "hero": "propane_tank",
  "model_ok": true,
  "scores": {
   "visual": 2,
   "hook": 2,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 2,
   "oneimg": 2
  },
  "total": 17,
  "famous_bonus": 0,
  "sources_to_check": [
   "NPGA",
   "PHMSA"
  ],
  "risk": "do not mention the 1937 disaster",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A14",
  "lane": "object",
  "hook": "Why do ad clocks say ten ten?",
  "answer": "The hands frame the logo and look like a smile",
  "demo_shot": "hands sweep to ten ten around a logo",
  "hero": "wall_clock",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 3,
   "verifiable": 1,
   "twist": 3,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 19,
  "famous_bonus": 1,
  "sources_to_check": [
   "watchmaker statements",
   "design history"
  ],
  "risk": "origin is contested: skip unless two firm sources",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A15",
  "lane": "object",
  "hook": "The moon rock that was just wood.",
  "answer": "A museum's prized moon rock was found to be petrified wood",
  "demo_shot": "a rock cracks open to wood grain",
  "hero": "moon_rock_01",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 3,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 1,
   "oneimg": 3
  },
  "total": 19,
  "famous_bonus": 0,
  "sources_to_check": [
   "Reuters",
   "Rijksmuseum"
  ],
  "risk": "ok",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A16",
  "lane": "object",
  "hook": "Why do screwdrivers slip out?",
  "answer": "The cross was designed so the driver slips out before overtightening",
  "demo_shot": "driver slips out at the torque limit",
  "hero": "screwdriver",
  "model_ok": true,
  "scores": {
   "visual": 2,
   "hook": 2,
   "verifiable": 2,
   "twist": 3,
   "fresh": 3,
   "seen": 2,
   "oneimg": 2
  },
  "total": 16,
  "famous_bonus": 0,
  "sources_to_check": [
   "Phillips history",
   "engineering source"
  ],
  "risk": "screw is procedural, partial",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A17",
  "lane": "object",
  "hook": "Why is snooze exactly nine minutes?",
  "answer": "Early clock gears forced a near-ten-minute delay that stuck",
  "demo_shot": "gear tooth count drives the delay",
  "hero": "alarm_clock_01",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 3,
   "verifiable": 1,
   "twist": 2,
   "fresh": 3,
   "seen": 3,
   "oneimg": 2
  },
  "total": 17,
  "famous_bonus": 1,
  "sources_to_check": [
   "clock history",
   "clockmaker"
  ],
  "risk": "contested: skip unless two firm sources",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A18",
  "lane": "object",
  "hook": "Why do jeans have a tiny pocket?",
  "answer": "It was built to hold a pocket watch",
  "demo_shot": "a pocket watch slides into the jeans pocket",
  "hero": "vintage_pocket_watch",
  "model_ok": true,
  "scores": {
   "visual": 2,
   "hook": 3,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 20,
  "famous_bonus": 1,
  "sources_to_check": [
   "Levi's archive",
   "fashion history"
  ],
  "risk": "jeans are procedural, partial",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A19",
  "lane": "object",
  "hook": "Red, right, returning: what is it?",
  "answer": "Keep red marker buoys on your right when heading into harbor",
  "demo_shot": "a boat passes red and green buoys",
  "hero": "ocean_buoy",
  "model_ok": true,
  "scores": {
   "visual": 2,
   "hook": 2,
   "verifiable": 3,
   "twist": 2,
   "fresh": 3,
   "seen": 1,
   "oneimg": 2
  },
  "total": 15,
  "famous_bonus": 0,
  "sources_to_check": [
   "US Coast Guard",
   "NOAA"
  ],
  "risk": "low score on recognition",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A20",
  "lane": "object",
  "hook": "Why are wrenches angled?",
  "answer": "The fifteen-degree head lets you flip the wrench in a tight space",
  "demo_shot": "wrench flips to take two bites on a bolt",
  "hero": "combination_wrench",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 2,
   "verifiable": 2,
   "twist": 2,
   "fresh": 3,
   "seen": 2,
   "oneimg": 3
  },
  "total": 17,
  "famous_bonus": 0,
  "sources_to_check": [
   "tool maker",
   "engineering source"
  ],
  "risk": "ok",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B01",
  "lane": "people",
  "hook": "He ignored the missile alarm.",
  "answer": "Stanislav Petrov judged a 1983 launch warning a false alarm and did not report it",
  "demo_shot": "console flashes red, he waits, nothing arrives",
  "hero": "vintage_spacecraft_instrument",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 3,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 2,
   "oneimg": 2
  },
  "total": 19,
  "famous_bonus": 1,
  "sources_to_check": [
   "BBC",
   "Arms Control Association"
  ],
  "risk": "no tragedy: stress the false alarm and the sunlight-on-clouds cause",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B02",
  "lane": "people",
  "hook": "A square peg, a round hole.",
  "answer": "Apollo 13's crew built a CO2 filter adapter from bags, tape and cardboard",
  "demo_shot": "square cartridge adapts to a round socket",
  "hero": "vintage_spacecraft_instrument",
  "model_ok": true,
  "scores": {
   "visual": 2,
   "hook": 3,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 20,
  "famous_bonus": 1,
  "sources_to_check": [
   "NASA",
   "NASA oral history"
  ],
  "risk": "cartridge is procedural, partial",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B03",
  "lane": "people",
  "hook": "He drank bacteria on purpose.",
  "answer": "Barry Marshall swallowed H. pylori to prove it causes ulcers and won a Nobel",
  "demo_shot": "flask raised, drunk; microscope slide shows the bug",
  "hero": "chemistry_set",
  "model_ok": true,
  "scores": {
   "visual": 2,
   "hook": 3,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 2,
   "oneimg": 2
  },
  "total": 18,
  "famous_bonus": 1,
  "sources_to_check": [
   "Nobel Prize org",
   "NIH"
  ],
  "risk": "history only, no medical advice",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B04",
  "lane": "people",
  "hook": "He sold insulin for one dollar.",
  "answer": "Banting, Best and Collip each sold the insulin patent for one dollar",
  "demo_shot": "coin changes hands, vial lines up",
  "hero": "vintage_microscope",
  "model_ok": true,
  "scores": {
   "visual": 2,
   "hook": 3,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 2,
   "oneimg": 2
  },
  "total": 18,
  "famous_bonus": 0,
  "sources_to_check": [
   "University of Toronto",
   "Nobel Prize org"
  ],
  "risk": "ok",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B05",
  "lane": "people",
  "hook": "Marie Curie's notebooks still glow.",
  "answer": "Her notes remain radioactive and are kept in lead-lined boxes",
  "demo_shot": "a notebook in a box reads on a counter",
  "hero": "binder_notebook",
  "model_ok": true,
  "scores": {
   "visual": 2,
   "hook": 3,
   "verifiable": 2,
   "twist": 3,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 19,
  "famous_bonus": 1,
  "sources_to_check": [
   "Science Museum",
   "BNF France"
  ],
  "risk": "exact half-life wording needs two sources",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B06",
  "lane": "people",
  "hook": "A melted candy bar invented microwaves.",
  "answer": "Percy Spencer noticed a snack melting near radar equipment in 1945",
  "demo_shot": "snack melts, then a box cooks food",
  "hero": "vintage_microwave",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 3,
   "verifiable": 2,
   "twist": 3,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 20,
  "famous_bonus": 1,
  "sources_to_check": [
   "Raytheon",
   "Smithsonian"
  ],
  "risk": "candy type varies by source: use the common ground only",
  "verified": true,
  "status": "used",
  "pitched": "2026-12-05",
  "used": "2026-12-06"
 },
 {
  "id": "B07",
  "lane": "people",
  "hook": "The pigeon who saved a battalion.",
  "answer": "Cher Ami flew a message after being shot, helping save about 200 soldiers",
  "demo_shot": "pigeon flies through smoke carrying a message",
  "hero": null,
  "model_ok": false,
  "scores": {
   "visual": 1,
   "hook": 3,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 2,
   "oneimg": 3
  },
  "total": 18,
  "famous_bonus": 0,
  "sources_to_check": [
   "Smithsonian",
   "US Army"
  ],
  "risk": "no pigeon model",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B08",
  "lane": "people",
  "hook": "The bear that joined the army.",
  "answer": "Wojtek carried artillery shells for Polish troops and was enlisted",
  "demo_shot": "bear carries a crate",
  "hero": null,
  "model_ok": false,
  "scores": {
   "visual": 1,
   "hook": 3,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 2,
   "oneimg": 3
  },
  "total": 18,
  "famous_bonus": 1,
  "sources_to_check": [
   "Polish Institute",
   "BBC"
  ],
  "risk": "no bear model",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B09",
  "lane": "people",
  "hook": "The dog who waited nine years.",
  "answer": "Hachiko kept returning to a station after his owner died",
  "demo_shot": "dog sits at a station",
  "hero": null,
  "model_ok": false,
  "scores": {
   "visual": 1,
   "hook": 3,
   "verifiable": 3,
   "twist": 2,
   "fresh": 2,
   "seen": 3,
   "oneimg": 3
  },
  "total": 17,
  "famous_bonus": 0,
  "sources_to_check": [
   "Tokyo records",
   "BBC"
  ],
  "risk": "emotional-bait risk: skip",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B10",
  "lane": "people",
  "hook": "The horse that carried shells.",
  "answer": "Sergeant Reckless made dozens of ammunition trips in one Korean War battle",
  "demo_shot": "horse climbs a hill with boxes",
  "hero": null,
  "model_ok": false,
  "scores": {
   "visual": 1,
   "hook": 2,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 1,
   "oneimg": 2
  },
  "total": 15,
  "famous_bonus": 0,
  "sources_to_check": [
   "US Marine Corps",
   "Smithsonian"
  ],
  "risk": "no horse model",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B11",
  "lane": "people",
  "hook": "The dogs that ran the serum.",
  "answer": "Sled dog teams relayed diphtheria serum to Nome in 1925",
  "demo_shot": "sled team crosses ice",
  "hero": null,
  "model_ok": false,
  "scores": {
   "visual": 1,
   "hook": 3,
   "verifiable": 2,
   "twist": 3,
   "fresh": 3,
   "seen": 2,
   "oneimg": 2
  },
  "total": 16,
  "famous_bonus": 0,
  "sources_to_check": [
   "National Park Service",
   "Alaska archives"
  ],
  "risk": "Balto vs Togo credit contested",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B12",
  "lane": "people",
  "hook": "Two minutes to land on a river.",
  "answer": "Captain Sullenberger landed on the Hudson in 2009 and everyone survived",
  "demo_shot": "plane glides to the river",
  "hero": null,
  "model_ok": false,
  "scores": {
   "visual": 1,
   "hook": 3,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 19,
  "famous_bonus": 0,
  "sources_to_check": [
   "NTSB",
   "FAA"
  ],
  "risk": "no plane model",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B13",
  "lane": "people",
  "hook": "He rode a rocket sled.",
  "answer": "John Stapp survived a rocket sled stop and showed humans can take huge g forces",
  "demo_shot": "sled stops hard",
  "hero": null,
  "model_ok": false,
  "scores": {
   "visual": 1,
   "hook": 3,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 1,
   "oneimg": 3
  },
  "total": 17,
  "famous_bonus": 0,
  "sources_to_check": [
   "USAF",
   "Smithsonian"
  ],
  "risk": "no sled model",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B14",
  "lane": "people",
  "hook": "The first X-ray was his wife's hand.",
  "answer": "Wilhelm Roentgen imaged Bertha's hand, ring and bones, in 1895",
  "demo_shot": "a hand lights up as bones",
  "hero": null,
  "model_ok": false,
  "scores": {
   "visual": 1,
   "hook": 3,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 2,
   "oneimg": 3
  },
  "total": 18,
  "famous_bonus": 0,
  "sources_to_check": [
   "Nobel Prize org",
   "NLM"
  ],
  "risk": "hand is procedural, partial",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B15",
  "lane": "people",
  "hook": "They flipped a coin to fly first.",
  "answer": "The Wright brothers tossed a coin before the first powered flight in 1903",
  "demo_shot": "coin spins then glider rolls",
  "hero": null,
  "model_ok": false,
  "scores": {
   "visual": 1,
   "hook": 3,
   "verifiable": 3,
   "twist": 3,
   "fresh": 2,
   "seen": 3,
   "oneimg": 3
  },
  "total": 18,
  "famous_bonus": 1,
  "sources_to_check": [
   "Library of Congress",
   "Smithsonian"
  ],
  "risk": "no aircraft model",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B16",
  "lane": "people",
  "hook": "The first computer bug was a moth.",
  "answer": "Grace Hopper's team taped a moth into a logbook in 1947",
  "demo_shot": "tweezers lift a moth from a relay",
  "hero": null,
  "model_ok": false,
  "scores": {
   "visual": 1,
   "hook": 3,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 2,
   "oneimg": 3
  },
  "total": 18,
  "famous_bonus": 1,
  "sources_to_check": [
   "Smithsonian",
   "US Navy"
  ],
  "risk": "moth is procedural",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B17",
  "lane": "people",
  "hook": "Could you patent the sun?",
  "answer": "Jonas Salk did not patent the polio vaccine",
  "demo_shot": "vial in sunlight",
  "hero": "vintage_microscope",
  "model_ok": true,
  "scores": {
   "visual": 2,
   "hook": 3,
   "verifiable": 2,
   "twist": 2,
   "fresh": 3,
   "seen": 2,
   "oneimg": 2
  },
  "total": 16,
  "famous_bonus": 1,
  "sources_to_check": [
   "Murrow interview records",
   "March of Dimes"
  ],
  "risk": "avoid value claims",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B18",
  "lane": "people",
  "hook": "One officer stopped a nuclear torpedo.",
  "answer": "Vasili Arkhipov withheld his consent to launch during the 1962 crisis",
  "demo_shot": "three keys, one stays turned",
  "hero": null,
  "model_ok": false,
  "scores": {
   "visual": 1,
   "hook": 3,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 1,
   "oneimg": 2
  },
  "total": 16,
  "famous_bonus": 0,
  "sources_to_check": [
   "National Security Archive",
   "Bulletin of the Atomic Scientists"
  ],
  "risk": "no submarine model",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B19",
  "lane": "people",
  "hook": "He broke ribs before breaking Mach one.",
  "answer": "Chuck Yeager closed the hatch with a broom handle after a horse fall",
  "demo_shot": "broom handle slides into the latch",
  "hero": "wooden_broom",
  "model_ok": true,
  "scores": {
   "visual": 2,
   "hook": 3,
   "verifiable": 2,
   "twist": 3,
   "fresh": 3,
   "seen": 2,
   "oneimg": 3
  },
  "total": 18,
  "famous_bonus": 0,
  "sources_to_check": [
   "Smithsonian",
   "Yeager memoir"
  ],
  "risk": "ok",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B20",
  "lane": "people",
  "hook": "The dog who became a sergeant.",
  "answer": "Stubby served in World War One and was promoted for his service",
  "demo_shot": "dog salutes",
  "hero": null,
  "model_ok": false,
  "scores": {
   "visual": 1,
   "hook": 2,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 1,
   "oneimg": 2
  },
  "total": 15,
  "famous_bonus": 0,
  "sources_to_check": [
   "Smithsonian",
   "US Army"
  ],
  "risk": "no dog model",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A21",
  "lane": "object",
  "hook": "Why does a compass point north?",
  "answer": "Earth's liquid iron outer core makes a magnetic field; the needle lines up with it, and magnetic north drifts every year",
  "demo_shot": "a compass needle swings and settles as field lines flow past",
  "hero": "seadogs_compass",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 3,
   "verifiable": 3,
   "twist": 3,
   "fresh": 2,
   "seen": 2,
   "oneimg": 3
  },
  "total": 19,
  "famous_bonus": 0,
  "sources_to_check": [
   "NOAA NCEI magnetic north",
   "NASA"
  ],
  "risk": "ok",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A22",
  "lane": "object",
  "hook": "Why is it called a jerrycan?",
  "answer": "German 1930s fuel can copied by the Allies in WWII; 'Jerry' was Allied slang for Germans",
  "demo_shot": "a cutaway jerrycan filling and pouring without a spill",
  "hero": "metal_jerrycan_green",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 3,
   "verifiable": 3,
   "twist": 3,
   "fresh": 3,
   "seen": 2,
   "oneimg": 3
  },
  "total": 20,
  "famous_bonus": 0,
  "sources_to_check": [
   "Imperial War Museums",
   "Smithsonian"
  ],
  "risk": "ok",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A23",
  "lane": "object",
  "hook": "Why do clocks run clockwise?",
  "answer": "Early clocks copied the shadow of a sundial in the northern hemisphere, which moves that way",
  "demo_shot": "a sundial shadow sweeping then morphing into clock hands",
  "hero": "mantel_clock_01",
  "model_ok": true,
  "scores": {
   "visual": 3,
   "hook": 3,
   "verifiable": 3,
   "twist": 2,
   "fresh": 2,
   "seen": 2,
   "oneimg": 3
  },
  "total": 18,
  "famous_bonus": 0,
  "sources_to_check": [
   "Royal Museums Greenwich",
   "Britannica"
  ],
  "risk": "ok",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B21",
  "lane": "people",
  "hook": "A dog walk invented Velcro.",
  "answer": "George de Mestral picked burrs off his dog's fur in 1941 and copied their hooks",
  "demo_shot": "burrs stick to fur, close-up shows hooks, two strips grip",
  "hero": "burr or dog model",
  "model_ok": null,
  "scores": {
   "visual": 2,
   "hook": 3,
   "verifiable": 3,
   "twist": 2,
   "fresh": 2,
   "seen": 2,
   "oneimg": 2
  },
  "total": 16,
  "famous_bonus": 0,
  "sources_to_check": [
   "Velcro history",
   "Smithsonian",
   "Britannica"
  ],
  "risk": "check 1941 date and 1955 patent from two non-Wikipedia sources; model_ok unchecked",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "B22",
  "lane": "people",
  "hook": "Gun sights accidentally invented Super Glue.",
  "answer": "Harry Coover found cyanoacrylate stuck to everything in 1942 and shelved it, then rediscovered it in 1951",
  "demo_shot": "clear gunsight lens glued shut by a drop",
  "hero": "super glue tube",
  "model_ok": null,
  "scores": {
   "visual": 2,
   "hook": 3,
   "verifiable": 2,
   "twist": 3,
   "fresh": 3,
   "seen": 3,
   "oneimg": 2
  },
  "total": 18,
  "famous_bonus": 0,
  "sources_to_check": [
   "Eastman/Kodak history",
   "Smithsonian",
   "Science History Institute"
  ],
  "risk": "1942 versus 1951 details differ by source: use common ground only; model_ok unchecked",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A24",
  "lane": "object",
  "hook": "Bubble wrap was meant as wallpaper.",
  "answer": "Two inventors sealed shower curtains together in 1957 to make textured wallpaper",
  "demo_shot": "bubbles pop across a wall roll",
  "hero": "bubble wrap",
  "model_ok": null,
  "scores": {
   "visual": 3,
   "hook": 3,
   "verifiable": 3,
   "twist": 2,
   "fresh": 2,
   "seen": 2,
   "oneimg": 3
  },
  "total": 18,
  "famous_bonus": 0,
  "sources_to_check": [
   "Sealed Air history",
   "Smithsonian",
   "Science History Institute"
  ],
  "risk": "model_ok unchecked, bubble wrap may need a procedural model",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 },
 {
  "id": "A25",
  "lane": "object",
  "hook": "A fallen ship spring became the Slinky.",
  "answer": "Navy engineer Richard James watched a tension spring walk off a shelf in 1943",
  "demo_shot": "spring steps down a staircase",
  "hero": "slinky or coil spring",
  "model_ok": null,
  "scores": {
   "visual": 3,
   "hook": 2,
   "verifiable": 3,
   "twist": 2,
   "fresh": 3,
   "seen": 3,
   "oneimg": 3
  },
  "total": 19,
  "famous_bonus": 0,
  "sources_to_check": [
   "Strong National Museum of Play",
   "Smithsonian",
   "Britannica"
  ],
  "risk": "model_ok unchecked, coil can be built procedurally",
  "verified": false,
  "status": "candidate",
  "pitched": "2026-12-05"
 }
]
````
