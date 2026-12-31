# Unsloth Creative Studio — scoped local use

<!-- framewright-accounting: {"kind":"research","tool_ids":["unsloth-creative-studio"]} -->

[Release v0.1.944-beta](https://github.com/unslothai/unsloth/releases/tag/v0.1.944-beta) groups media workflows in Studio. The earlier engine MCP review covered controlling external software. This review covers media generation inside Studio. The initial source inspection was followed by four local trials and a [published review](https://youtu.be/xN6EB6HZY-k).

## What an agent can request

The [server](https://github.com/unslothai/unsloth/blob/v0.1.944-beta/studio/backend/main.py#L2422-L2424) registers routes for [speech](https://github.com/unslothai/unsloth/blob/v0.1.944-beta/studio/backend/routes/inference.py#L30371), [transcription](https://github.com/unslothai/unsloth/blob/v0.1.944-beta/studio/backend/routes/inference.py#L30643), [image generation](https://github.com/unslothai/unsloth/blob/v0.1.944-beta/studio/backend/routes/inference.py#L64990-L64998) and [video jobs](https://github.com/unslothai/unsloth/blob/v0.1.944-beta/studio/backend/routes/video.py#L2943-L2968). Image seed and guidance use extensions. With auto-switch off, the resident model determines the result. Inspect the active model before comparing outputs. UI parity, voice editing and fine-tuning remain unverified.

## Production choices

Desktop 0.1.944 beta on an M4 MacBook Air with 16 GB unified memory. These choices cover the tested material. The [film](../productions/unsloth-film.md) documents the four trials together.

| Job | Use Studio for | Keep in the existing workflow |
| --- | --- | --- |
| [English speech](../experiments/unsloth-speech-01.md) | Kokoro auditions and isolated DotTTS pickups. Check both joins blind and replay against picture. | Kokoro ONNX for narration. Regenerate and retime the phrase on a locked cut. A 19 ms duration difference hid estimated local shifts of 179–252 ms. |
| [Transcription](../experiments/unsloth-speech-01.md) | Qwen3-ASR for quick text checks. It recovered 32 clean words but missed a question mark. | Whisper or MLX Whisper for timed subtitles. No interview or noisy speech verdict. |
| [Voice cleanup](../experiments/unsloth-audio-02.md) | Inworld for interactive hiss and hum previews on synthetic speech. | Standalone Inworld for repeatable batches. Both measured about 21.3 dB SI-SDR on this fixture. Run once, then mix and level in FFmpeg. |
| [Music](../experiments/unsloth-audio-02.md) | HTDemucs for rough solo listening. The trio produced spurious drums and guitar. | Original parts for remixing. For a music bed MDX-Net Inst HQ 3 scored 17.8 dB against 13.9 for vocal subtraction and 10.1 for summing five stems. Composition untested. |
| [Artwork](../experiments/unsloth-image-03.md) | FLUX.3 Klein for lettering and sign concepts. | Keep Blender A for Mass Line. Snapback helped the background but could not preserve the runners. Use camera tracking, masks and compositing for continuity. |
| [Motion](../experiments/unsloth-motion-04.md) | Diagnostics only. Wan reached decoding without producing a file. Continuation was refused and Restyle exceeded this configuration. | Archive shots, local editing and Blender. Signal Bleed is a possible Velvet Static insert from a separate command-line test. Reuse the saved loop. |

Revisit video after a decoder or hardware change. Require a playable export and inspect continuity before scheduling a shot. For broader dialogue use, compare real room recordings blind and measure sync and repeatability.

Check [Mac memory admission](https://github.com/unslothai/unsloth/blob/v0.1.944-beta/studio/backend/core/inference/video.py#L14260-L14268) before any video trial. Separate GPU and host memory figures cannot establish fit on a unified-memory machine. Check [component licences](https://github.com/unslothai/unsloth/tree/v0.1.944-beta) and selected model terms independently.
