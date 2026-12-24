# Ashen Minecraft video
Real Minecraft, played and filmed by a robot. The other players are bots with their own voices. He does not have to play or speak.
**To beat:** "I Became Minecraft's Tuffest Player" (127 s). His verdicts so far: Tuffest good, a grey-block story film 0.1 out of 10 (voice 1 out of 1), Myth episode "BUT I'm really happy :3".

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
3. **World and cast.** Ready: map pack, 182 spoken lines, skins, bots (VexBot). New story: change the datapack in the world and the lines in `mailbox/myth/02_myth_voices/lines.json`. Voices are made by `vo_make.py` in `Port/mace/04_my_voice`.
4. **Film.** `ep1.py` to `ep5.py` are the five parts of Myth. `act.py` has the words the robot understands: `go`, `lookat`, `listen`, `shot`, `fly`, `rec`, `cut`, `watch`. Copy `ep1.py` and write your own scene. The film clock is virtual, so a slow computer still gives smooth pictures.
5. **Look at every take.** Is someone standing in front of the face that talks? Does a name tag cover the action? Film again. Real faults we saw: a townsman blocks Garrick's first line, too dark at night, empty walking.
6. **Cut.** `S('01c', from, to, z=[zooms], sfx=[...], txt=[...])`. Study `mailbox/myth/05_tuffest_edit/v6/edl.py` first: that is his best cut as data.
7. **Side by side** with Tuffest, 20 seconds, same size, then the whole film.

## The floor, measured in his own best cut. Go above it
53 shots in 123 s, typical 2.2 s, longest 5 s. Every shot has a moving camera, zoom 1x to 8x. 36 punch-ins, 51 shakes, 41 picture elements (cards, counters, chat lines). 107 sounds of 30 kinds, 52 per minute. Speed from 0.4x to 2.8x. Black screens and one chat line as a punchline. Loudness -14. Captions Montserrat 900, capitals, thick black edge, the spoken word yellow, one key word per line in colour.
Walking with subtitles is not an edit.

## Fight rules people will check
On the ground a sword or an axe. The mace only for a falling hit, swapped in the air. A smash needs more than 1.5 blocks of fall. Axe breaks the shield, mace follows. Full netherite with Protection IV survives a 20 block smash without a crit. Totems must be in the hand. All tables: `Kit/6 History/ChatGPT reports/L1_report.md`.

## Rebuild his best film (to learn, and because the original was lost)
`python RUN.py tuffest setup "<raw recording>"`, then `python RUN.py tuffest part 0 15`, then `python RUN.py tuffest render`. The raw recording is `Minecraft_ 1.21.11 - Singleplayer 2026-12-22 17-31-33.mp4`, 157,352,644 bytes, SHA-256 starts 6acfe333.

## Thumbnail and title
`Kit/1 Rules/13 Thumbnails and titles for long videos.md` and `Kit/4 State/MC_THUMBNAIL_PLAYBOOK.md`. His own approved ones are in `Kit/8 Examples to beat/Thumbnails he approved`. Cursed is good. Look at the strongest ones on YouTube and at the ones below 1,000 views, and know why.

## Known holes
The narration recordings and the music of Myth were never saved. Texts: `mailbox/myth/11_film_rig/cut/narr.py`. Make them again with his voice. The finished 20 minute Myth footage is only in the old chat; the robot films it again.
