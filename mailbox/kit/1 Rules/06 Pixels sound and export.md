# Pixels, sound and export
Sizes for 1080 x 1920. Halve them for 540 x 960. All HOUSE unless marked.

## Safe zone
- Nothing readable above y 150, below y 1498, or right of x 950.
- Hook text centre y 330 (never above 300, or Instagram's grid cuts it). Under 800 px wide.
- Caption centre y 1340. Lowest letter above y 1450.
- With this zone at least 22% of the height at the bottom stays free. That is normal.
- The hero is 40 to 60% of the height.

## Captions
- Montserrat ExtraBold, capitals. About 140 px on ShoeBilly, 129 px on fox films. Smallest capital 64 px high.
- One to three words. New card at every full stop, comma and question mark.
- Spoken word yellow (#FFE11A ShoeBilly, #FFDE1E fox), the rest white. Black outline 16% of the size, soft shadow.
- First caption is on screen in frame 0. Numbers as digits on Ashen (1870s).
- If the font file is missing, the program silently picks another. Check the first frame.

## Labels in the picture
Yellow = hook and counters, white = a fact, light blue = a plan. "?!" only on the hook, once. Dark red or olive on black is hard to read on a phone: check the contrast (4.5 to 1). A counter must move.

## Camera, light, colour
- Lens 25 to 36 mm. Average shot 1.5 to 2 s. First cut at about 1 s.
- Whip cut about 9 frames. Punch zoom 5 to 10% for 0.1 s, always on a sound. Shake only when something hits something: viewers have complained about it.
- Warm light in front, blue and purple from behind. Glow only on what really shines.
- Grade: ShoeBilly contrast 1.06, saturation 1.12. Fox contrast 1.07, saturation 1.30, gamma 1.02.
- Colour and brightness do not predict views. They make the character likable and readable. (DATA)

## Sound is built, not sprinkled
The old engine (`assemble60b_jpg.py`) makes every hit from a 62 Hz tone and every cut from noise. Nothing in it has a material. From now on: `2 Tools/sound/foley.py`, example with 48 sounds in `example_plug_sounds.py`.
1. **First the list, then the sounds.** Every touch in the film: time from the movement table, what hits what, how big, how hard.
2. A hit has five parts: contact (2 to 5 ms, bright), body (the material rings), weight (short, low), loose parts (20 to 90 ms later), room.
3. The important moment inside the sound sits on the picture frame of the contact, not the start of the file. `lead=` does that. Off by 2 frames is already wrong.
4. The same sound never twice. Second hit harder or brighter, third one hardest.
5. One film, one best sound. It is 3 to 6 dB louder than all others, and 0.15 to 0.3 s before it there is nothing.
6. Cuts have no whoosh. Movements have one, as long as the movement and loudest where it is fastest.
7. One room for everything in one place. A sound without a room floats.
8. The voice wins: other sounds drop about 7 dB under it, 20 ms fast, 140 ms back.
9. One sound joke per film that works with closed eyes (the lamp whistles innocently and stops in the middle of a note, caught).
10. An AI that cannot hear says so, checks the picture of the sound (spectrogram), times and loudness, and asks the owner to listen once.

## Sound
- Shorts: effects made in code, no music, no downloads. At most three hits per sentence. Effects drop up to 45% under the voice.
- First sound before 0.1 s. Silence before a punchline 0.35 to 0.45 s.
- Shorts -16 LUFS (plus or minus 1), long videos -14. True peak: aim for -1.5 dB, -1.0 dB is the limit that fails. If only the peak is wrong, change the gain only and copy the picture stream.

## Export
| | ShoeBilly | Fox | Long | Meowzzz |
|---|---|---|---|---|
| Size | 540x960 rendered | 720x1280 rendered, 1080x1920 delivered | 1920x1080 | from the engine |
| Rate | 60 | 60 | 30 | 60 |
| Quality | crf 16, AAC 160k | crf 20, AAC 192k | file under 400 MB | from the engine |
Environment for every ShoeBilly step: `NOFADE=1 GATE_V9=1 GATE_LEN=24 GATE_MIN_DUR=20`. NOFADE keeps the loop (difference between last and first frame 13 instead of 72).
FFmpeg 7 and newer print extra text after the loudness data. `localize.py` fixes this.

## Times to expect on 2 slow cores
Voice 5 to 10 min, stills 1 min per sheet, 8 s render about 5 min, full ShoeBilly render about 40 min, fox film 1 to 2.5 h, Meowzzz self-test 30 min.
