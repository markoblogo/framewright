# Voice isolation and stem recovery on a known mix
<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["unsloth-creative-studio", "inworld-voice-isolator", "uvr-mdx-inst-hq3", "ffmpeg"], "case_id": "unsloth-audio-02"} -->

[First Studio test](unsloth-speech-01.md) · [Inworld control](inworld-voice-isolation-2026-11-23.md) · [Music reference](retake-trio.md) · [Previous bed extraction](velvet-bed.md)

## Can the editor recover the original tracks?

One 19 s dry Velvet Static narration sample and seconds 14–33 of the original Copper Rain trio. The independent Retake lanes reconstructed the reference to over 110 dB SI-SDR. No changes to either master. Each score below measures scale-invariant signal-to-distortion ratio against the corresponding reference in the 80 Hz–16 kHz band at 48 kHz, excluding 100 ms at both ends. Higher means closer waveform agreement. Listening preference remains open.

* White noise plus 100 and 200 Hz hum yielded 10.4 dB. FFmpeg afftdn alone gave 12.0 after compensating 25 ms. Adding a 65 Hz high-pass gave 4.8 on this phase-sensitive metric. Both standalone CPU Inworld and offline Studio GGUF gave 21.3, with correlation above 0.99999 between outputs. The [GGUF model card](https://huggingface.co/Etherll/voice-isolator-GGUF) identifies Inworld as its base. Studio logged 12.7 s for generation and standalone CPU reported 211 s for a file. Different clocks, devices and concurrent load preclude a speed ratio.
* HTDemucs 6-stem Q8 in Studio returned six files. The dry host had a DC offset. Summing the five non-vocal estimates gave a mean of +0.109 full scale. High-passing just the voice at 35 Hz before mixing reduced it to −0.00023. On the original and filtered mixes the sums scored 9.4 and 10.1 dB. Subtracting estimated vocals locally from the input instead gave 13.5 and 13.9 dB. The existing MDX-Net Inst HQ 3 recipe gave 17.8 dB on both. Prefer MDX for a replacement bed on this material.
* With music alone the piano estimate scored 4.1 dB against the original piano. Despite no guitar or percussion, those outputs measured 36.8 and 61.9 dB below the trio respectively. Keep the actual instrument lanes for remixing. Audition estimates as sketches only.

The short comparison uses the same opening six seconds per condition, a common 35 Hz playback high-pass and per-excerpt loudness matching to −23 LUFS. Screen footage shows Studio throughout, including during reference playback. This test covers a synthetic voice and a single arrangement. Real room noise and sung vocals remain untested.
