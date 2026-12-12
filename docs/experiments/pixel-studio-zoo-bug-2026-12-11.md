# Pixel Studio: a portable pixel bug for 4ier Zoo

<!-- framewright-accounting: {"kind":"executed_trial","tool_ids":["pixel-studio"],"case_id":"pixel-studio-zoo-bug-20261211"} -->

11 December2026. One bounded extension of MOTION-COMPONENT-01 from the [11December intake](../research/tool-intake-2026-12-11.md),including one palette edit and export/readback controls. Four authored32×32 RGBA frames,not generated art. Upstream `cd5a9ca4e07669ab8090c396f50ce6d1d9761a95`,MIT;Python3.14.5 and installedPillow13.0.0 on the existing AppleSiliconMac. No new environment,provider,paidcall,accountquota ormodeldownload.

## Actual execution

Native `slice_grid` reproduced4/4 source frames pixel-for-pixel. Native palette mapping with `srgb8_squared`,lowest-index ties and no dither changed exactly432 pixels of the selected colour;all other RGBA values and alpha unchanged. The test caller initially omitted required pivot/metric fields;corrected before the final retained run. These caller mistakes are not application defects.

Native CLI `python -m pixel_pipeline.export_animation gif` failed in `apply_resource_limits` with `ValueError: current limit exceeds maximum limit` at `resource.setrlimit(RLIMIT_AS,...)`. No system limits or upstream files were changed.

A separate small caller then invoked the unchanged native `write_gif` / `write_aseprite` components with the declared staged regions. Independent readback checked four frames,exact RGBA,100/140/100/160ms durations,binary transparency and ASE pivot(16,24). GIF was decoded through Pillow;ASE binary chunks and compressed cels were read independently. An authored standalone6second/180frame/30fps player consumes the native GIF with nearest-neighbour scaling. This player is an adapter,not the application’s native movie export.

## Outcome and boundaries

The pipeline components are useful for deliberate pixel accents in a film;the own bug sprite is reused in the [4ier Zoo review](../productions/4ier-zoo-review.md). Native GIF data was sampled at film time;the colour-edited nativePNG supplies the green state. No generative character consistency claim follows from an authored control.

Full application setup was not attempted because its Node24+/SQLite requirement differs from the host defaultNode22. Portable-v1ZIP/catalogue/worker,cloud generation and opening the ASE file in the native editor remain untested. The original proposed full ZIP workflow is partial,not closed. The preserved CLI failure means no completeMacexport qualification. No provider/rank promotion or new queue family. Owner published and accepted the review film;that does not qualify the failedMacCLI orfullapplication.

Raw inputs,native outputs,component caller,independent checks and failure note remain in the private production. Active effort,latency and financial savings were not measured;local compute/labour unpriced.
