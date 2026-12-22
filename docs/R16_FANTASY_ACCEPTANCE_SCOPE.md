# Fantasy R16 — Content Scope and Acceptance Contract

Status: active implementation contract  
Branch: `r16/fantasy-content-completion`  
Repository: `fjdjkd619-source/Fantasy-pack`

## Product goal

Deliver a coherent medieval-fantasy Terra config pack, not a catalog of IDs. The visual language must be consistent across terrain, vegetation, settlements, ruins, landmarks, caves, and coastlines. Existing content is source material to be redesigned; its current presence does not mean it meets R16.

## Required content

### 60 biomes

- **30 grounded regional biomes:** retain believable ecological logic but re-theme them for the fantasy setting. Each needs a distinct regional identity, terrain and surface palette, soil/stone layering where supported, vegetation/trees, water behavior where supported, feature groups, structure compatibility, density/rarity intent, and transition logic inherited from existing supported distribution mechanisms.
- **30 rare/fantasy biomes:** stronger visual identities such as volcanic glass ranges, luminous fungal caverns, ancient root hollows, sky meadows, drowned sanctuaries, and other already catalogued R16 concepts. Each needs a distinct terrain palette, ecological feature set, atmosphere colors, and matching structures.
- A biome is not accepted because a YAML file exists or because it has a temperature/color value. The profile, inheritance, palettes, feature chains, distribution, and thematic coherence must be audited together.

The existing Iteration 13 ordinary-biome passport set is the source inventory for the first 30 grounded profiles. The existing rare-biome catalog and cave profiles are the source inventory for the 30 fantasy profiles. These are candidate inventories, not accepted content.

### 150 structures

Every accepted structure must be a distinct design, not a renamed copy or a small parameter variation. The design brief and implementation must establish:

- purpose, cultural/architectural influence, and regional context;
- recognizable footprint and silhouette;
- coherent layout, circulation, entrances, stairs, and vertical access;
- facade, roofline, supports, openings, and structural logic;
- interior rooms and functional spaces where the building type calls for them;
- material palette and block-state validity against the target pack's known block vocabulary;
- terrain integration and sensible placement constraints;
- bounded generation work appropriate to the target server budget.

Small natural props (single boulders, flower patches, ordinary trees) do not count toward the 150 architectural/adventure structures. Large natural landmarks may count only when they have a distinct authored design and meaningful world role.

The repository currently contains 160 files under `structures/fantasy/` and 160 matching feature YAML files. This is only an inventory. It is not evidence that 150 of them meet the structural brief. Audit and redesign them; do not pad the count with trivial variants.

## Required redesign of inherited content

The fantasy identity must not be limited to the `fantasy/` directories. Rework the base world so that:

- ordinary forests, plains, mountains, deserts, coasts, rivers, and caves use a deliberate fantasy material and vegetation language;
- ordinary vanilla decoration does not overwhelm authored settlements, ruins, or landmarks;
- existing vanilla structures/features that break the setting are removed or replaced only where the current Terra config mechanisms clearly support it;
- biome transitions remain coherent and do not produce abrupt palette or vegetation clashes;
- each region's feature groups are curated rather than receiving the same generic fantasy structure list everywhere;
- base structures are redesigned to match the setting, not simply relabeled.

## Scope of this implementation

Work only on capabilities expressible and verifiable in the existing Terra config pack:
- authoring and redesigning substantial structures;
- biome terrain palettes, supported surface layers, vegetation, landforms and biome-specific feature groups;
- structure-to-biome compatibility;
- feature distribution, rarity, spacing, surface/terrain locators and placement constraints using existing config syntax;
- static biome presentation attributes only where already supported by the current pack.

Skip dynamic seasons, simulated/local weather, dynamic climate, persistent quests/discovery, global structure reservation, guaranteed atomic cross-chunk coordination, arbitrary BlockEntity persistence, custom textures/models, and changes to Terra/PNX/adapter. Do not spend implementation time on these unsupported runtime features. Record them only as excluded limitations, not as active deliverables.

For every code/config change, verify its IDs, YAML structure, TerraScript syntax, block vocabulary, biome suitability, placement scale, and performance cost against repository evidence. A file count or syntactically balanced script is not acceptance.

## Evidence and acceptance states

Use these states independently for each item:

- `candidate`: existing source file or proposed design.
- `authored`: design and implementation are present.
- `static-verified`: YAML/reference/TerraScript source checks pass.
- `runtime-verified`: the target Terra runtime loads and generates it successfully.
- `visually-accepted`: the generated result matches the design brief.
- `accepted`: all applicable checks above are evidenced; any runtime-only property is tested on the target stack.

Never infer runtime or visual acceptance from source-level counts. Keep accepted counters at zero until evidence is recorded.

## Performance constraints

Target deployment baseline: Ryzen 7 5700X host, 2 allocated CPU cores, 4 GB RAM, 15 GB storage. Prefer bounded loops, finite terrain searches, conservative structure footprints, low-frequency placement for large structures, and no repeated expensive sampler or block-read work within the same voxel when a safe local cache is possible. Static operation counts are not benchmark results. Do not trade correctness for blind source-level micro-optimizations.

## Implementation order

1. Establish exact candidate inventories and audit rules for the 30+30 biome set and 150 structures.
2. Re-theme the base biome families and their vegetation/palettes; curate feature groups by region.
3. Redesign and statically verify the 150 structures in coherent architectural tranches.
4. Rebuild structure/biome links and distribution so each region receives appropriate content.
5. Run all static audits, then report runtime/visual tasks that require the user's target server.

## Current baseline (from repository inventory)

- `structures/fantasy/`: 164 TerraScript files.
- `features/fantasy/`: 164 feature YAML files.
- Architectural inventory: 150 candidates after excluding 14 natural/decorative landforms.
- Source redesigns documented: 139; existing source-reviewed architectural candidates: 9; remaining procedural candidates awaiting individual audit: 2.
- Non-abstract biome YAML profiles: 282.
- Ordinary-biome candidates in the Iteration 13 passport set: 30.
- Rare/fantasy biome candidates in the catalog: 30.
- Accepted structures: 0/150.
- Accepted biomes: 0/60.
- Terra runtime and visual acceptance: not established.

These are inventory counts only. The next implementation tranche must improve actual content quality, not merely increase counts.


## Current source inventory update — 2026-12-22

The 13 compact candidates audited in the latest tranche have now been rebuilt as architectural/adventure complexes and moved to `redesigned-source` in the manifest. The source inventory reconciles to 139 redesigned roots, 9 source-reviewed roots, 2 remaining procedural candidates (`fantasy_dark_citadel` and `fantasy_dragon_roost`), and 14 excluded natural/decorative roots. The 60-biome scope audit now resolves all 30 ordinary and 30 rare/fantasy candidate profiles, including parent, palette, feature, color, distribution and inherited structure-target references, with zero static errors and zero warnings. This remains source/static verification only; acceptance remains 0/150 structures and 0/60 biomes.
