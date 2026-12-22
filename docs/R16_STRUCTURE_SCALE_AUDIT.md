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
