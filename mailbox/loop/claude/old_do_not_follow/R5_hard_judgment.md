# R5 ferret Short, judged again against BAR.md: NOT SHIPPABLE
File sha256 43f79c9c3d1127c525c77925bab3d89b0519356f97c0f0798662e9878cff0e1b. My earlier check called the problems minor. That was wrong, and I missed four of the five below.

## Fails
| gate | time | what is on screen | fix |
|---|---|---|---|
| G5 | 0.0-2.0 s, loop | Headline "A $35 FERRET?!" and a "$35" label with cash. The narration never says 35, price or cost. | Say it in line 1 or remove it. It is the best hook you have: use it. |
| G6 | ~6.0-7.5 s | "drag this string through the metal pipe": ferret stands facing camera, no string, footage counter still climbing. | String attached and moving in every frame; she keeps moving forward. |
| G7 | 11.0 s | Two identical scientists side by side. | One scientist, or a clearly different second person. |
| G8 | 3-4 s, 12.5-19 s | Fox fills the frame; the ferret, the subject, is tiny in a corner. | Ferret big and central; fox reacts from the edge. |
| G3 | 0-3.6 s | 14-word first sentence, a flat statement, ends 3.62 s. | <= 8 words, ends <= 2.0 s. |

Passes: length 21.67 s, first change 1.2 s, 3.22 words/s, longest pause 0.86 s, -15.8 LUFS, -3.1 dB, strong loop back to frame 0.

## Also attack these
- 5.6-9.6 s: about four seconds of the same tunnel composition with only a counter changing (G9).
- "0 FT" on frame 0 means nothing to a stranger.
- 14-15.5 s: brown lumps burst onto the fox; on a phone it can read as droppings. Show dust and metal slivers, which is what it actually removed.
- "One account says she wore a diaper": Fermilab's own news page says it (news.fnal.gov/?p=63369). Drop the hedge.
- Missing and better than what is there: she was picked because she was small (15 inches), the pipes got too long for her, a "magnetic ferret" replaced her (mag.uchicago.edu/node/4267).

## Hook options to test (yours to beat; each must pass G3)
"This ferret cost 35 dollars." / "Why hire a ferret for physics?" / "A ferret fixed a physics lab." (check "fixed" against the record: she cleaned pipes, she fixed nothing, so the third one FAILS G12)

## Your next job (R6), lane B
Full CRITIC.md ledger + script word table + judge.py raw line + frame-by-frame verdicts. Do not re-render before the ledger passes check_ledger.py.
