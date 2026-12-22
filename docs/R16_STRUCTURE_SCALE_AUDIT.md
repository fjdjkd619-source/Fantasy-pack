# R16 structure scale and role audit

Status: active audit; no runtime or visual acceptance is claimed.

## Why this audit exists

The existing `structures/fantasy/` directory contains both architectural/adventure structures and small environmental props. A file count of 160 therefore cannot be treated as 160 qualifying structures. Small props may remain as decoration, but they do not count toward the required 150.

## Natural/decorative assets excluded from the architectural count

These 14 scripts remain useful as landforms or environmental decoration. They do not count toward the 150 architectural/adventure structures:

| Source | Role |
|---|---|
| `fantasy_elder_tree.tesf` | Giant natural tree landmark |
| `fantasy_floating_island.tesf` | Natural floating landform |
| `fantasy_floating_island_small.tesf` | Natural floating landform |
| `fantasy_floating_island_giant.tesf` | Natural floating landform |
| `fantasy_tidal_trap.tesf` | Tidal natural feature |
| `fantasy_clam_bed.tesf` | Coastal natural prop |
| `fantasy_whale_skeleton.tesf` | Natural fossil landmark |
| `fantasy_mirage_pool.tesf` | Natural water feature |
| `fantasy_wreckers_cove.tesf` | Coastal natural feature |
| `fantasy_salt_blossom_field.tesf` | Natural vegetation feature |
| `fantasy_glacial_chimney.tesf` | Natural glacial formation |
| `fantasy_lake.tesf` | Natural lake formation |
| `fantasy_glacier_rift.tesf` | Natural glacial rift |
| `fantasy_crystal_cluster.tesf` | Natural crystal formation |

Four natural assets that had briefly been converted into buildings were restored from `main`. Their architectural counterparts now use separate structure roots and feature IDs, preserving the natural landform pipeline.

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


## Additional monumental redesigns

- `fantasy_drowned_colonnade.tesf`: rebuilt from a small colonnade into a 37×33 drowned sanctuary precinct with twin colonnades, an inner nave, raised altar and corner pavilions. A follow-up correction fixed the pavilion wall loop's local coordinate scope.
- `fantasy_stone_circle.tesf`: rebuilt into a 41×41 ritual precinct with sixteen standing stones, inner markers, a central altar and four cardinal gates.
- `fantasy_anchor_graveyard.tesf`: rebuilt into a 37×37 walled maritime necropolis with a gate, burial rows, two family mausoleums and a central anchor memorial.
- `fantasy_surface_crystal_garden.tesf`: rebuilt from a small cluster into a 37×37 walled crystal sanctuary with four garden courts, arcades, glazed conservatory, central crystal beacon and corner towers. Replaced unverified block IDs with established vanilla block IDs.

These are source-level redesigns only. None is TerraScript-compiled or runtime/visually accepted yet. Count of identified source redesigns in this audit: 10. Count accepted toward the 150 target remains 0 until the full catalogue audit and runtime evidence are complete.

## Small assets excluded from the 150 architectural count

The following are retained as optional natural/decorative landmarks or props, not counted as qualifying architecture in their current form: `fantasy_elder_tree`, `fantasy_floating_island`, `fantasy_floating_island_small`, `fantasy_floating_island_giant`, `fantasy_clam_bed`, `fantasy_whale_skeleton`, `fantasy_tidal_trap`, and `fantasy_frost_seal`. Other undersized assets remain to be audited; the 150 count is not certified.

## Ordinary biome placement curation status

All 30 profiles listed in `docs/R16_ORDINARY_BIOME_PASSPORTS.md` now have explicit region-matched structure placement. The four river profiles use river-specific structures. The generic eight-structure bundle was removed from the reviewed profiles, and floating-island landforms were removed from ordinary regions. This is a placement-source pass, not a visual or runtime acceptance result.


## Further architectural expansions

- `fantasy_tide_temple.tesf`: expanded to a 33×33 tidal sanctuary with nave, colonnades, side chapels, altar and corner towers.
- `fantasy_sand_oracle.tesf`: expanded to a 33×33 desert oracle temple with courtyard, side archives, processional avenue, altar and sundial.
- `fantasy_fishing_blind.tesf`: replaced a tiny blind with a riverside fishery compound, main hall, loft, smokehouse, storehouse, drying yard, pier and lookout.
- `fantasy_river_weir.tesf`: expanded to a 37-block river dam with sluice channels, control house, mill house and wheel housing.
- `fantasy_salt_pan.tesf`: expanded into a salt-works compound with four evaporation basins, brine channels, pump tower, kiln and storehouse.
- `fantasy_beached_cutter.tesf`: expanded into a large wrecked cutter with a 27-block hull, cargo deck/hold, cabin and masts.
- `fantasy_pearl_diver_camp.tesf`: expanded into a pearl-diving harbour with lodge, gear store, drying racks, pier and lookout tower.

The fishery and pearl harbour avoid barrel/campfire BlockEntity dependencies; the content pack does not rely on unverified container persistence. Total identified source redesigns: 50. Runtime and visual acceptance remain pending.


## Further R16 structural rebuilds

- `fantasy_fossil_gallery.tesf`: replaced a 7×5×5 token fossil display with a 33×33 subterranean archive, side galleries, excavation court and fossil bays.
- `fantasy_olive_press.tesf`: replaced a 9×6×5 press prop with a 31×31 estate, enclosed press hall, crushing court, storage wing and grove terraces.
- `fantasy_canyon_station.tesf`: replaced a 13×8×7 station prop with a 31×21 waystation containing travellers' hall, stable wing, gatehouse, watchtower and bridge approach.
- `fantasy_cliff_signal.tesf`: replaced a narrow signal post with a fortified 23×23 hall and 32-block beacon tower.
- `fantasy_wind_harp.tesf`: replaced a narrow harp prop with a 29×29 resonator sanctuary, four pylons, cross-braced frames and central sound-spire.
- `fantasy_avalanche_fence.tesf`: replaced a short fence with a mountain defence station, stepped retaining barrier, end towers, refuge hall and observation platform.
- `fantasy_caravan_sled.tesf`: replaced a small sled with a winter caravan encampment containing three cargo sleds, two shelters, supply yard, animal pen and lookout.
- `fantasy_cacao_dryer.tesf`: replaced a small drying platform with a cacao estate containing drying hall, fermentation court, storage barn, workers' quarters and planted rows.

Static delimiter checks passed for these eight source files. This is not a TerraScript compile, block-registry check, runtime generation test or visual acceptance. Total identified source redesigns: 25; accepted toward 150: 0 pending full audit and runtime evidence.


## Rare-biome architecture and landform curation

Curated eleven rare/fantasy profiles that previously reused broad generic castle/village/city lists:

- `ANCIENT_HIGHLANDS` and `ANCIENT_HIGHLANDS_MEDITERRANEAN`: ancient cities/oath halls/aqueducts/highland monasteries, with a Mediterranean estate variant.
- `CRYSTAL_HIGHLANDS` and `CRYSTAL_HIGHLANDS_MEDITERRANEAN`: crystal choirs, prism engines, astral gates, star domes and sanctuary architecture.
- `ENCHANTED_GROVE` and `ENCHANTED_GROVE_SUBTROPICAL`: fairy-ring landform, root libraries, witch huts, tree forts, spore gardens, orchid cloisters and apothecary/boardwalk architecture.
- `FANTASY_CANYONLANDS` and `MESQUITE_RIFTS`: cliff dwellings, canyon stations, sandstone mazes, caravanserais, sand oracles and rift outposts.
- `FANTASY_WHISPERING_PLAINS` and `FANTASY_WHISPERING_VALLEYS`: grain markets, raised granaries, harvest fairs, rune libraries, hanging gardens and valley bridges.
- `TIDAL_GROTTO_CLIFFS`: tidal clocks, tide temples, beacons, chart houses and cliff/rope access structures.

Removed floating-island landforms from the canyonlands, mesquite rifts, whispering plains/valleys and tidal grotto cliffs. They remain reserved for a smaller set of rare highland/crystal/enchanted/sky regions. All newly assigned fantasy feature IDs were checked against existing feature YAML filenames; no missing feature-config paths were found in the audited profiles. This remains source-level verification only.


## Fourth structure redesign tranche

- `fantasy_reed_weaver.tesf`: expanded into a marsh weaving compound with a main hall, drying galleries, raised walkways and workers' cottages.
- `fantasy_cliff_kiln.tesf`: expanded into a kiln works with twin chimney chambers, preparation court, storage wing and terraced access.
- `fantasy_ice_dock.tesf`: expanded into a frozen harbour with breakwater, long pier, twin warehouses and lighthouse.
- `fantasy_frost_throne.tesf`: expanded into an ice sanctuary with throne hall, galleries, four towers and a broad forecourt.
- `fantasy_magma_conduit.tesf`: expanded into a geothermal conduit complex with twin towers, channel, inspection walk and control hall.
- `fantasy_tar_extractor.tesf`: expanded into an extraction/refining works with three towers, settling channels, refinery hall and loading platform.
- `fantasy_charcoal_depot.tesf`: expanded into a charcoal works with large storage barn, twin kiln towers, timber racks and workers' hall.

Their feature distributor widths were increased to 1408 blocks to better match the larger footprints. Static source syntax and target runtime validation remain pending.


## Fifth structure redesign tranche

- `fantasy_root_library.tesf`: expanded into a 33×33 underground archive with upper gallery, paired reading wings, archive vaults and central root column.
- `fantasy_orchid_cloister.tesf`: expanded into a 31×31 monastery quadrangle with covered galleries, chapel, dormitory wing, reflecting pool and bell tower.
- `fantasy_mangrove_boardwalk.tesf`: expanded into an elevated stilt settlement with central lodge, four platforms, raised walkways, landing deck and lookout mast.
- `fantasy_rain_court.tesf`: expanded into a 29×29 sanctuary with reflecting pool, four galleries, corner pavilions and shrine hall.

These four scripts passed delimiter-balance checks and contain no obvious container/sign/furnace/campfire BlockEntity block IDs. This is static source inspection only. Total identified source redesigns: 36; accepted toward 150 remains 0 until full source, runtime and visual acceptance.


## Sixth structure redesign tranche

- `fantasy_vent_foundry.tesf`: expanded into a volcanic foundry with twin furnace halls, chimney towers, basalt channels and control court.
- `fantasy_astral_gate.tesf`: expanded into a 31×31 gate sanctuary with twin towers, processional court and inner shrine.
- `fantasy_resin_workshop.tesf`: expanded into a workshop estate with processing hall, drying gallery, storage wing and managed grove.
- `fantasy_moss_cistern.tesf`: expanded into a 29×29 cistern with reservoir, water channels, filtration towers and service court.
- `fantasy_tidal_clock.tesf`: expanded into a 27×27 tidal observatory with central tower, gauge pylons and channels.
- `fantasy_broken_drydock.tesf`: expanded into a ruined shipyard with slipway, retaining terraces, warehouse, crane tower and breakwater.
- `fantasy_resin_distillery.tesf`: expanded into a processing estate with hall, chimney, drying gallery and storage wing.
- `fantasy_silk_prison.tesf`: expanded into a 29×29 multi-wing subterranean prison complex with central hall, cell wings and watch towers.
- `fantasy_polar_survey_camp.tesf`: expanded into a polar research station with main lodge, instrument cabin, stores, observation tower and shelters.

All nine scripts passed delimiter-balance checks and a scan for common container/sign/furnace/campfire BlockEntity IDs. Distributor widths were raised to 1408. These checks do not prove TerraScript compilation or target runtime correctness. Total identified source redesigns: 45; accepted toward 150 remains 0 pending full acceptance evidence.


## Seventh structure redesign tranche

- `fantasy_wrecked_galley.tesf`: rebuilt as a large wrecked ship with tapered hull, cargo hold, stern cabin, broken masts and debris field.
- `fantasy_submerged_lock.tesf`: rebuilt as a canal-lock complex with a broad lock chamber, twin gate towers, sluice gates and service gallery.
- `fantasy_pearl_vault.tesf`: rebuilt as an underwater sanctuary with outer court, four galleries, central vault and luminous pillars.
- `fantasy_sunken_astrolabe.tesf`: rebuilt as a submerged observatory with terraces, star-map rings, central tower and four observation piers.
- `fantasy_prism_engine.tesf`: rebuilt as a crystal-engine sanctuary with four pylons, cross galleries and central prism tower.

All five scripts passed delimiter-balance checks and a scan for common BlockEntity IDs. Feature spacing was increased to 1408 blocks for these larger footprints. Static source checks only; runtime/visual acceptance pending. Total identified source redesigns: 55; accepted toward 150 remains 0 pending full acceptance evidence.


## Eighth structure redesign tranche

- `fantasy_frost_seal.tesf`: rebuilt from a small seal marker into a 29×29 ice sanctuary with perimeter precinct, processional cross, central seal dais, four obelisks and northern shrine. The feature was moved from the natural-landform group into architectural structures and its spacing raised to 1408 blocks.

The script passed delimiter-balance and common BlockEntity-ID scans. It remains source-authored, not TerraScript-compiled or runtime/visually accepted. The 10 non-architectural assets are now tracked separately as natural/decorative features; the remaining 150-file pool is the architectural/adventure target pending individual audit.


## Ninth structure redesign tranche

- `fantasy_fairy_ring.tesf`: converted the small ring feature into a 31×31 fairy-grove sanctuary with standing-stone ring, cardinal pylons, central shrine and canopy landmark.
- `fantasy_spore_garden.tesf`: converted the small fungal patch into a 31×31 glasshouse conservatory with side growing halls and central fungal spire.
- `fantasy_spore_bell.tesf`: converted the small spore marker into a 25×25 sanctuary with a 34-block tower and four buttresses.
- `fantasy_spore_terrace.tesf`: converted the small terrace prop into a four-tier sanctuary with central hall and planted courts.

All four scripts passed delimiter-balance checks. Their feature IDs were moved from natural landforms into architectural structures and their placement spacing increased to 1408 blocks. Total identified source redesigns: 122. Four natural landmark scripts were restored to landform use; their architectural counterparts are separate structures. The 14 natural/decorative assets are excluded, leaving a 150-file architectural target. Acceptance remains pending individual audit and runtime/visual evidence.


## Tenth structure redesign tranche

- `fantasy_hide_tannery.tesf`: rebuilt as a guild compound with work hall, drying galleries, wash court and service yard.
- `fantasy_termite_cathedral.tesf`: rebuilt as a stepped mound cathedral with a high nave and twin spires.
- `fantasy_drowned_greenhouse.tesf`: rebuilt as a submerged glasshouse complex with growing wings and dome towers.
- `fantasy_oil_cistern.tesf`: rebuilt as a large walled reservoir site with intake towers and service hall.
- `fantasy_ranger_outpost.tesf`: rebuilt as a forest station with palisade, lodge and lookout towers.
- `fantasy_quarry_crane.tesf`: rebuilt as a stepped quarry with crane tower, loading platform and workers' hall.
- `fantasy_canopy_walk.tesf`: rebuilt as an elevated canopy route with four platforms, central lodge and lookout mast.
- `fantasy_potter_workshop.tesf`: rebuilt as a pottery guild compound with workshop, twin kiln wings and drying court.
- `fantasy_sundial_plaza.tesf`: rebuilt as a monumental civic plaza with radial colonnades, sundial tower and gate pavilions.
- `fantasy_snow_shelter.tesf`: rebuilt as an alpine refuge compound with protected court, main hall, side shelters and lookout.
- `fantasy_camel_corral.tesf`: rebuilt as a caravan stable compound with large courtyard, stable wings and gate towers.
- `fantasy_sea_organ.tesf`: rebuilt as a coastal organ sanctuary with pipe gallery, central hall and sound towers.
- `fantasy_crystal_choir.tesf`: rebuilt as a crystal temple with monumental nave, side chapels, pillars and upper gallery.
- `fantasy_paper_mill.tesf`: rebuilt as a riverside mill compound with mill hall, channel, drying loft and storage.

All fourteen scripts passed delimiter-balance checks and a scan for common BlockEntity IDs. Their feature distributor widths were set to 1408 blocks. This is source-level validation only; target TerraScript compilation and visual acceptance remain pending.


## Eleventh structure redesign tranche

- `fantasy_falcon_roost.tesf`: rebuilt as a large aerie sanctuary with central tower and four flight platforms.
- `fantasy_fur_trader.tesf`: rebuilt as a northern trading compound with market hall, warehouse and covered stalls.
- `fantasy_mosaic_bath.tesf`: rebuilt as a monumental bathhouse with central pool, galleries and corner pavilions.
- `fantasy_rope_bridge.tesf`: rebuilt as a major bridge crossing with twin gate towers, suspended span and approach plazas.
- `fantasy_sun_tomb.tesf`: rebuilt as a burial precinct with central hall, side crypts and obelisks.
- `fantasy_raised_granary.tesf`: rebuilt as a raised storage estate with central storehouse and four grain towers; a matching feature config was registered.
- `fantasy_winter_arena.tesf`: rebuilt as a winter festival ground with tiered spectator galleries, stage and entrance pavilions.
- `fantasy_sky_burial.tesf`: rebuilt as a highland memorial sanctuary with stepped terraces and central hall.
- `fantasy_toll_barrier.tesf`: rebuilt as a monumental road gate with twin towers, toll hall and processional road.

All nine scripts passed delimiter-balance and common BlockEntity-ID scans. Their feature distributor widths were set to 1408 blocks, and the raised granary feature was added using the repository's existing locator/distributor pattern. Runtime/visual acceptance remains pending.


## Twelfth structure redesign tranche

- `fantasy_net_loft.tesf`: rebuilt as a coastal loft compound with main hall, drying frames, storehouse and landing piers.
- `fantasy_witch_hut.tesf`: rebuilt as a woodland hermitage with walled garden, central hall, twin towers and forest court.
- `fantasy_burial_mound.tesf`: rebuilt as a megalithic earthwork with processional passage, central chamber and side crypts.
- `fantasy_ice_boathouse.tesf`: rebuilt as a frozen harbour with main boathouse, slipway, warehouse and lookout.
- `fantasy_abyss_checkpoint.tesf`: rebuilt as a submerged checkpoint sanctuary with twin towers, hall and beacon pylons.
- `fantasy_basalt_causeway.tesf`: rebuilt as a long elevated causeway with repeated piers, parapets and gate towers.
- `fantasy_ancient_rib_vault.tesf`: rebuilt as a subterranean rib-vault cathedral with side galleries and central memorial chamber.
- `fantasy_harvest_fair.tesf`: rebuilt as a public fairground with market arcade, central stage and four pavilions.
- `fantasy_mountain_viaduct.tesf`: rebuilt as an elevated mountain road with repeated piers, parapets, gate towers and approach ramps.

All nine scripts passed delimiter-balance and common BlockEntity-ID scans. Their feature distributor widths were set to 1408 blocks. Runtime/visual acceptance remains pending.


## Thirteenth structure redesign tranche

- `fantasy_caravan_camp.tesf`: rebuilt as a walled caravanserai with travellers' hall, paired stable wings, market arcade and gate towers.
- `fantasy_sunken_forum.tesf`: rebuilt as an underwater civic forum with central plaza, basilica, colonnades and corner towers.
- `fantasy_spring_bathhouse.tesf`: rebuilt as a thermal bath complex with central pool, galleries and corner pavilions.

All three scripts passed delimiter-balance checks. Their feature distributor widths were set to 1408 blocks. Runtime/visual acceptance remains pending.


## Fourteenth structure redesign tranche

- `fantasy_hanging_garden.tesf`: rebuilt as a four-tier garden with a central tower and raised courts.
- `fantasy_glasshouse.tesf`: rebuilt as a glasshouse conservatory with central nave, side wings and glass towers.
- `fantasy_moon_pavilion.tesf`: rebuilt as a lunar sanctuary with covered galleries, central pavilion and corner towers.
- `fantasy_star_dome.tesf`: rebuilt as an astronomical observatory with central dome hall, four towers and viewing gallery.
- `fantasy_snow_labyrinth.tesf`: rebuilt as a large maze precinct with central sanctuary and gate towers.

All five scripts passed delimiter-balance and common BlockEntity-ID scans. Their feature distributor widths were set to 1408 blocks. Runtime/visual acceptance remains pending.


## Fifteenth structure redesign tranche

- `fantasy_smokehouse.tesf`: rebuilt as a 27×27 food-storage estate with central hall, drying loft and two service wings.
- `fantasy_ice_fang_ring.tesf`: rebuilt as an ice sanctuary with frozen court, twelve monoliths and four gate towers.
- `fantasy_pearl_stair.tesf`: rebuilt as a monumental underwater ascent with eight stepped terraces and an upper sanctuary.
- `fantasy_windmill.tesf`: rebuilt as a large mill estate with central tower, four sail arms and two service wings.
- `fantasy_grain_market.tesf`: rebuilt as a public market with central hall, stall arcades, storehouse and gate pavilions.

All five scripts passed delimiter-balance and common BlockEntity-ID scans. Their feature distributor widths were set to 1408 blocks. Runtime/visual acceptance remains pending.


## Sixteenth structure tranche — separating landforms from architecture

Restored the original natural-landmark scripts for `fantasy_glacial_chimney`, `fantasy_lake`, `fantasy_glacier_rift` and `fantasy_crystal_cluster`; they remain landforms and are excluded from the architectural count. Added four separate architectural counterparts:

- `fantasy_glacial_spire_sanctuary.tesf` — monumental ice-spire sanctuary.
- `fantasy_lakeside_sanctuary.tesf` — submerged lake sanctuary with causeways and towers.
- `fantasy_glacier_rift_bridge.tesf` — large bridge-sanctuary over an ice rift.
- `fantasy_crystal_cathedral.tesf` — full crystal cathedral with central nave and four spires.

Registered four dedicated feature configs and assigned them only to matching regional biomes. All four new scripts passed delimiter-balance checks. Runtime/visual acceptance remains pending.


## Seventeenth structure redesign tranche

- `fantasy_sawmill.tesf`: rebuilt as a riverside work estate with main hall, water channel, log galleries and storage wing.
- `fantasy_tree_fort.tesf`: rebuilt as a 31×31 canopy refuge with central trunk tower, four platforms and connecting walks.
- `fantasy_hay_barn.tesf`: rebuilt as an agricultural estate with two-level barn, paired wings and loading galleries.
- `fantasy_woodland_school.tesf`: rebuilt as a campus with central hall, classroom wings, courtyard and bell tower.
- `fantasy_sandstone_maze.tesf`: rebuilt as a monumental labyrinth with layered corridors, central sanctuary and gate towers.
- `fantasy_avalanche_shelter.tesf`: rebuilt as an alpine refuge with snow court, shelter hall, sleeping wings and lookout.
- `fantasy_jaguar_court.tesf`: rebuilt as a ceremonial precinct with stepped plaza, central sanctuary and four pillars.
- `fantasy_coastal_beacon.tesf`: rebuilt as a lighthouse complex with seawall platform, keeper's hall and beacon tower.

All eight scripts passed delimiter-balance checks. Their feature distributor widths were set to 1408 blocks. Runtime/visual acceptance remains pending.


## Eighteenth structure redesign tranche

- `fantasy_oath_hall.tesf`: rebuilt as a ceremonial hall with nave, side galleries, upper balcony and entrance tower.
- `fantasy_homestead.tesf`: rebuilt as a rural estate with central hall, outbuildings, garden and lookout.
- `fantasy_tide_chart_house.tesf`: rebuilt as a coastal navigation observatory with chart hall, archive wings, beacon tower and landing pier.
- `fantasy_ashen_sky_observatory.tesf`: rebuilt as a monumental observatory with dome hall, four towers and viewing gallery.
- `fantasy_wraithbone_ossuary.tesf`: rebuilt as an underground ossuary with paired galleries and central memorial chamber.
- `fantasy_caravanserai.tesf`: rebuilt as a permanent trade inn with walled courtyard, central hall and merchant wings.
- `fantasy_aspen_moot_hall.tesf`: rebuilt as a forest civic hall with council wings, galleries and lookout.
- `fantasy_high_pass_monastery.tesf`: rebuilt as a mountain monastery with chapel, cloister and residential wings.
- `fantasy_ruined_watchtower.tesf`: rebuilt as a ruined tower precinct with broken outer ward and central keep.
- `fantasy_echo_labyrinth.tesf`: rebuilt as a large labyrinth with layered corridor rings and central chamber.

All ten scripts passed delimiter-balance checks. Their feature distributor widths were set to 1408 blocks. Runtime/visual acceptance remains pending.


## Existing large-structure source review

The following nine existing roots were retained rather than rebuilt because their source already contains large, distinct architecture/complex layouts. All passed delimiter-balance checks and have substantial block-placement source. They are marked `source-reviewed`, not accepted:

- `fantasy_water_bridge.tesf`
- `fantasy_village.tesf`
- `fantasy_ancient_sanctuary.tesf`
- `fantasy_ancient_city.tesf`
- `fantasy_castle_keep.tesf`
- `fantasy_underground_catacombs.tesf`
- `fantasy_underground_crypt.tesf`
- `fantasy_underground_hall.tesf`
- `fantasy_rune_library.tesf`

Their TerraScript compilation, block-state compatibility, generation placement, visual quality, chunk-boundary behavior and performance still require target-server evidence.


## Nineteenth structure redesign tranche — 13 compact candidates

Rebuilt 13 previously compact candidates into larger architectural/adventure complexes: apothecary hall, archery range, bamboo dojo, bandit den, basalt furnace, charcoal kiln, forge, hunting lodge, hunting pit, jousting field, leviathan cage, peat-cutting works and timber stockade. The tranche contains 34,669 literal block placements after a circulation pass that opened building entrances and the stockade gate. Feature IDs and root IDs were preserved; no new feature registration was required. The exact bounds, source counts and design notes are in `docs/R16_ARCHITECTURAL_REDESIGN_TRANCHE_2026-12-22.md`.

These 13 are `redesigned-source`, not runtime-accepted. Static syntax and reference validation do not prove that the structures generate or render correctly.

## Twentieth iteration — procedural candidates

- Dark Citadel: normalized 234,334 attempted writes to 132,935 unique final coordinates, preserving the deterministic final block map and removing 101,399 overwritten writes.
- Dragon Roost: replaced the fixed 51-step vertical scan with a computed-height loop while retaining the original upper cap and horizontal sampling logic.
- Added an automated source audit for both changes and integrated it into static CI.

The 150-target manifest now reconciles to 139 `redesigned-source`, 9 `source-reviewed`, and 2 procedural candidates under final source review. The 60-biome source audit resolves 30 ordinary and 30 rare/fantasy profiles with zero static errors and zero warnings. These are source/static states only; accepted counters remain 0/150 structures and 0/60 biomes.
