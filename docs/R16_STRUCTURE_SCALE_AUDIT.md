# R16 structure scale and role audit

Status: active audit; no runtime or visual acceptance is claimed.

## Why this audit exists

The existing `structures/fantasy/` directory contains both architectural/adventure structures and small environmental props. A file count of 160 therefore cannot be treated as 160 qualifying structures. Small props may remain as decoration, but they do not count toward the required 150.

## Source-confirmed exclusions from the 150-structure architectural target

| Source | Observed source footprint / form | Role |
|---|---|---|
| `fantasy_clam_bed.tesf` | Small ground-level cluster, about 11×1×3 | Natural prop |
| `fantasy_avalanche_fence.tesf` | Narrow linear fence | Terrain/safety prop |
| `fantasy_caravan_sled.tesf` | Small vehicle-like object | Decorative prop |
| `fantasy_cacao_dryer.tesf` | Small utility platform | Utility prop |
| `fantasy_bell_tower.tesf` (before R16 redesign) | 5×12×5 | Undersized standalone building |

These assets should remain available as biome decoration where appropriate. They are not substitutes for castles, settlements, monasteries, keeps, cities, fortifications, or other substantial authored structures.

## R16 redesign completed in source

### `fantasy_bell_tower.tesf`

Replaced the former 5×12×5 object with a monumental fortified tower design:
- 17×17 footprint and 36-block authored vertical extent;
- reinforced corner piers and thick perimeter walls;
- ground-level entrance and three interior gallery levels;
- stair flights, upper bell chamber, bell support frame;
- projecting cornice, crenellated parapet, stepped roof and crown.

The source is authored but **not yet TerraScript-compiled, runtime-tested, or visually accepted**. Block-state compatibility, stair orientation, the exact `if` expression semantics, collision with uneven terrain, and actual rendered geometry must be verified on the target Terra runtime.

## Acceptance rule

Only a unique architectural/adventure design with a substantial authored footprint, coherent circulation, silhouette, material language, and regionally appropriate placement can count toward 150. Decorative props remain useful but are tracked separately. The accepted counter stays at zero until static checks and runtime/visual evidence are recorded.


## Additional R16 source redesigns

- `fantasy_alpine_chapel.tesf`: replaced a 7×9×9 literal-block chapel with a cross-plan church complex, transept, rear sanctuary, nave galleries, seating, high windows and a 25+ block bell tower. Authored source only; target runtime checks pending.
- `fantasy_amphitheatre.tesf`: replaced a 9×7×6 object with a 37×37 open-air arena, multiple stepped seating terraces, radial aisles and perimeter arcade. Authored source only; target runtime checks pending.
- `fantasy_abandoned_mine.tesf`: replaced a 7×5×5 object with a broad entrance complex, underground hall, timber roof frames, rail/ore work area and branching side chambers. Authored source only; target runtime checks pending.

These are architectural-scale source redesigns, not accepted structures. No TerraScript compiler or target runtime was available to validate syntax, block states, terrain fit, or visual output.

- `fantasy_aqueduct.tesf`: expanded to a 49-block-long raised waterway with repeated load-bearing piers, channel, parapets and inspection platforms.
- `fantasy_abyssal_spire.tesf`: expanded to a 25×25 foundation and 45-block tower with buttresses, interior chamber levels, luminous core and observation crown.
Both are authored only; runtime/visual acceptance pending.


## Biome placement curation — tranche 1 (8 ordinary profiles)

Removed the generic eight-structure bundle and floating-island landform bundle from eight ordinary profiles. Replaced with existing region-matched feature IDs:

| Biome | Curated structures | Landforms |
|---|---|---|
| ARCHIPELAGO | coastal beacons, tide-chart houses, tide temples, beached cutters, pearl-diver camps, rope bridges | none; floating-island landforms removed |
| ARID_PALE_GARDEN | sand oracles, caravanserais, ruined watchtowers, homesteads | pale-moss boulders |
| ARID_PALE_GARDEN_COAST | coastal beacons, tide-chart houses, beached cutters, pearl-diver camps | none |
| ARID_PALE_GARDEN_RIVER | river weirs, rope bridges, fishing blinds | none |
| ARID_SPIKES | mob rooms, sparse fossils, caravanserais, sand oracles, salt pans, bandit dens, ruined watchtowers | none |
| ASPEN_FOREST | aspen moot halls, woodland schools, ranger outposts, hunting lodges, homesteads | none |
| AZALEA_FOREST | apothecary halls, orchid cloisters, tree forts, woodland schools, villages | mossy boulders |
| BADLANDS | sandstone mazes, cliff dwellings, canyon stations, fossil galleries, wind harps, bandit dens | none |

All referenced feature IDs were matched to existing feature configs by ID before editing. This tranche improves biome compatibility and suppresses anomalous floating-island spawns in ordinary regions. It does not claim that each referenced structure's architecture has passed the 150-structure quality audit. Static YAML parsing and runtime generation remain pending.
