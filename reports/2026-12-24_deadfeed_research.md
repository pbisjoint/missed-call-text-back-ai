# Dead-feed research and Ashen revival, 2026-12-24 (chat session)

## Own data (Zapier youtube_get_report, channel UCOHZFVF2mzJrue9RUa42kqg, run 2026-12-24)
Views by traffic source:
| window | SHORTS feed | per day | channel page | search |
|---|---|---|---|---|
| 10-01..10-25 | 191,065 | 7,643 | 42,219 | 8,813 |
| 10-26..11-30 | 22,670 | 630 | 11,685 | 2,316 |
| 12-01..12-23 | 499 | 22 | 1,060 | 281 |
Daily total views: 7k-36k through 10-20, under 1k from 10-24. BUT 3,167 / 6,605 / 2,481 on 11-03..05 and 2,894 / 7,461 / 7,526 on 11-13..15.
Uploads stopped 10-20..10-29, so part of the 10-24 fall is simply no new videos; the ones after the gap then did poorly.
Long video "I Accidentally Misclicked on The Unstable SMP" (dJ_LwvrV7QA): 4,429 views since 10-01, 4,024 of them SUBSCRIBER source, 0 Shorts, 6 subs.
FlameFrags SMP (0T8_QHntxHQ): 1,383 views, 665 from search, 284 channel page, 225 suggested, 495 minutes watched.

## Outside evidence
- YouTube 2026-10-01: less Shorts reach for channels mainly re-uploading others' clips; reach is re-evaluated after a shift to original work; no timeline (ppc.land, Search Engine Journal via relevantaudience.com). Deleting old uploads is not a confirmed fix.
- December Shorts fault: acknowledged 2026-12-21, help thread 482113939 marked fixed, creators still reporting zero feed views on 12-23.
- "Altered content" label (111 of 121 Ashen Shorts): YouTube says disclosure alone does not limit audience (support.google.com/youtube/answer/14328491).
- TeamYouTube says it does not shadowban.

## Reading (inference, not proof)
1. Not a permanent ban: the feed served Ashen in November after the crash.
2. The 10-01 change may play a part, but Shorts feed stayed at full strength 10-01..10-20, so the earlier "likely cause" was stated too strongly.
3. December says nothing about quality.
4. Long-form is not shut: subscribers and search still deliver Minecraft SMP.

## Plan (Ashen)
1. LANE 1 = long Minecraft video (owner uploads; 12-26 untouched; Myth 01-09: this side supplies title, description, thumbnail).
2. SHORTS stay original fox stories on the existing cadence. No deleting, no re-uploading stuck videos, no new private batches.
3. BRIDGE PROBE: when Myth footage exists, cut 3 original Shorts from the owner's own gameplay (invented names, no real players), before and after the premiere. Read Shorts-feed views and subscriber views at 72 h. No footage = no probe.
4. Judge feed health only from Shorts uploaded 12-24 or later, next to the ShoeBilly canary the same day.
5. Titles/descriptions on SMP long videos: keep the words people search (SMP name, what happens).

## Analytics fallback
Windsor has a daily quota, 30 days of history on the trial, and the trial ends about 12-26. For Ashen use Zapier youtube_get_report: report_type video_traffic_source_type (or video_time_based with time_dimension=day, video_top, video_basic_stats), report_breakdown Channel, metrics ["views"], dynamic_properties {"channel":"UCOHZFVF2mzJrue9RUa42kqg","max_results":"50"}.
