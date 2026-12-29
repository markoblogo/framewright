# A moving reflection for a two-second airlock
<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["cloud-lab","wobble-fx"],"case_id":"zero-fx"} -->

28 December 2026 · [Making-of](../productions/zero-fx.md) · [Earlier sky study](astra-cloud-lab-20261216.md)

Can two moving masks add depth without hiding a timed light cue? Hold the same 48 frames at 1280 × 720, 24 fps and compare the original, haze alone, reflection alone, boosted layers and the restrained mix.

1. [Cloud Lab](https://github.com/lovisdotio/cloud-lab) by Lovis Odin. Keep cumulus seed 18 through gold, storm and moon lighting. Sample a softened strip of the moonlit cloud as a luminance mask across the seam. Link its gain to the two existing pulses.
2. [Wobble FX](https://github.com/dxu/wobble-fx/tree/main/stylized-water) by dxu. Orbit worked. An overhead UI click timed out. A local wrapper set the overhead camera and triggered impacts at samples 5 and 27. Subtract frame zero from a left strip outside the ball, damp changes over time and modulate the floor brightness. The blue diagnostic shows absolute change. The composite uses signed differences.
3. At frame 29 before encoding, mean absolute channel change in rows 420–719 rose from 5.40 to 24.00 levels on an 8-bit scale when multiplying haze by four and reflection by five. The strong floor looked flooded. The quieter blend kept the tracks visible. These are editing observations on one plate. No real-time performance or audience claim.

Keep the restrained composite as an episode candidate. Recheck the floor mask when the camera or tracks move. For narrow inserts crop away the entire control bar. For demonstrations preserve all controls above player chrome.

## Screening only

The [Eteru](https://github.com/SunneV/Eteru-ThreeJS-VFX) index returned 70 effect IDs for whole words steam, fog, mist or dust. No Eteru rendering. Deferred [TsubuNova](https://github.com/HarukiExplorer/TsubuNova), [mote](https://github.com/3merillon/mote), [open-scenes](https://github.com/egeozin/open-scenes), [Swash](https://github.com/Zicore/swash) and [Spectral](https://github.com/gokayfem/spectral). [Neutrino-2](https://huggingface.co/FermionResearch/Neutrino-2) and [NeuTTS Mini 1](https://huggingface.co/neuphonic/neutts-mini-1) had access conditions. No downloads or model runs.
