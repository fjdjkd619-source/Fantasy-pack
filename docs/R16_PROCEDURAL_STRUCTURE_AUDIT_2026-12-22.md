# R16 — procedural structure audit (2026-12-22)

Branch: `r16/fantasy-content-completion`

## Dark Citadel — deterministic placement normalization

The original `fantasy_dark_citadel.tesf` contained 328 constant triple-loop placement statements. A source-order replay of those loops produced:

| Metric | Before | After |
|---|---:|---:|
| Placement statements | 328 cuboid loops | 810 non-overlapping cuboids/direct placements |
| Candidate block writes | 234,334 | 132,935 |
| Final unique coordinates | 132,935 | 132,935 |
| Overwritten writes | 101,399 (43.27%) | 0 |
| Materials | 14 | 14 |

The rewrite reconstructs the original final coordinate-to-block map, partitions it into non-overlapping cuboids, and emits each final coordinate exactly once. It preserves the same block identifiers and final voxel state. The additional fifth argument in the source is `replace=true`; Terra documents physics as a separate sixth optional argument, which remains omitted/default false. This makes the transformation a deterministic final-state normalization rather than a physics-order optimization.

Official reference: [TerraScript Functions — block](https://terra.polydev.org/config/documentation/terrascript/functions.html).

The normalized source has 810 cuboid/direct-placement statements, 1,593 loop headers, 132,935 literal placements, 14 materials, and no duplicate coordinates. The loop-header count increases; runtime speed is not claimed without a target benchmark.

## Dragon Roost — computed-height vertical fill

The main volcanic terrain pass still scans the same 125×125 horizontal candidate grid and uses the same radial and noise calculations. Its vertical fill now uses the computed height as the loop bound and retains the former maximum cap of 46. This removes the prior fixed-height scan above the computed terrain surface while preserving the original write condition.

The 185 bone-block geometry statements were not reshaped. No sampler, coordinate envelope, material palette, or bone placement was changed.

## Automated audit

Added `tools/audit_r16_procedural_structures.py` and wired it into `.github/workflows/r16-static-validation.yml`.

The audit:
- expands Dark Citadel's literal cuboid loops and checks every output coordinate is unique;
- asserts the normalized placement count and cuboid statement count;
- verifies Dragon Roost uses the computed-height loop with the original upper cap;
- writes `reports/r16-procedural-structure-audit.json` into the CI artifact.

## Limits

These checks establish source-level coordinate and loop properties only. They do not compile TerraScript, prove target-version block registry compatibility, load the configs in Terra, generate chunks, measure CPU/heap/time, test cross-chunk behavior, or visually inspect either structure. Runtime and visual acceptance remain pending.

Both roots are now `source-reviewed` in the manifest after the integrated procedural audit passed and the architecture/adventure-landmark criteria were reviewed. Neither is runtime/visually accepted; no accepted counter is increased.
