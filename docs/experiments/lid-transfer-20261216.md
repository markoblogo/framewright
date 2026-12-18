# MacBook lid angle and motion transfer · 16 December 2026
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["ifbars-blender-agent-studio","blender","rust-blender-mcp"],"case_id":"lid-transfer-20261216"} -->

How Does a MacBook Know Its Lid Is Moving? English Radar 06, two aspects, one story. Owner reported [YouTube publication](https://youtu.be/R7EE8KczGHg) on 16 December. YouTube oEmbed matched the title and channel. Portrait excluded from delivery.

## 1 · Hinge rig
Used the lathe mesh helper and motion inspector from [Blender Agent Studio](https://github.com/ifBars/blender-agent-studio/tree/3f4fc0a26825806beee455b7831ca56b3b70f045) in isolated Blender 5.3.0. Generated a bearing and parented a display to a pivot. Checked evaluated geometry at frames 1, 26, 51. After reopening, frame 50 had zero mean absolute channel difference from the original render. This covers two scripts and a single repeat frame. The complete agent workflow and independent model reconstruction remain untested.

## 2 · Repeatable edits
[Rust Blender MCP](https://github.com/EL4CTEO/rust-blender-mcp) 0.5.7, arm64, headless, execution disabled. Set rotation to −65 degrees, camera location to (4, −3, 2), shell roughness to 0.45. Reopened the copy independently. All three values matched direct Python. One warm pass excluding startup and file operations took 117 ms across the bridge and 0.65 ms in process. Different boundaries, no throughput claim. GPT-2 BPE proxy counted 65 input and 166 response tokens for three compact tool payloads versus 84 and 22 for direct code and a compact result. Responses differ in detail. Excludes schemas, orchestration, context and reasoning. No billing inference.

## 3 · Input to animation
[Sensor reference](https://github.com/samhenrigold/LidAngleSensor). Two measured gestures on one MacBook Air. First downward samples at or below 90° and 40° were separated by about 2.11 and 0.30 seconds. Quantization and update intervals matter. No extrapolation to all Macs. Both rearm rules gave two events on these gestures. A simulated sequence of 75,64,59,61,59,60,58,43,59,64,75 gave three versus one with a downward trigger below 60° and rearm at 60° versus 67°. These are demo settings. Curves drive a stylized display and a separate private animation study. The display pose library caps at 102°. The numeric graph retains actual peaks. The owner selected the retimed measured opening B. The stop and reversal in C felt unnatural. Keep the simpler continuous gesture for this shot.
