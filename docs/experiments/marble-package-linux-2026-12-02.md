# Splat package: an isolated cross-OS reproduction

<!-- framewright-accounting: {"kind": "executed_trial", "tool_ids": ["blender"], "case_id": "marble-package-linux-20261202"} -->

2 December 2026. Existing **Independent environment reproduction** family; this executes its cross-OS subset for the [Marble review](../productions/marble-portability.md).

The same saved scene, Blender 5.3.0 build `02f0899d78e3`, camera and 48-frame/eight-second range were rendered in Debian 12 Linux x86_64 through Docker on the **same physical Apple Silicon Mac**. This is not an independent-machine or independent-operator test. Those broader conditions remain untested and the family stays open.

Native object state, point-position hashes, camera poses at frames 1/24/48, scene SHA-256, render settings and absence of external image references match. Both full clips decode. Sampled mean absolute RGB differences are 1.09–1.45 out of 255; pixel identity is not claimed. Linux render wall time was 108.70 seconds, without a platform-performance conclusion.

A minimal package was additionally mounted at `/bundle`, with no source-production mount. It independently opened and rendered frame 24. Only the read-only bundle, official tool installation and writable output were exposed. Docker used no network, a read-only root, two CPUs and a 2 GiB limit; Blender's online access was false. Existing Docker image reused; no image pull or build.

Missing system libraries were downloaded from Debian into an external dependency folder. An initial 24-sample/12-fps run was stopped as too slow; final predeclared settings are six fps/eight samples in both environments. Initial partial frames and errors are retained. The 20-minute preparation cap was missed. All retries and relocation checks count as one case.

Five observations: OS/source labels are explicit; the shared camera moves; geometry and camera state agree; low-sample grain, partial capture/crop and small pixel differences remain; native settings are retained. Owner judgement is pending. No actual Marble file was tested because current Free export controls were disabled and the owner had no saved export. The official sample's specific commercial reuse grant remains unconfirmed; raw scan excluded from delivery. Existing rankings/providers are unchanged.


### Production revision 2

The owner returned the film for a clipped figure top and unsuitable presentation. The native camera now uses complete point-cloud bounds;both OS diagnostic passes were rerendered at 16 samples. All 288 native frames (including a separate 960×540 presentation pass) keep the coloured silhouette inside the image. Both 48-frame comparison panes retain signal. Earlier native-state comparison remains its original evidence;this revision adds image-space framing checks using the same revised scene file in both environments. Same case ID;no new trial or broader qualification. Owner acceptance pending. See the [film revision](../productions/marble-portability.md#owner-directed-picture-revision--v2).
