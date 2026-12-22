# R16 — architectural redesign tranche (2026-12-22)

Branch: `r16/fantasy-content-completion`

## Scope

The 13 compact structure roots previously classified as `existing-candidate` were rewritten as larger architectural/adventure complexes. Existing root IDs and feature references were retained; this tranche changes only the TESF source geometry.

## Results

| Structure root | Literal block placements | Coordinate bounds (inclusive) |
|---|---:|---|
| `fantasy_apothecary_hall` | 2,487 | 2,481 | X -14..14; Y 0..9; Z -11..16 |
| `fantasy_archery_range` | 1,937 | 1,935 | X -16..16; Y 0..10; Z -13..13 |
| `fantasy_bamboo_dojo` | 2,301 | 2,297 | X -15..15; Y 0..10; Z -13..13 |
| `fantasy_bandit_den` | 3,742 | 3,738 | X -16..16; Y -1..14; Z -14..14 |
| `fantasy_basalt_furnace` | 2,755 | 2,753 | X -14..14; Y 0..19; Z -12..13 |
| `fantasy_charcoal_kiln` | 1,907 | 1,905 | X -15..15; Y 0..7; Z -13..14 |
| `fantasy_forge` | 2,614 | 2,608 | X -14..14; Y 0..20; Z -12..12 |
| `fantasy_hunting_lodge` | 2,582 | 2,572 | X -15..15; Y 0..15; Z -13..13 |
| `fantasy_hunting_pit` | 2,626 | 2,622 | X -15..15; Y 0..10; Z -14..14 |
| `fantasy_jousting_field` | 2,598 | 2,590 | X -16..16; Y 0..12; Z -12..12 |
| `fantasy_leviathan_cage` | 3,139 | 3,137 | X -15..15; Y 0..16; Z -15..15 |
| `fantasy_peat_cutting` | 2,060 | 2,054 | X -16..16; Y 0..10; Z -13..13 |
| `fantasy_timber_stockade` | 3,921 | 3,893 | X -16..16; Y 0..15; Z -15..15 |

**Total:** 34,669 literal `block(...)` calls across 13 roots. Source sizes and status values are synchronized in `docs/R16_150_STRUCTURE_MANIFEST.md`.

## Design coverage

- Apothecary Hall: greenhouse atrium, herb beds, laboratory counters, shelving, and cloister wings.
- Archery Range: covered firing gallery, marked lanes, multi-target berm, coaching stations, and scoring towers.
- Bamboo Dojo: enclosed garden compound, central training hall, meditation pavilion, bamboo grove, and practice stations.
- Bandit Den: fortified enclosure, gatehouse, watch towers, store/bunk areas, and an escape passage.
- Basalt Furnace: multi-stack industrial hall, flues, furnace banks, gantry, and slag/service perimeter.
- Charcoal Kiln: multiple kiln forms, drying shed, timber stacks, work yard, and perimeter fence.
- Forge: high nave, paired hearths, chimney, smithing stations, quench trough, and side workshops.
- Hunting Lodge: main lodge, hearth/trophy gallery, side annexes, kennels, and service yard.
- Hunting Pit: stepped excavation, central holding cage, keeper shelters, towers, and perimeter access.
- Jousting Field: sand track, grandstands, end pavilions, towers, and stable wings.
- Leviathan Cage: reinforced water basin, cage structure, keeper towers, gantries, and mooring piers.
- Peat Cutting: drainage grid, raised causeways, cutting shed, drying stacks, crane platform, and cabins.
- Timber Stockade: double palisade, corner bastions, gatehouse, barracks, command hall, and wall walkways.

## Static authoring checks performed

- All 13 roots were fetched after write and scanned for literal `block(x,y,z,...)` calls.
- 34,669 calls were recognized with integer X/Y/Z arguments.
- 82 unique literal block identifiers were present across the tranche.
- A follow-up circulation pass added two-block doorway openings to the authored building shells and a central gate opening to the timber stockade. The hunting lodge's entity-only `item_frame` placement was replaced with a block-based bookshelf display.
- Existing structure root names and feature IDs were preserved.

## Limitations and open work

This report does not certify TerraScript compilation, target-version Bedrock block registry compatibility, block states, Terra config loading, PNX adapter behavior, terrain-aware placement, cross-chunk writes, restart persistence, generation performance, or visual quality. The static source scan is not a runtime test.

The two remaining source candidates, `fantasy_dark_citadel` and `fantasy_dragon_roost`, require a separate semantics-aware optimization review. The previous loop-volume audit estimated 234,334 candidate coordinate iterations for Dark Citadel and 801,870 for Dragon Roost; these are static upper-bound estimates, not measured writes or timings.

**Acceptance remains 0/150 structures and 0/60 biomes.** The user’s final runtime/visual acceptance is still pending.
