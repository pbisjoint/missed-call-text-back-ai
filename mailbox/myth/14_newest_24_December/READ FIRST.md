# Minecraft videos: the newest truth, 24 December
This beats every older Minecraft guide, plan and kit file. It comes from the Minecraft chat, which worked on Myth all day on 24 December.

## Where Myth stands
1. Episode version 1, 20:25, had fights with Myth used like a sword. He rejected it.
2. Version 2, 20:05, had sword fights on the ground. He rejected the armor and the hidden health.
3. Version 3, 20:11, everyone with real visible armor and 20 HP. Sent to him on 24 December as `Myth episode upload.mp4`, with raw footage zips and a full quality master in pieces. He then gave the list below.
4. **Version 4 is FINISHED: 20 min 10 s, 24 December, 23:54 UTC, files are cards in his Minecraft chat (`Myth episode upload.mp4`, 4 raw zips, 6 full quality parts with a join file).** He has not said anything about it yet. That chat owns the Myth episode, do not make a second Myth. All its programs are in this folder now (108 code changes put on top in the same order, camera mod compiled, sword fight tested in the real game).
If the files are on his PC, look in Downloads for `Myth episode upload.mp4`, the raw zips and the `.part` files.

## His words, in order
- "Try this do not make chat dialogues so they don't type in chat ... And then you add the voices. Lock tf in!"
- "Yo try this: you play and make the episode yourself! So now raw footage from you too"
- "Bro wtf SON ToT what is this logic mace for normal hits not smashing"
- "Also better research on mc pacing, sound effects, when to put humor everything bro"
- "BUT I'm really happy :3"
- "Also research all damage armor and how to PvP bro ToT"
- "Bro u were playing like LT6 TwT"
- "Also tf is this armor choice ToT and also research PvP and why nobody has so much hp with no armor and also now research top Minecraft YouTubers, many ways how they got their video to the right audience!!!"
- "Bro and why the guards no armor are we fr and nobody stopped fighting midway"
- About your Gerald clip: "explain this that came from an ai using your files"
- "Son why tf u killing your own allies ToT also why are potions stacked also why mace smash played when nobody didn't hit me also slow motion the pip death. Also one more thing: in the background of like only a few scene as well as watching me under view in darkness, an invisible player with netherite armor, full amethyst flow armor trim watching. Btw movement also too robotic like so smooth for combat? Should be more but HUMAN (research!)"
- "Also btw when falling and randomly teleporting back up why not show use ender pearl plus why mace do no damage from nobody"

## Rules that follow from them
**Fighting**
- The ground weapon is always a sword. A mace is only for coming down on someone after a real fall. With its slow swing a mace on the ground hits 0.6 times a second, a sword 1.6 times.
- Sword style: stay at the edge of reach, strafe with changing side and length, W-tap or S-tap after a hit, crits that land as the swing is full, jump when hit, pot and gapple when low.
- Human, not a machine: aim comes in flicks that overshoot a little and correct, small hand shake, reaction time, uneven strafes, missed swings, looking around between fights. Perfectly smooth aim and even timing look robotic. Look the numbers up before you build it, then compare your clip with real PvP clips side by side. **The cause in the code, the numbers and how to build it: `HUMAN MOVEMENT.md` beside this file.**
- An opponent keeps fighting until he dies. He never stands still when you are low.
- A smash sound plays only when a smash hits, and the hearts drop at that moment. A mace that hits does real damage.
- Falling and coming back up needs a reason on screen: throw an ender pearl and show it. No teleports, no item wipes between scenes.

**Armor, health, items**
- Everybody has 20 HP. No hidden armor numbers, no hidden resistance, regeneration or immunity. Strength someone gets comes from a potion you see.
- Everybody wears a full visible set that fits the rank: guards iron, elites better, bosses netherite, townspeople simple. Trims on all armor. Feather Falling on all boots. Nothing marked unbreakable. No enemy shields. Totems for some enemies. Elytra only late.
- The hero wears one matching set in every shot. Check helmet and leggings in every take: they broke or were pushed out of the slot in five takes.
- Enemies and friends never look alike. Enemies: iron with red trim. **Name tags stay as the game shows them. His words, 24 December: "Don't color nametags cuh keep it vanilla… (almost)"**. The armor alone tells the sides apart. The elite guards had diamond with orange trim like the hero, so it looked as if he killed his own team.
- Potions are never stacked. One per slot, like a real kit.
- Food bar full in every scene, otherwise he can't sprint. A refill command once pushed the steak out of the hotbar and four scenes had to be filmed again.

**Story and picture**
- Nobody types in chat. Voices speak, with captions.
- Deaths that matter get slow motion, Pip's first of all. His last words must really play: he walked off the stage once and they were lost.
- The watcher: in only a few scenes, far in the background or in the dark while the hero looks away, a player you cannot see except for a full set of netherite armor with amethyst flow trim, standing still and watching. Never explained, never announced.
- Cut dead time: hiding, staring at walls, walking without a reason, hunting the last mob.
- A joke's sound comes a beat after the punchline. Half a second of quiet before a big reveal.
- Particles right in front of the camera become big pink squares. Check every frame for them.
- Voice lines vanish when the speaker is too far from the camera. Compare the list of lines with the finished video.
- Pick skins of real style and variety. "They all so generic gng" was his answer to made-up ones.

**Getting it seen** (research of 24 December, full text in this folder)
- One story over many videos, the same faces every time, one promise you read in a second.
- Show what the title promises within 30 seconds. End on something unfinished and name the next episode. Cut three Shorts out of the best fights and link them.
- Say it is a scripted story and that the other players are VexBot bots. Credit the music.

## 25 December: things fall, one sees far, everybody has his own face
Who dies loses his things, and they stay on the floor long enough to see them. View distance 12. Grub keeps his face, the others get different ones, IsraelMe is default Steve. `act.py` does it by itself in `foe`, `spoils`, `skin`. The scenes with the trainer: `lesson.py`, the three drills and the end against Grub: `drills.py`, "Apple. Pearl. Running. Nope.": `tries.py`. The table with the reasons stands in `1 ASHEN MINECRAFT VIDEO.md`.

## The newest programs
`Film rig 24 December` is yesterday's rig with every program change of 24 December put on top, in the same order. Everything compiles. New or changed most: `act.py` (sword fighting), `patch_gear.py` and the datapack (armor for 54 roles), `full.py` (films all 13 chapters with a saved world before each), `reshoot*.py`, `tc.py`, `mt.py`, `cut/epi.py` (the cut list), `cut/eng.py`, `cut/mix.py`, `cut/patch.py`.
Not in it: the 24 December footage, the 21 extra narration recordings, and the list `cut/extra.json` with voice lines the camera missed (it starts empty, `extra.py` makes it from new footage). Version 4 changes after 22:24 his time are not in it either.

## Tested on 24 December, 22:42 his time
`rig.py setup` from zero, then the real game: a sword fight against four husks (crits, sprint hits, sweeps, hearts really drop, golden apple when low) and a line-up of 8 roles, all 20 HP and full armor. Pictures in `proof`. The elite guards' red-trim iron and the green and red name tags (taken out again on 25 December, he wants them white) were added after version 3 from his newest words. Green was seen in the game, red names not yet: look at them in the first real battle.
Seen and not good yet: at night the fight is too dark, and the view turns like a machine.

## New in version 4 (24 December, evening)
- **Falling and coming back up is always a visible ender pearl:** pearl in the hand, throw, landing. Never a bare teleport. In the cut the throw and the landing run at real speed, the flight 2.6 times faster (`act.py` `pearl`, `cut/epi.py` `pearl()`). His question was "why not show use ender pearl".
- **A mace sound only when the mace hits.** The story pack played the smash sound for misses too: 44 sounds, 4 real hits. That was "why mace do no damage from nobody". A miss now cracks stone, a hit takes about 5 hearts, and every third leap of Nobody hits (`act.py`, `boss`).
- **One potion a slot,** also in chests and death drops. An old saved world can still carry stacks: look at the hotbar in every take.
- **Pip's death in slow motion:** meant to be filmed with 120 pictures a second from a close second camera (`re9.py`, see the last line of this page). He dies when the King really lands, not while he is still 8 blocks up.
- **The watcher:** invisible, only netherite armor with amethyst flow trim, no words about him (`watcher.py`). Check with your own eyes that he is in the picture. The program said yes in five scenes, he was visible in one. In the hut he was put into the pictures afterwards from the same camera (`wp/`).
- **Human hand:** in the camera mod itself (`hum`, `Cam.java` `hand()`), late eyes, quick flicks, tremor. Fingers too: keys change late and stay down (`act.py` `fingers`). A panic throw needs `hum=False` for a moment, otherwise he turns too slowly.
- A fight that runs for minutes without a totem pop: the hits do not hurt. Look at the numbers after 60 s, not after the take.
- Change something in `mod/src/film/*.java`: `python mailbox/tools/build_cam_mod.py <minecraft folder>`, needs a JDK 21.
- **Where the sound is:** `raw/<clip>.mkv` is silent, always. The real sound of the game lies beside it as `raw/<clip>.s16` (44100, stereo, 16 bit). `cut/mix.py` reads it by itself. By hand: `ffmpeg -f s16le -ar 44100 -ac 2 -i raw/x.s16 -i raw/x.mkv -map 1:v -map 0:a -c:v copy -c:a aac x.mp4`. Empty or suddenly mute? Sound files are missing: `RUN.py minecraft soundfiles`, then stop, start, film again. `film` checks every take by itself.
- **`g.put(fps=120)` alone does nothing.** The camera mod reads `fps` only together with `virt=True`. `re9.py` (Pip's death) has this fault: look at the finished scene before you call it slow motion. Right: `smash_side.py`.
