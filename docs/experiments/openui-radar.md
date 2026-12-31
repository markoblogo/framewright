# A coffee grinder as a frame control

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["openui-lol"],"case_id":"openui-radar"} -->

30 December 2026 · Radar. We inspected [Explore](https://openui.lol/explore), [plans](https://openui.lol/plans), [integrations](https://openui.lol/integrations) and the [public repository](https://github.com/21ar/open-ui). The full hosted library asked for sign-in. Free listed 100 MCP calls per day. Plugins and REST API were paid features. We did not authenticate, call MCP, test quotas or connect production data.

## Search by action

Filter the [inventory](https://github.com/21ar/open-ui/blob/main/library/index/inventory.csv) to section shots. In our snapshot 2,177 rows qualified. A case-insensitive substring search for scrub in title returned two rows. The same search in interaction returned 196, including the grinder. These are row counts from a local search, not app counts or a comparison of relevance. Use the tag field to widen a search, then inspect the recording.

## From reference to edit

[Baristro](https://github.com/21ar/open-ui/blob/main/guides/references/1370275260/DESIGN.md) keeps the number in place while the dial rotates. [Quartr](https://github.com/21ar/open-ui/blob/main/guides/references/1872124092/DESIGN.md) provides chapter context during a scrub. We built a local prototype using our [97-frame Blender shot](radar-motion.md), numbered 000 through 096. Drag horizontally from the current frame. The label changes at 032 and 064.

From 048, a scripted 15 px drag reached 051 on the 480 px bar and 049 on the fine dial. Left and right keys returned 048 and 049. The dial maps 15 px to one frame while the bar maps 5 px. The dial thus needs 1,440 px of cumulative travel versus 480 px for the full range. Keep both controls for a future frame picker. No evidence of faster human editing, mobile ergonomics or better outcomes from the shape alone.

A [matched recut](deslop-video.md) compared a wide GitHub view and a closer crop at 24 fps with 155 frames and 310,000 audio samples per arm. The first crop clipped the paragraph edge. Widening it retained the guide text while reducing sidebar space. Operator observation only. Use recordings as research references. No blanket reuse permission for app assets is assumed.

The owner accepted the [assembled Radar film](../productions/openui-radar.md) with sound. The drag observations apply to this prototype only.
