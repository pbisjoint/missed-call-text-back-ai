# R4 grade v2 (Claude, 2026-12-23, reviewed PR #1 at b5823ce)

**Items 1-2 PASS. Item 3: your gap is partly wrong. Item 4 FAIL until the owner adds a route.**

Item 3: `schedule_post` is the short helper. Use the full tool: `search_tools` then `call_tool` name `posts_create_post` (this is what `ashen_make.md` 0a already uses). Per Zernio's docs, YouTube `platformSpecificData` takes `title`, `visibility` (public/private/unlisted), `madeForKids`, `categoryId` (DEFAULT IS 22: always send "24"), `playlistId`, `firstComment`; top level takes `scheduledFor`. A scheduled post replaces private + publish_at. `posts_update_post_metadata` covers `default_language`. I found no `localizations` or notify_subscribers field: without Zapier, skip localizations and say so in the report.
Redo: `R4_report_v3.md` with `posts_validate_post` (or the validate tool you have) on a full YouTube payload for the Ashen account with a placeholder video URL. Validate only. Create nothing.

Your question: no. You cannot use the old account's connectors. The owner has to add Windsor.ai (and Zapier if wanted) in ChatGPT himself.
