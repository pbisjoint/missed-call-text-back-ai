# Ashen Minecraft video
Real Minecraft, played and filmed by a robot. The other players are bots with their own voices. He does not have to play or speak.
**First read `mailbox/myth/14_newest_24_December/READ FIRST.md`.** It holds his newest words about fights, armor, health, potions, allies, human movement and the watcher. It beats everything older, this page too.
**To beat:** "I Became Minecraft's Tuffest Player" (127 s) and Myth version 4 of 24 December (20:10, `Myth episode upload.mp4`: human hand, pearls, slow motion, watcher; he has not judged it yet). His verdicts so far: Tuffest good, a grey-block story film 0.1 out of 10 (voice 1 out of 1), Myth version 1 "BUT I'm really happy :3", then a list of faults after each version. All of them are in that file.

## Do it, step by step
```
python RUN.py minecraft setup                 # game, mods, world, cast, voices, sounds. 1 to 10 minutes. Every file is checked
python RUN.py minecraft start                 # with a screen, or with no screen at all, it finds out by itself
python RUN.py minecraft film ep1.py           # films chapter 1 into raw/
python RUN.py minecraft photo 01c 9 look.jpg  # look at it
python RUN.py minecraft cut my_cut.py out.mp4 # picture, captions, zooms, sounds, loudness, one finished file
python RUN.py minecraft fresh                 # new copy of the world, before every new take of chapter 1
```
1. **Idea.** Read `Kit/4 State/HIS THREE ACCOUNTS.md` and `Kit/4 State/topic_queue.md`. What works on his channel: a clumsy, naive accident in a world people know ("I Accidentally Misclicked on The Unstable SMP", 4,429 views). Not lore. Write ten, keep one. Decide the ending first.
2. **Script.** Goal, obstacle, action, result in every scene. What is at stake by second 15, first real joke by second 60. He says odd things as if they were normal: "It's a very healthy server." "That shield is named Keith."
3. **World and cast.** Ready: map pack, 182 spoken lines, skins, bots (VexBot). New story: change the datapack in the world and the lines in `mailbox/myth/02_myth_voices/lines.json`. Voices are made by `mailbox/myth/14_newest_24_December/vo_make.py` (first set `VO_FOLDER` to `<minecraft folder>/myth/vo`, needs chatterbox-tts, faster-whisper, librosa).
4. **Film.** `full.py` films all 13 chapters of Myth and keeps a copy of the world before each one. `ep1.py` to `ep5.py` are its five parts, `test_pvp.py` is a short sword fight to try the fighting. `act.py` has the words the robot understands: `go`, `lookat`, `listen`, `shot`, `fly`, `rec`, `cut`, `watch`. Copy `ep1.py` and write your own scene. The film clock is virtual, so a slow computer still gives smooth pictures.
5. **Look at every take.** Is someone standing in front of the face that talks? Does a name tag cover the action? Film again. Real faults we saw: a townsman blocks Garrick's first line, too dark at night, empty walking.
6. **Cut.** `S('01c', from, to, z=[zooms], sfx=[...], txt=[...])`. Study `mailbox/myth/05_tuffest_edit/v6/edl.py` first: that is his best cut as data.
7. **Side by side** with Tuffest, 20 seconds, same size, then the whole film.

## Learned on 25 December (tested in the real game)
- **He talks in 29% of Tuffest: 96 words in 127 s.** The fights speak. A text that runs through the whole film kills it. Lines of 5 to 9 words, short forms (I'm, that's, can't), nothing "written". While the big hit falls nobody talks.
- **From his own eyes the mace hit is invisible** (0.1 s enemy, then floor). `python RUN.py minecraft film smash_side.py`: the hit from outside, 120 pictures a second, nothing forced (3 takes, 3 real kills, usually two jumps). Show the last second four times slower. `HURT=9` in front of the command is the staged version, only for stories that say they are scripted.
- **Show the score as a thing in the world, not as text.** `grub_wall.py`: the enemy hangs up every sword he won. `wall(g, 3)` before a fight. Its last scene `back` is the ending: "GrubTheGrub joined the game", he turns round, there he stands.
- **Sound:** `film` says after each take whether the game's sounds are really in it. Silent or suddenly mute: `python RUN.py minecraft soundfiles`, then stop, start, film again. A game with only a part of its sound files goes completely mute after about a minute.
- Slow motion needs both words: `g.put(virt=True,fps=120)`. With `fps` alone nothing happens and nobody says so.
- An enemy that is hurt runs away and eats. For a planned hit take his apple away first (`clear <name> minecraft:golden_apple`).
- Look at the background before you film: the forge (-614 69 62) has village, tower, cliff and sky, the arena is grey wall and noisy floor.

## His three corrections of 25 December: loot, view distance, skins. Built in and tested in the real game
He watched the fight against Grub and missed three things. All three come by themselves now when you bring an opponent in with `g.foe(...)`:
| He missed | What it was | Now |
|---|---|---|
| Things on the floor when somebody dies | The story pack keeps everybody's things (`keep_inventory true`) | `foe` switches it off. `bag=['diamond_sword']` puts our sword into the enemy's bag. After the kill `g.spoils('diamond_sword')`: he watches it fall, looks at it for one second, walks there, picks it up |
| Seeing far | view distance 5 | 12, always. From the forge: 5 shows no castle, 9 half of it, 12 all of it, for the same speed. Picture: `proof/view distance 5 9 12 16.jpg` |
| Other faces | bots got the wrong skin | `g.skin('IsraelMe','wide/steve')` or a 64x64 png. **Never trust the name:** with internet a bot wears the skin of the REAL account of that name (IsraelMe came blond with sunglasses), and our fox pack turns all 18 default skins into the fox |

**Four more faults that nobody had seen, found while testing, all repaired:**
- After 30 s of fighting it was night: the story turns its clock 16 times too fast. After 20 s the whole town came and hit him too. Open lava lies 9 blocks beside the forge: it killed the fox and burned the loot, it has an iron grate now.
- `armor(g, prot=0)` left the hero naked and said nothing. Now it works, and it stops with an error when the game refuses.
- The arm needs a third of a second for a mace hit. The sword was back in the hand at once, so nobody ever saw the mace strike. `smash` waits now.
- The changed rules stay in the world. Before you film story chapters again: `python RUN.py minecraft fresh`. It waits now until the game has saved and closed. Before 25 December, 11:00 UTC, it deleted the world while the game was still writing: half a world stayed, with forest where the forge is. The same after a setup that broke off: `setup` sees it now and makes a new one.
- A film that was stopped in the middle left its camera hanging in the air, and the next one was filmed from up there without a word. Every film starts with his own eyes now.

**The trainer film ("I Mastered The Minecraft Mace"): `python RUN.py minecraft film lesson.py lost | armor | watch | comes | demo | gift | cold | final`.** `watch`: one second of somebody looking down at the first fight from Grub's wall, no name. `comes`: IsraelMe drops down from there, right in front of the fox. Pictures: `proof/trainer_comes.jpg`. Grub wins and takes our sword, IsraelMe shows one huge smash, he throws us his mace, the opening picture, the fox beats IsraelMe. `armor`: the second fight in diamond, win or loss, both real (2 of 2 won). Nothing in it is forced. Pictures: `proof/lesson.jpg`. His own fights with VexBot: a bot with a mace and wind charges on `preset hard` really jumps and smashes by himself.
**The three drills and the end: `python RUN.py minecraft film drills.py up | still | moving | grub`.** Each drill fails first and works then, the trainer nods with two sneaks. `grub`: the miss, the win, then our own sword (it is called "My Sword") on the floor and back in the hand. Pictures: `proof/drills.jpg`. Every clip has a small `raw/<clip>.json` with the picture numbers of launch, top and hit.
**Three more ways to lose, one second each ("Apple. Pearl. Running. Nope."): `python RUN.py minecraft film tries.py`.** He eats and Grub leaps in behind him; he throws a pearl, breathes out, and Grub's own pearl lands behind him; he runs, looks back, stops too early; Grub stands at the full wall and shakes his head. Two minutes, then `raw/four_words.mp4` is the finished cut with the game's own sound (`tries.py cut` makes only the cut again). Pictures: `proof/tries.jpg`.
**One score in the whole film.** The swords on the wall are iron, like the one he loses, and their number comes from what was really filmed: film `lesson.py armor` BEFORE the others. Did he win it, `raw/armor.json` says so and every later scene hangs one sword less and writes ME 1. In a scene of your own: `score(g,n)`, not `wall(g,n)`. Until 25 December the trainer scenes had diamond swords and always five.
- **A bot with ender pearls throws one after you by himself** when you are 25 blocks away, about one second later, and lands four blocks behind you. Put them into his bag: `item replace entity <name> hotbar.3 with minecraft:ender_pearl 3`.
- **In diamond armor one hit of Grub costs half a heart,** a defeat takes half a minute. For a quick one let him beat the fox down first, camera off (`beat()` in `tries.py`), then film.
- **Pop-ups** ("Update available" of the bot mod, "New recipes unlocked!") lay over shots out of his own eyes. The camera mod clears them since 25 December, 14:16 UTC. An older `film.jar` does not: `setup` again.
- **Test every new scene once in a fresh game.** An old game hides faults: opponents that walked off, pop-ups, things left in the bag.
- **Never use a picture after the fox's death:** the game loads him anew and shows "Loading terrain" for one or two pictures. The number stands as `dead` in the json.

**How the mace really works, measured on 25 December (48 jumps, 8 flights at a running man):**
- **Throw the wind charge first, jump one tick later: 11 blocks** (9 while running). Jump first, then throw: 6 (5.5). Jump two ticks too early: 3. In programs: `g.smash(..., high=True)`. From that height one hit killed a man in full iron with 20 HP every time in the drills (7 of 7). Grub drinks and eats, he took one or two.
- **A man who runs AWAY, started 4 blocks behind him: 4 of 4 hit. Running towards you: 0 of 4**, you fly over him and nobody can turn round in the air. Good for a miss that looks honest.
- A bot walks at once with `vexbot control <name> move forward` and `look <yaw> 0`. `vexbot goto` needs seconds and sometimes never starts.
- The stone floor of the forge ends 4 blocks east of its middle. It is one step down, and no bot comes back up.

## Story rules for every long video (from the chat that made Myth, 25 December)
1. The impossible thing is on the screen in the first 10 seconds. 2. Ashen says what he wants by minute two. 3. One clock, heard at least three times, or no clock. 4. The villain gives his reason before the last fight. 5. Scenes join with "so" or "but", never with "and then". 6. List every set-up with its pay-off time. No pay-off, no set-up. 7. The narrator never repeats what was just said or shown. 8. Never more than 10 seconds of fighting without a line or a visible change. 9. A death gets a promise before it, one line from Ashen after it, then silence. 10. Directions are shown, not spoken. 11. Every lead is recognisable in a frozen picture on a phone: one shape, one colour, caption in the same colour, no helmet, the rest of the armor on. 12. The crowd stays plain townsfolk, nobody copies a lead's animal head. 13. Show the fox from outside at the hook, at big moments and at the end. 14. Script table (voice, picture, seconds) before filming, then one read as a Minecraft player: does anything make no sense?

## The floor, measured in his own best cut. Go above it
53 shots in 123 s, typical 2.2 s, longest 5 s. Every shot has a moving camera, zoom 1x to 8x. 36 punch-ins, 51 shakes, 41 picture elements (cards, counters, chat lines). 107 sounds of 30 kinds, 52 per minute. Speed from 0.4x to 2.8x. Black screens and one chat line as a punchline. Loudness -14. Captions Montserrat 900, capitals, thick black edge, the spoken word yellow, one key word per line in colour.
Walking with subtitles is not an edit.

## Fight rules people will check
Everybody has 20 HP and visible armor. Enemies wear red-trim iron. Name tags stay white like in the normal game (his words: "Don't color nametags cuh keep it vanilla"). On the ground a sword or an axe. The mace only for a falling hit, swapped in the air. A smash needs more than 1.5 blocks of fall. Axe breaks the shield, mace follows. Full netherite with Protection IV survives a 20 block smash without a crit. Totems must be in the hand. All tables: `Kit/6 History/ChatGPT reports/L1_report.md`.

## Rebuild his best film (to learn, and because the original was lost)
`python RUN.py tuffest setup "<raw recording>"`, then `python RUN.py tuffest part 0 15`, then `python RUN.py tuffest render`. The raw recording is `Minecraft_ 1.21.11 - Singleplayer 2026-12-22 17-31-33.mp4`, 157,352,644 bytes, SHA-256 starts 6acfe333.

## Thumbnail and title
`Kit/1 Rules/13 Thumbnails and titles for long videos.md` and `Kit/4 State/MC_THUMBNAIL_PLAYBOOK.md`. His own approved ones are in `Kit/8 Examples to beat/Thumbnails he approved`. Cursed is good. Look at the strongest ones on YouTube and at the ones below 1,000 views, and know why.

## Known holes
The narration recordings and the music of Myth were never saved. Texts, all 63 lines: `mailbox/myth/14_newest_24_December/film_rig/vo/narr.py`. Make them again with his voice. The finished Myth versions and the raw footage were sent to him in the old Minecraft chat; look for `Myth episode upload.mp4` in his Downloads. The robot can film all of it again. The human hand, the ender pearl, Pip's death and the watcher are programmed now (version 4), all in `film_rig`. Test of a whole fight with one command: `python RUN.py minecraft film duel.py`.
