# ShoeBilly reference run (my Linux run of the published soda can Short, 2026-12-24)
Use it to compare your lane B run. Command form: `python tools/cycle.py sodacan <stage>`.

## Trap first
Set `NOFADE=1 GATE_LEN=24 GATE_MIN_DUR=20 GATE_V9=1` BEFORE the first stage (NOFADE was missing here at first; without it the end fades to black and the loop breaks). Without GATE_LEN=24 the old script gate fails the current published script
(wants 80-95 words; it has 69) and `all-pre` stops there. Do NOT rewrite the script to satisfy the old gate. Set it per session, not with setx.

## Results so far
| stage | result | time on 2 CPU cores |
|---|---|---|
| gate (with GATE_LEN=24) | PASS | 1 s |
| lines | 7 lines, 69 words, estimate 27.4 s (estimate only) | 0 s |
| voice | PASS, all lines WER 0.0, real length 20.93 s | 601 s |
| words | 69 aligned, 0 interpolated | 30 s |
| plan | 647 frames at 30 fps; t_ans 2.08 s, t_snap 3.86 s | 0 s |
| stills (12) | PASS | 55 s |

Setup note: on Linux Python 3.13, requirements/venv_tts.txt fails (numpy==1.26.4 conflict) and setup.py falls back to a direct install; the stages above ran on that fallback.

## Finished result (02:17 UTC)
Full render about 37 min on 2 cores with other jobs running. Final 21.57 s, 1294 frames, -16.0 LUFS, peak -1.4 dB, all gate60 checks PASS with the settings above. judge.py: only G3 fails (hook 11 words, ends 3.12 s), same as the published file. End-to-start difference 13.5 with NOFADE=1, 71.9 without.
