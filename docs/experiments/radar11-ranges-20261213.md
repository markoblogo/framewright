# Two-frame roll after native OTIO round trip

<!-- framewright-accounting: {"kind": "executed_trial", "case_id": "radar11-ranges-20261213", "tool_ids": ["opentimelineio"]} -->

13 December 2026. Three lossless FFV1 clips, 24 fps. Reopen native OTIO 0.18.1, check each path, range and file frame count. Full vs trimmed media produced identical hashes for 192 decoded frames. Rolling the boundary from 132 to 130 changed only 130 and 131 with originals. Trimmed sources have no earlier pictures. Keep spare media when exporting an editable cut. Other editor imports untested.
