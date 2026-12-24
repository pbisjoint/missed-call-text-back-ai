# Rules for every video
Last full rewrite: 24 December 2026. One rule stands in one place only.
Tags: **OWNER** = his order. **DATA** = measured on our own videos. **HOUSE** = our choice, works, not proven best. **GUESS** = test it.

## The order of work (never skip, never swap)
1. **Topic.** True, showable, a stranger gets it muted, the answer surprises. Not used before (`4 State/RESULTS.csv`, `topic_queue.md`).
2. **Facts.** Two opened sources, at least one original record. If sources disagree, write around it. One source only = leave it out (example: the ferret's diaper).
3. **Script.** Read aloud. Cut at least 10% of the words. One joke. Every sentence has a picture.
4. **Voice.** Make it now and measure it. The picture is cut to the voice, never the other way round.
5. **Stills.** One sheet, no captions, 6 or more moments from the first 7 seconds and the end.
6. **Review of the stills.** Can you tell what happens with captions covered? If not, do not render.
7. **Render, then sound and captions.**
8. **Measure.** `python "2 Tools/judge.py" video.mp4 --json judge.json`, then look: one frame every 0.5 s for the first 7 s, then every 1.5 s. Look at strips (0.3 s before and after), not single frames: whip cuts look broken on one frame.
9. **Red team.** Ten reasons a stranger swipes, ranked, with timestamps. Fix the top three.
10. **The owner says yes.** No yes, no post.
11. **Read the result** at 3 days and 7 days. Change ONE thing next time.
12. **Write it down** and save the kit.

## Gates for every Short (one FAIL = not finished)
| Gate | Limit | Tag |
|---|---|---|
| G1 Length | 25.0 s or less | DATA |
| G2 First change of picture | by 2.0 s | DATA |
| G3 First sentence | 8 words or fewer, over by 2.0 s, opens a question | HOUSE |
| G4 Pace | 2.9 words per second or more, no pause over 1.0 s | DATA |
| G5 Promise paid | every headline, label and number on screen is spoken or shown | HOUSE |
| G6 Said = seen | whatever is named is on screen while it is named | HOUSE |
| G7 Continuity | nobody and nothing doubles, vanishes or appears without a reason | HOUSE |
| G8 Subject is king | the story's subject is the biggest thing; a mascot never covers it | HOUSE |
| G9 No dead time | nothing frozen over 0.6 s, no shot over 4 s without something new | HOUSE |
| G10 Sound | -16 LUFS plus or minus 1, true peak -1.0 dB or lower (aim for -1.5) | HOUSE |
| G11 Phone | see the safe zone in file 06; smallest capital letter 64 px high | HOUSE |
| G12 Facts | two sources each, with links and dates | HOUSE |
| G13 Second 3 to 7 | the hero ACTS OUT the answer. No personal name, brand, date, place name, chemical word or backstory before second 7 (the everyday word for the object itself, "plug", "octopus", is fine), spoken or written | OWNER and DATA |
| G14 First frame | the hero whole, large, already moving, the problem already happening | DATA (one video) |
| G15 Tail | the video ends 0.4 s or less after the last word, unless the picture still pays off a joke | DATA (8 videos) |

Why G13 is the most important: in all 8 Shorts we measured, more people left at 3.9 to 5.1 s than just before it. The typical loss from 3.9 to 6.3 s was 15%, more than in the first 1.5 s.

## Decisions
- Every video has a decision list: what, three real options, why this one, the best case against it, and a number that would prove it wrong. A link counts as evidence only if that page says something about this choice. Otherwise write "judgment".
- Killing weak options you never believed in is not judgment.
- Your own favourite may score 13 of 15 at most, with two flaws named.
- Never write that a rule is "proven". Our samples are small.

## When something is good
Write the fault list anyway. Our best video (manhole covers, 31,899 views) loses 19% in 1.5 s because its first frame is an empty road.

## ONE SENTENCE FIRST (24 December 2026)
Two AIs wrote a story, a sketch, faces and dozens of thumbnails for a long video ("Gerald") that the owner had never chosen. His answer: "wtf is that Gerald thing".
Every new idea of ours goes to him as ONE sentence that a stranger understands. He says yes, then it gets built. No answer is not a yes. Small tests for a video he already wants are fine.

## HIS FILES FIRST (OWNER, 24 December 2026: "why the fuck were those styles allowed and why the fuck it doesn't match any of my files")
An AI ordered a sketch with grey blocks as people and sent it to him, although his skin, map, cast skins, finished edits and approved thumbnails were all there.
- Every Ashen or Minecraft picture or video uses HIS material: his Ashen skin, the real cast skins, his map or real game footage, the look of his Tuffest Player edit and his approved thumbnails. Meowzzz: his engine and his sample recordings. ShoeBilly: his finished Shorts.
- Before work starts, write the list: which of his files is used for character, place, picture, cut, sound, words. An empty line means stop and look for the file.
- Never shown to him: grey blocks, placeholder people, invented looks. Rough tests stay between the AIs.
- Last check: put it between three of his own videos or pictures. If it looks like a stranger, it goes back.
- The wild lane (rule 11) is for IDEAS. It is no permission to leave his look or ignore his files.
- Every new idea starts from the numbers of his own three accounts, then rivals.
