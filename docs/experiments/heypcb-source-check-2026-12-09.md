# HeyPCB: two source-checked board samples

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["heypcb"],"case_id":"heypcb-source-check-20261209"} -->

9 December 2026. One native web-product suite, not a hardware build, electrical validation or corpus-wide accuracy assessment. Existing authorised session; two private working copies, one read-only Inky Ask, view inspection, native DRC and normal downloads. No purchase, paid plan, fab order or public board publication. Only the public sample URLs are disclosed here.

## Observed checks

Explore displayed42,195boards, a dated UI claim, not an independent open-source/licensing audit. Query1: ESP32 development board with USB-C and open KiCad source. First result [ricelectric/development-board-esp32](https://heypcb.ai/world/b/443f33134924) supplied a real schematic, board and project settings. Parsing the downloaded PCB found28footprints, U3ESP32-C3-WROOM-02 and J1USB-C. Inky Ask's D+→U3pin14/IO19 and D−→U3pin13/IO18 matched the actual KiCad pad-net assignments; J1pairsA6/B6 andA7/B7 also matched. This is one checked answer, not an overall accuracy score.

Query2: RP2040 macro pad with rotary encoder and USB-C. First result [Jpwaters09/Macro-Pad](https://heypcb.ai/world/b/3482dc019bcc) used U1RP2354A in its actual PCB file, matching the upstream description. That is a wrong-chip requirement match despite the RP2040 search context. Source has50footprints. Native PCB images show the imported design; the photographed inspector gesture selected GND rather than exposing the U1 value, so value confirmation rests on the file and description, not that gesture. The film distinguishes native board view from the own source-check graphic.

The native ESP32 DRC reported10errors,0unconnected,25warnings,23schematic-parity. Report categories and actual findings retained; no independent KiCadCLI validation, repair or inference that every finding is a fabrication failure. The Macro-Pad Gerber ZIP had15entries and a passing ZIP CRC; not a manufactured-board or Gerber-geometry qualification. Both upstream repositories display MIT licences; their assets/libraries and intended reuse still need their own checks. HeyPCB's service is not claimed to be MIT/open-source software.

## Capture and scope

Actual browser operations plus two native WebGL canvas MediaRecorder recordings, edited to720p30. Capture cadence varies and is not benchmarked. Screenshot and accessibility-name mismatches are execution failures, not product defects. The SDK rejected Page.screencastFrameAck's legitimate sessionId parameter; a timestamped screenshot/native-canvas route was used. Canvas resizing caused timestamp gaps in the first montage copy; a fixed-size CFR adaptation corrected those gaps. Original capture and failure notes retained.

Readability: selected values enlarged; motion: real input/orbit and source-check animation; stability: solid source geometry, no generative synthesis; artifacts: variable cadence and partial component/DRC views retained honestly; control: source files, snapshots, private working copies and edit recipe. No component placement/routing modification or unrestricted agent mode tested. Owner viewing/listening not recorded. [Film](../productions/heypcb-review.md).

[HeyPCB](https://heypcb.ai/explore) · [Terms](https://heypcb.ai/terms) · [ESP32 source](https://github.com/ricelectric/development-board-esp32) · [Macro-Pad source](https://github.com/Jpwaters09/Macro-Pad).
