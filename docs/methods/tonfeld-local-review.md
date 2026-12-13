# TONFELD — source-bound local review for Framewright

Included as a method and scoped compatibility record in [FW0.14.0](../release-notes-0.14.0.md).
[TONFELD](https://github.com/markoblogo/TONFELD) is a separate local media/player
project and an implementation base for closing demonstrated studio gaps. FW owns
the production need,checkpoint and acceptance;TONFELD owns its application.
Neither project's release number automatically releases the other.

## The useful working loop

1. Retain the actual before/after video bytes and original issue in the FW
   production. Pin both versions before interpreting a comparison.
2. In TONFELD STUDIO,select the pair and explicitly establish correspondence:
   common source time,offset or matching sections. An offset does not prove two
   different edits correspond everywhere;gaps need an explicit decision.
3. Inspect the issue at the relevant times. Keep the operator's fixed/not fixed/
   unclear decision and frames of both versions linked to the original note.
   Exported exact frames are stronger evidence than an early,unpainted UI snapshot.
4. Return the source-bound review packet to the same FW journal through the
   retained adapter. Verify identities,dependencies and repeated transfer before
   marking the issue closed. Preserve the old note and rejected revision.
5. Keep technical checks,operator interpretation and owner picture/listening
   acceptance separate. Hash/point-frame success is not whole-film viewing.

The [Satyress production](../productions/satyress-project-review.md) used this loop
for a genuine arrow-glyph correction. Separate v1/v2 pins,explicit offset0,
operator decisions and review/2 returned to the existing checkpoint without
manual re-entry of those notes. Four exported PNGs matched independent decoding;
repeat import,including after restart,left the checkpoint unchanged. Later v3
fixed a source crop and remained the owner-published final. This is one ordinary
production use,not a generic automatic correction system or measured time saving.

## Version and contract boundary

Independent FW acceptance covers private Preview0.14.0 A/B and the cumulative
0.15–0.18block at the retained0.18.2scope. The accepted0.18.2application ZIP
SHA256 is c7290c83e0e9169600e68baa0ab12015c49539e4b291515adabacb57ec2599ff.
This identifies the tested private delivery;it is not a public download promise.
The [single acceptance case](../experiments/tonfeld-studio-acceptance-2026-12-11.md)
retains earlier failures and the exact scope of independent versus supplied checks.

review/1,review/2 and completed inspection resend preserved the FW checkpoint
without duplicate records. The tested implementation uses a small retained
local adapter;the FW router ZIP does **not** contain a general TONFELD connector,
the TONFELD binary,its private profiles or test fixtures. Use a compatible selected
build and adapter rather than assuming an arbitrary upstream build is identical.

The inspection pack supports up to48explicit sample times with source/time
identity,PNGs and contact sheets. Accepted sampling does not establish acoustic
listening,continuous video perception,HDR,4K30–60,another computer or a universal
AI quality verdict. Broader ordinary-use ergonomics and time savings remain unknown.

## Recovery and retained limitations

Independent checks include interrupted-export recovery,native X/Quit,fullscreen
then Escape,source-file preservation and idempotent review transfer. L-08 applies
to the named21-file inventory and exact10sessions/13notes,not every old profile.
The36PASS matrix combines supplied cumulative evidence and targeted independent
checks;it is not36new independent executions.

One post-crash blank PLAYER startup recovered on a normal same-profile restart;
its cause stays INCONCLUSIVE. An earlier development-copy profile without a before
inventory stays UNKNOWN. Do not remove profiles,reset settings or turn these
unknowns into passes. Keep source/profile/export dependencies local and intact.

This closes scoped FW-LOCAL-1/2 and records FW-LOCAL-3acceptance. It does not
authorise a new implementation block,public TONFELD release,paid processing or
automatic upload. [Capability milestones](../roadmap.md#own-local-studio-tooling--capability-milestones).

## FW-LOCAL-4 · local selections

Source handoff, 12 December 2026. A separate local adapter reads a TONFELD
selection export. Keep the local export in a private, stable location.
Run from the router scripts directory, granting exactly the folder chosen in STUDIO.

```sh
python3 tonfeld_selections.py choices.json
python3 tonfeld_selections.py choices.local.json --root /absolute/chosen
python3 tonfeld_selections.py choices.local.json --root /absolute/chosen --project project.json
```

The first command checks identities only. Portable or ungranted data stays
UNRESOLVED. Export with local bindings to proceed. The second verifies the
occurrences, hashes and source PTS using ffprobe. Use the third only when
adding inputs is intended. New inputs invalidate dependent project checks.
Repeat identical selections reuse the existing input. Conflicting labels or
occurrences require explicit reconciliation. Keep the pinned file and verify
again before use. Local exports contain private paths and must stay local.

The source-only test covered a VFR range, a still, repeat export across an
isolated Electron restart, stale occurrences and an already published film
extract of 75 frames. A separate FFmpeg renderer checked the film boundaries.
The CLI checks frame PTS and requires explicit duration for final-frame ends.
It does not perform editing, resolve portable paths or assert creative approval.
Packaged STUDIO Preview 0.20.0 subsequently passed folder selection, exact
duplicate grouping and repeated import after restart. An unavailable source was
rejected despite an identical copy elsewhere. Restore the original occurrence
or select a new one explicitly. MEDIA-3 and selection use on a new edit remain separate.

## From inspection to publication

| Stage | What we verified | What to keep |
| --- | --- | --- |
| FW-LOCAL-3 · Agent 0.1.1 | Fourteen PNGs matched independent FFmpeg decodes across three files. On [Glass Transit](../productions/glass-transit.md), two 19.1 s working cuts each returned eight requested frames and a sheet. Source and manifest hashes matched on recheck. | Keep the request, source hash, frame numbers and manifest together. A sample cannot establish continuous motion or sound quality. |
| Delivery · Preview 0.28.2 | [KORG](../productions/korg-kaossilator.md) switched YouTube → TikTok → YouTube and five downloaded files matched their hashes. A colour-tag warning prompted a metadata fix. | Open the delivery manifest adjacent to its receipt and review page. Fall back to the local page. Compare pasted text separately. |
| Browser Preview 0.30.0 | The [Radar set](../audits/radar-2026-12-13.md) returned the expected video IDs and author handles. Anonymous opening of the last video failed for both URL forms. | Keep the publication record and player result separate. Never infer successful playback from metadata or a signed-in session. |

When inspection fails, verify the original file and stream before retrying.
Reopen the same request only if the hash still matches. Otherwise create a new
request. If the agent is unavailable, inspect the same source frames with a local
decoder and record the fallback. Preserve the earlier evidence. Do not rely on
a contact sheet where a single missed frame matters.

The selection reader requires Python and ffprobe for local media verification.
Use a trusted export and an explicitly chosen folder. Keep the packet and source
in place while importing. A changed binding or missing source calls for another
operator decision. The published method includes no private application, media,
profile or service credentials.
