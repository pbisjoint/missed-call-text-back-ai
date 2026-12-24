# CRITIC: research everything, attack every decision (owner's order, 2026-12-24)
The owner's words: research about all and deeper, criticize micro, nano, massive and all decisions.
A report without this is graded FAIL, however good the video looks.

## Four sizes of decision
| level | what counts | minimum per video |
|---|---|---|
| nano | one word, pixel size, colour, font, frame, cut point, pause, sound level | 30 |
| micro | one shot, one script line, one sound, one label | 12 |
| mid | topic, hook, ending, title, structure, cast | 6 |
| massive | slot, cadence, series, platform, what the channel is | 2 |

## One ledger line per decision (JSON Lines, file loop/gpt/<job>_ledger.jsonl)
{"id":"N01","level":"nano","decision":"...","options":["A","B","C"],"evidence":[{"type":"url","ref":"https://...","accessed":"2026-12-24"},{"type":"measured","ref":"feats.json: first_change_s 1.2"},{"type":"judgment","ref":"why I think so"}],"chosen":"A","why_not":"B because..., C because...","attack":"the strongest case that A is wrong, at least 8 words","proves_wrong":"a measurable result with a number","check_by":"2027-01-02"}

## Rules
1. At least 3 real options. "Do nothing" counts once, straw men do not count.
2. "judgment" is allowed evidence but must be labelled, and no mid or massive decision may rest on judgment alone.
3. Research before each video: at least 8 different sources, at least 2 primary (official or original record), at least 2 that disagree with each other. Log every search query.
4. Script: a table with EVERY word: cut test (does meaning survive without it?), and keep or cut.
5. Every shot: what is new, where the eye goes, what a stranger thinks in that second.
6. Red team after render: 10 reasons a stranger swipes, ranked, each with a timestamp. Fix the top 3, or say exactly why not.
7. Attack your own past calls too. Say what you got wrong last time and what changed.
8. Never invent a number, a source or a test result. Unknown is written UNKNOWN.
9. Check the file: `python tools/check_ledger.py loop/gpt/<job>_ledger.jsonl`, paste its output. It only checks form. I check substance and reject hollow attacks.
