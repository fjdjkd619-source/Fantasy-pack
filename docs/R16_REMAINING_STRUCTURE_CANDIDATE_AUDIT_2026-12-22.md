# R16 — remaining structure candidate audit (2026-12-22)

Branch: `r16/fantasy-content-completion`
Audited commit before this report: `fe2a4d2ecc8b8940c3370be375eccc3f5ab7c5bfcf858e8d93da072136e22c60`

## Scope and method

Reviewed all 15 structure roots still marked `existing-candidate` in `docs/R16_150_STRUCTURE_MANIFEST.md`. For each TESF source, collected source length, literal `block(...)` call count, coordinate extents where calls are literal, unique literal block identifiers, and loop count. This is a source-shape triage only; it is not TerraScript compilation, block-registry validation, runtime generation, or visual acceptance.

## Findings

| Structure | Source chars | Literal block calls | Coordinate extent (X × Y × Z) | Unique literal block IDs | Loops | Triage |
|---|---:|---:|---:|---:|---:|---|
| apothecary_hall | 16,823 | 459 | 9 × 9 × 7 | 7 | 0 | undersized/simple single shell |
| archery_range | 11,181 | 300 | 11 × 4 × 9 | 6 | 0 | undersized training yard |
| bamboo_dojo | 24,942 | 671 | 11 × 9 × 9 | 7 | 0 | compact single-building plan |
| bandit_den | 20,037 | 506 | 11 × 6 × 11 | 5 | 0 | compact footprint; needs compound/cave layout |
| basalt_furnace | 7,940 | 195 | 11 × 9 × 9 | 5 | 0 | small furnace building |
| charcoal_kiln | 7,073 | 176 | 14 × 9 × 11 | 5 | 0 | small kiln/work yard |
| dark_citadel | 56,980 | 0 | procedural loops; see note | 14 | 984 | large procedural candidate; deep audit required |
| dragon_roost | 30,983 | 0 | procedural radial loops; see note | 3 | 558 | large procedural landform/architecture candidate; deep audit required |
| forge | 11,123 | 304 | 9 × 8 × 7 | 6 | 0 | compact single workshop |
| hunting_lodge | 12,417 | 333 | 9 × 7 × 7 | 5 | 0 | compact lodge |
| hunting_pit | 7,261 | 189 | 9 × 3 × 7 | 6 | 0 | small pit feature |
| jousting_field | 5,866 | 142 | 11 × 7 × 7 | 6 | 0 | small arena footprint |
| leviathan_cage | 8,483 | 196 | 11 × 7 × 7 | 4 | 0 | small cage feature |
| peat_cutting | 6,691 | 173 | 11 × 6 × 7 | 5 | 0 | small extraction feature |
| timber_stockade | 6,922 | 175 | 9 × 6 × 7 | 4 | 0 | small enclosure |

Coordinate extent is reported as inclusive min-to-max size. Procedural candidates have no literal `block(x,y,z,...)` calls, so literal coordinate extents cannot represent their generated bounds.

## Decision

1. **13 literal-layout candidates** need architectural expansion or a documented role-based exception before they can be considered source-reviewed. Their present authored bounds are only 9–14 blocks across in X/Z and most use 4–7 block types. The source currently reads as compact props/buildings rather than a 150-target-scale set of distinct regional complexes.
2. **dark_citadel** and **dragon_roost** should not be blindly rewritten. Their procedural loops describe much larger forms, but the high loop counts and procedural coordinate calculations need a dedicated TerraScript/performance audit. In particular, verify loop nesting, total worst-case block writes, sampler cost, generated bounds, and whether the structures are architectural/adventure structures rather than natural landmarks.
3. No candidate is promoted to `source-reviewed` or `redesigned-source` by this audit. No acceptance count changes.

## Next implementation order

- First redesign the compact architecture candidates in coherent functional groups: craft/industry (`apothecary_hall`, `basalt_furnace`, `charcoal_kiln`, `forge`), settlement/defence (`bandit_den`, `timber_stockade`), and civic/training/hunting sites (`archery_range`, `bamboo_dojo`, `hunting_lodge`, `hunting_pit`, `jousting_field`, `leviathan_cage`, `peat_cutting`).
- Keep feature IDs and biome eligibility synchronized with each redesign; verify each referenced feature exists before changing any placement.
- Audit the two procedural sources separately before modifying them.
- Rebuild the manifest from actual source state after each tranche. Do not equate source completion with runtime/visual acceptance.

## Inventory reconciliation

At the audited commit, the manifest reports 164 TESF roots: 126 `redesigned-source`, 9 `source-reviewed`, 14 natural/decorative exclusions, and 15 `existing-candidate` roots. This reconciles to 150 architectural candidates plus 14 excluded natural/decorative assets. The accepted runtime/visual count remains 0/150.

The prior tail entry in `R16-STATUS.txt` still reported 122 redesigned and 19 candidates. That status entry was behind the manifest by one tranche and must be reconciled. The 95/55 figures in earlier chat reporting are older still; use the branch manifest as the source of truth for this snapshot.

## Verification limits

- No TerraScript compiler was run.
- No target Terra/PNX runtime was run.
- No generated-world screenshots or placement evidence were available.
- No chunk-boundary, restart, or performance tests were run.
- Branch protection was reported disabled by the GitHub branch endpoint at the audited commit; this audit did not change repository settings.


## Procedural candidate follow-up — loop-volume estimate

A second source pass grouped the three nested coordinate loops in each statement and summed their inclusive iteration volumes:

| Structure | Nested-loop statements | Loop-header count | Candidate voxel iterations (upper bound) | Coordinate bounds |
|---|---:|---:|---:|---|
| `dark_citadel` | 328 | 984 | 234,334 | X -37..37, Y -12..52, Z -50..53 |
| `dragon_roost` | 186 | 558 | 801,870 | X -62..62, Y -4..46, Z -62..62 |

These are static loop-volume estimates, not measured runtime writes. In `dragon_roost`, the largest single nested loop visits a 125×51×125 candidate grid (796,875 iterations) and applies a radial condition before placing blocks; actual placements therefore depend on the condition and sampler output. The `dark_citadel` total is also a sum of loop-body coordinate iterations and may include overwrites between separate passes.

**Performance risk:** both scripts need a targeted rewrite/audit before source review can be closed. Preserve the intended silhouettes and architecture, but eliminate repeated full-volume fills where a boundary/shell pass can express the same geometry, reduce candidate grids, and avoid repeated writes to the same coordinates. Any optimization must be checked against the exact TerraScript semantics and target runtime; no blind change is justified from source counts alone.


## Procedural follow-up — semantics-aware source normalization

The two procedural candidates received a dedicated follow-up pass after the initial loop-volume estimate:

- `fantasy_dark_citadel.tesf`: its 328 deterministic constant-loop statements were replayed in source order. The original source attempted 234,334 writes but produced 132,935 final coordinates; 101,399 writes were overwritten. The source was normalized into 810 non-overlapping cuboids/direct placements that write the same final coordinate-to-block map exactly once (132,935 writes, zero duplicate coordinates, 14 materials).
- `fantasy_dragon_roost.tesf`: the main vertical fill now iterates only to the computed terrain height, retaining the original upper cap of 46. The 125×125 horizontal candidate grid, radial condition, sampler calls and 185 bone geometry statements remain unchanged.
- `tools/audit_r16_procedural_structures.py` now verifies the normalized Dark Citadel coordinates and the Dragon Roost height-loop pattern in CI.

The source-level optimization is not a TerraScript compile or a runtime benchmark. The two structures remain unaccepted and retain their candidate status until the integrated CI run and full design review close. Runtime/visual acceptance remains 0/150.
