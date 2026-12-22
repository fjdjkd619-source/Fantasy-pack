# Fantasy R16 — execution ledger

Branch: `r16/fantasy-content-completion`

This ledger tracks source/config work on the R16 Fantasy pack. It is not a runtime acceptance register; the manifest and acceptance-scope documents remain authoritative for inventory and acceptance states.

## Iteration 19 — 13 compact structure redesigns

**Scope:** the 13 compact roots previously marked `existing-candidate`.

**Completed**
- Rebuilt apothecary hall, archery range, bamboo dojo, bandit den, basalt furnace, charcoal kiln, forge, hunting lodge, hunting pit, jousting field, leviathan cage, peat-cutting works and timber stockade.
- Added explicit circulation openings and a central stockade gate opening.
- Replaced an entity-only trophy-display placement with a block-based display.
- Preserved all root IDs and existing feature references.
- Reconciled manifest source sizes and statuses.

**Evidence**
- 34,669 literal block placements across the 13 roots.
- Static YAML/TerraScript validation passed on the source tranche.
- 60-biome source audit resolved all 30 ordinary and 30 rare/fantasy candidates with zero errors and zero warnings.

**Limitations**
- No TerraScript compiler or target runtime test.
- No target Bedrock block-registry check for every emitted ID.
- No generated-world screenshots or visual acceptance.

## Iteration 20 — two procedural structure audits

**Dark Citadel**
- Replayed the original 328 constant-loop statements in source order.
- Original writes: 234,334; final unique coordinates: 132,935; overwritten writes: 101,399 (43.27%).
- Normalized the source to 810 non-overlapping cuboids/direct placements, writing each final coordinate once.
- Final coordinate map is preserved; 14 materials remain.
- Added automated unique-coordinate verification.

**Dragon Roost**
- Replaced the fixed vertical scan with a loop bounded by the computed terrain height, retaining the original maximum cap of 46.
- Preserved the horizontal candidate grid, radial condition, samplers and bone geometry.
- Added automated source-pattern verification.

**Evidence**
- New tool: `tools/audit_r16_procedural_structures.py`.
- Integrated into `.github/workflows/r16-static-validation.yml`.
- Official TerraScript `block()` semantics documented in `docs/R16_PROCEDURAL_STRUCTURE_AUDIT_2026-12-22.md`.

**Limitations**
- Static equivalence and loop-bound checks are not a TerraScript compile or runtime benchmark.
- Both structures remain source candidates pending complete design review and target-runtime verification.

## Iteration 21 — next work

1. Run and inspect the latest static CI result after all source/documentation commits.
2. Close the procedural-candidate design review: confirm Dark Citadel and Dragon Roost meet the architectural/adventure counting criteria; redesign or replace either if they do not.
3. Reconcile all 150 structure roots against the manifest and scale criteria; do not promote status from syntax alone.
4. Continue auditing the 60-biome set for biome-specific feature suitability and meaningful distribution, beyond reference resolution.
5. Keep static CI green; record each change and its evidence here and in `R16-STATUS.txt`.
6. Leave accepted counters at 0/150 structures and 0/60 biomes until target Terra/PNX runtime generation and visual acceptance evidence exists.

## Current inventory snapshot

- Architectural targets: 150.
- Manifest states: 138 `redesigned-source`, 12 `source-reviewed`, 0 `existing-candidate`.
- Natural/decorative exclusions: 14.
- Biome scope: 30 ordinary + 30 rare/fantasy profiles.
- Static 60-biome audit: 60/60 found, zero errors, zero warnings.
- Runtime/visual accepted: 0/150 structures, 0/60 biomes.
