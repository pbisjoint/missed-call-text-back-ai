# BAR: the new minimum for every Short (ShoeBilly and Ashen)
Set 2026-12-24. 13 gates (G13 added the same day: it was a standing rule I had left out). "Good" is not a pass. A video ships only when every gate passes AND the critic pass (CRITIC.md) is done.

## Where the numbers come from (read this before trusting them)
- 20 published ShoeBilly Shorts, YouTube data for the last 29 days, each file measured with tools/judge.py and transcribed.
- Small sample, many things tried, newer videos are also shorter. These are strong rules to TEST, not laws. Never say "proven".
- Ashen (fox) videos have 0-39 views. No fox-specific rule can be derived yet. The same gates apply provisionally.

| split (19 videos with a 5 s retention score) | % watched (median) | relative retention at 5 s |
|---|---|---|
| length <= 25 s vs longer | 86 vs 66 | 0.50 vs 0.36 |
| first scene change <= 2.2 s vs later | 92 vs 67 | 0.51 vs 0.37 |
| longest pause <= 1.0 s vs longer | 82 vs 65 | 0.48 vs 0.37 |
| speech >= 2.9 words/s vs slower | 84 vs 78 | 0.49 vs 0.39 |

Colour, brightness and saturation did NOT predict anything. The best video (Manhole, 31.9k views) is dark and plain. What it has: a 5-word question everyone recognizes, over by 1.5 s, then a physical demonstration of the answer. Copy that, not its look.

## Gates (any FAIL = not shippable)
| gate | limit | basis |
|---|---|---|
| G1 length | <= 25.0 s | data + house rule |
| G2 first scene change | <= 2.0 s | data |
| G3 spoken hook | first sentence <= 8 words, ends <= 2.0 s, opens a gap (question, or a claim that begs "how?") | judgment from the top videos (correlation alone is weak) |
| G4 pace | >= 2.9 words/s; no pause > 1.0 s | data |
| G5 promise paid | every headline, label and number on screen is SPOKEN or visibly explained | R5 failure ($35) |
| G6 said = seen | anything the narration names is on screen while named, every frame of it | R5 failure (string) |
| G7 continuity | no duplicated character or prop, nothing appears or vanishes without cause | R5 failure (two scientists) |
| G8 subject is king | the story's subject is the clear focus in every shot about it; a mascot never covers it | judgment, R5 |
| G9 no dead time | nothing frozen > 0.6 s; no shot > 4 s without new information; two frames 1 s apart never look the same | data (weak) + judgment |
| G10 sound | -16 +/- 1 LUFS, true peak <= -1.0 dB (master at <= -1.5) | house rule |
| G11 phone | nothing important below y 1498, right of x 950, above y 150; smallest text readable on a phone at arm's length (cap height >= 64 px at 1080x1920) | house rule + judgment |
| G13 second-4 rule | 3 to 7 s: the hero ACTS OUT the answer (visible before and after). No name, date, place, chemical or backstory before second 7, spoken or written. No near-still or empty-centre shot in 3-7 s | owner's standing rule (state/jobs) |
| G12 facts | every claim has 2 sources, at least 1 primary, URL and date logged; no hedge words when a primary source confirms | house rule |

Machine-checked: G1, G2, G3 (length part), G4, G9 (frozen part), G10. Run `python tools/judge.py <video>` and paste the raw line. All other gates need frames: one frame every 0.5 s for the first 7 s, then every 1.5 s, each with a written verdict.

## Targets after publishing (7 days)
stayed to watch >= 65% | relative retention >= 0.70 at 1 s and >= 0.65 at 5 s | drop between 4 s and 6 s <= 10 points. Below target = write what you would change and test ONE change at a time.

## Outside facts to respect (check them again yourself, with dates)
- "Stayed to watch" = share of viewers who stayed past the first seconds (support.google.com/youtube/answer/9314355).
- Since 2026-10-01 Shorts recommendations push original content harder (TeamYouTube post, Creator Insider).
- Monetization excludes template-made content that looks mass-produced (support.google.com/youtube/answer/1311392). A fox series with one template is exposed to this. Vary structure, set and demonstration per video and say how.
- Third-party "benchmarks" contradict each other (some say 30-45 s is ideal). Do not import them over our own data without a test.

| G14 frame 0 hero (added 24 Dec) | hero object whole, large and already moving in the first frame; not cropped by an edge, no empty set | Manhole lost 19% by 1.5 s with an almost empty frame 0 (one video, judgment) |
| G15 tail (added 24 Dec) | at most 0.4 s after the last word unless the picture is still delivering the gag | last word ends 1.0-2.0 s early in 8 of 8 measured Shorts (judgment) |
