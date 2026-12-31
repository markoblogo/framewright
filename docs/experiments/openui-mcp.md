# OpenUI MCP and Lazyweb for three studio tasks

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["openui-lol","lazyweb"],"case_id":"openui-mcp"} -->

Follow-up to the [OpenUI field test](../productions/openui-radar.md). Codex authenticated with the [OpenUI remote server](https://openui.lol/integrations) and listed 35 tools. We logged 22 read-only tool calls including refinements, screenshots and guide retrieval. [Plans](https://openui.lol/plans) listed 100 free MCP calls daily. No purchase. Quota debit and reset were not measured. [Lazyweb](https://www.lazyweb.com/) was already connected.

## First pass

Same English input, default platform, three screens requested per service. Inspect the returned previews for a visible control that addresses the task. This small editorial comparison covers the first results of each tool. No inference about total catalogue coverage.

| Query | Lazyweb screens | OpenUI screens | OpenUI automatic follow-up |
| --- | --- | --- | --- |
| video editing timeline scrubber | VEED, Descript, VEED. All three show editing timelines. | Empty | Empty |
| video export resolution and frame rate | Edits at rank three shows both selectors. The first result was a resizer landing page. | Empty | Empty |
| podcast player chapters | Overcast, Everand and Dipsea. No clear in-player chapter picker in these previews. | Empty | Queue chapter switching, reference 1687966263 |

## Refinements and reuse

Short queries changed the result. OpenUI screen search for chapters returned Brink. Its screenshot shows a chapter list with start times. The Queue guide describes switching in place and opening the chapter list. Compare both for Velvet Static. The word scrub brought back Baristro grinder interactions. Edits plus export returned no OpenUI screen. Searching resolution surfaced live resolution changes. Lazyweb's shorter scrub query returned unrelated shopping and book results. Its flow search surfaced iMovie export and sharing.

Keep Lazyweb first for editing and export layout references. Use OpenUI interaction search and guides for motion, or when the app or gesture is known. Verified the previous Baristro and Quartr guides by code. Treat flow names, screen previews and guide text as different evidence. No private media or project files were submitted. Recorded the public setup page, live OpenUI queries, and a labelled local comparison replay. Login and consent excluded.

## Transfer to Velvet Static

A local prototype used the 21 published chapter markers and chapter stills from [Velvet Static 001](https://youtu.be/qqhlIK4sIcs). The original episode was unchanged. Test a direct seek versus a chapter list and next/previous buttons on the six-second interval from 12:16 inclusive to 12:22 exclusive. On a 640 CSS pixel track spanning 1,749 seconds, the interval covers 2.20 pixels.

| Pointer offset from track start | Displayed position |
| --- | --- |
| 268, 269 | 12:12, 12:15 |
| 270, 271 | 12:17, 12:20 |
| 272, 273, 274 | 12:23, 12:26, 12:28 |

The opening drag deliberately stops at 272. Two integer positions reach the segment, neither reaches its exact start. Selecting the list row returns 12:16. Clicking next then previous returns 12:22 then 12:16. Pressing Enter on the same buttons reproduced the sequence. Keep the time-labelled list for short segments and the bar for broad jumps. This measures the local time mapping, not viewer performance, playback latency or frame-accurate seeking in a streaming client.

[Matched edit](deslop-video.md) compared a wide capture and a temporary push into the list with 140 frames and 280,000 stereo sample frames per arm. The operator preferred the closer view for the two adjacent timestamps and restored the wide view before the navigation buttons were used. The left edge loses some artwork during the push. Audience preference unmeasured.

See the [Radar production](../productions/openui-mcp.md) for the final framing correction and delivery checks.
