# Fantasy R16 — Iteration 11 engineering record

Date: 2026-12-22  
State: configured and statically audited; runtime acceptance pending.

## Architecture tranche

Six new independently authored TerraScript structure roots were added. Each has a separate feature config, deterministic `PADDED_GRID` distributor salt, surface locator, and biome registration. The structure scripts use only literal `block(x, y, z, "...")` placements and block IDs already present elsewhere in the baseline pack.

| Structure ID | Architectural function | Distinct components | Placement biomes |
|---|---|---|---|
| `fantasy_high_pass_monastery` | High-altitude monastic hospice | Chapel and bell turret, cloister court, dormitory wing with loft stair, refectory/kitchen wing, herb beds and entrance gate | `SNOWY_MOUNTAINS` |
| `fantasy_ashen_sky_observatory` | Volcanic astronomical station | Basalt ring foundation, central instrument tower, glazed stellar crown, four cardinal sighting pylons, south processional approach | `FROSTFIRE_CALDERA`, `OBSIDIAN_CROWN_RANGE` |
| `fantasy_aspen_moot_hall` | Woodland civic assembly hall | Timber-framed public chamber, speaker's dais, bench banks, archive annex, porch and peaked roof | `BIRCH_FOREST`, `GOLDEN_ASPEN_SANCTUM` |
| `fantasy_wraithbone_ossuary` | Steppe funerary/reliquary precinct | Enclosed memorial court, central ossuary chapel, four satellite kiosks, processional axis and varied stelae | `WRAITHBONE_STEPPE` |
| `fantasy_glasswind_wayhouse` | Badlands caravan customs stop | L-shaped court, records office, weighing platform, sheltered animal bays, cistern, gate canopy and banners | `GLASSWIND_BADLANDS` |
| `fantasy_tide_chart_house` | Coastal navigation/survey house | Octagonal chart hall, compass inlay, map desks, upper gallery, connected stair and calibrated tide staff | `SAPPHIRE_TIDAL_REACH` |

### New geometry audit

The six scripts contain 3,707 unique block placements after duplicate-coordinate elimination. Per structure: 8–21 distinct block IDs, coordinate bounds recorded in `reports/iteration11-geometry-audit.json`. The audit confirms:

- every statement in the new scripts matches the literal `block()` statement form;
- no duplicate final coordinates remain;
- every block ID is already used elsewhere in the baseline pack;
- all six feature configs target the intended structure ID;
- all six features are registered in their listed biome profiles;
- the six newly assigned distributor salts are unique within this tranche.

An additional scan of all 160 fantasy structure roots found no exact source duplicates and no matching normalized literal-placement signatures. This does not prove that architectural concepts, room layouts, or generated outcomes are all sufficiently distinct.

This is source-level validation only. It is not a TerraScript compile, target-server block-registry check, terrain-fit test, chunk-boundary test, visual review, or gameplay acceptance.

## Biome climate tranche

Added explicit temperature, downfall/precipitation, fog, water, sky, grass, and foliage attributes to 12 rare-fantasy profiles that previously relied on inherited environment values alone:

`ANCIENT_HIGHLANDS`, `ANCIENT_HIGHLANDS_MEDITERRANEAN`, `BASALT_SMOKER_FIELD`, `CRYSTAL_HIGHLANDS`, `CRYSTAL_HIGHLANDS_MEDITERRANEAN`, `ENCHANTED_GROVE`, `ENCHANTED_GROVE_SUBTROPICAL`, `FANTASY_CANYONLANDS`, `FANTASY_WHISPERING_PLAINS`, `FANTASY_WHISPERING_VALLEYS`, `MESQUITE_RIFTS`, and `TIDAL_GROTTO_CLIFFS`.

The 30 designated rare-fantasy profiles now all expose the five required explicit climate/atmosphere fields audited by `tools/audit_r16_biome_profiles.py`. Their current palette/feature/parent signatures are distinct (30/30). This does not prove that the rendered ecosystems are visually distinctive or correctly distributed in generated worlds.

## Validation and counts

Reports are stored in `reports/`:

- `iteration11-static-validation.json` — full YAML/reference/delimiter static validation.
- `iteration11-geometry-audit.json` — six new structure roots and feature links.
- `iteration11-biome-climate-tranche.json` — 12 biome attribute updates.
- `iteration11-biome-profile-audit.json` — 30 designated rare profiles audited for explicit climate fields and distinct config signatures.
- `iteration11-structure-distinctness.json` — exact-source and normalized literal-placement duplicate scan for all 160 fantasy structure roots.
- `iteration11-terrascript-performance.json` — static TerraScript source counters; not runtime profiling.
- `r16_catalog.json` — refreshed machine-readable biome and structure inventory including climate fields.

Current inventory from the static validator: 1,046 YAML files parsed, 0 parse errors, 282 configured non-abstract biomes, 30 designated rare-fantasy IDs, 482 feature configs, 500 registered structure resources, 447 TerraScript files and 160 fantasy structure roots. Fully accepted objects remain 0 structures and 0 biomes because no Terra/PNX runtime or visual acceptance was performed.

## Known limitations carried forward

1. No target Terra + PNX adapter runtime is available in this work session; no server launch or chunk generation was run.
2. The target PNX/Bedrock block registry has not been queried. New structures use only block IDs already used elsewhere in this config pack, which is not a substitute for checking the exact target server registry.
3. Surface locators and local pattern checks do not prove large-structure terrain fit, inter-chunk atomicity or non-overlap with unrelated feature candidates.
4. Dynamic seasons, local weather events, persistent discovery chains, global structure reservations, BlockEntity restoration, and disabling external vanilla structures still need runtime/adapter work as detailed in `R16_ENGINE_ADAPTER_GAPS.md`.
5. The 201 remaining `getBlock()` calls are not mass-rewritten. Some occur in vegetation/cave code where material identity is required; each use needs semantic review before optimization.

## Next development focus

- Audit and redesign the weakest existing large/small structure roots; prioritize interior access, room connectivity, roof profiles and non-flat foundations.
- Complete a comparable passport/quality audit for 30 ordinary biome profiles, then address shared base-biome visual conflicts.
- Improve terrain-fit locators where supported by the actual Terra addon schema; do not simulate global reservations in YAML.
- Continue documenting runtime/adapter tasks separately and retain zero acceptance counts until actual tests exist.
