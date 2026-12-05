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
