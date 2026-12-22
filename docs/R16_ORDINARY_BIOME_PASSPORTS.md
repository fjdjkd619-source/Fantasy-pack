# R16 — Ordinary Biome Passports (Iteration 13)

Static catalog of 30 ordinary profiles from the Iteration 12 climate tranche.

> These passports preserve local YAML declarations. They do not flatten Terra inheritance or claim runtime/visual acceptance.

## ARCHIPELAGO

- Source: `biomes/land/maritime/wet/archipelago.yml`
- Class: land
- Vanilla mapping: `minecraft:beach`
- Inherits: `['ENVIRONMENT_LAND_MARITIME_WET', 'EQ_ERODED_COAST', 'CARVING_OCEAN', 'BASE']`
- Tags: `LAND_CAVES, USE_RIVER`
- Local palette entries / slant profiles: 4 / 1
- Climate: `{"terra:biome/temperature": 0.48, "terra:biome/downfall": 0.62, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#78969a", "terra:biome/water_color": "#4d8793", "minecraft:visual/water_fog_color": "#4d8793", "minecraft:visual/sky_color": "#9bb4b2", "terra:biome/grass_color": "#789d79", "terra:biome/foliage_color": "#648c6b"}`
- Local feature groups:
  - **flora** (1): GRASS
  - **landforms** (3): FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (8): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES

- Status: `static_profile_documented_not_runtime_accepted`

## ARID_PALE_GARDEN

- Source: `biomes/land/unique/pale_garden/dry/arid_pale_garden.yml`
- Class: land
- Vanilla mapping: `minecraft:pale_garden`
- Inherits: `['ENVIRONMENT_LAND_DRY_WARM_SEMI_ARID', 'PALE_GARDEN']`
- Tags: `RESIN_ROOTS, USE_ARID_PALE_GARDEN_RIVER`
- Local palette entries / slant profiles: 3 / 0
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - **flora** (7): GRASS, PALE_MOSS_CARPET, EYEBLOSSOM_PATCH, CAVE_GLOW_LICHEN, CACTUS_SPARSE, DEAD_BUSHES, DRY_GRASS
  - **trees** (3): DEAD_PALE_FOREST_TREES, DENSE_FALLEN_PALE_OAK_TREES, PALE_OAK_BUSHES
  - **landforms** (4): PALE_MOSSY_BOULDERS, FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (8): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES

- Status: `static_profile_documented_not_runtime_accepted`

## ARID_PALE_GARDEN_COAST

- Source: `biomes/land/unique/pale_garden/dry/arid_pale_garden_coast.yml`
- Class: land
- Vanilla mapping: `minecraft:pale_garden`
- Inherits: `['ENVIRONMENT_LAND_DRY_WARM_SEMI_ARID', 'ARID_PALE_GARDEN']`
- Tags: `RESIN_ROOTS, USE_ARID_PALE_GARDEN_RIVER`
- Local palette entries / slant profiles: 2 / 0
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - **landforms** (3): FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (8): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES

- Status: `static_profile_documented_not_runtime_accepted`

## ARID_PALE_GARDEN_RIVER

- Source: `biomes/river/unique/dry/arid_pale_garden_river.yml`
- Class: river
- Vanilla mapping: `minecraft:river`
- Inherits: `['ENVIRONMENT_LAND_DRY_WARM_SEMI_ARID', 'EQ_GLOBAL_RIVER', 'CARVING_OCEAN', 'ARID_PALE_GARDEN_COAST']`
- Tags: `none locally declared`
- Local palette entries / slant profiles: 0 / 0
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - None locally declared; profile relies on inheritance or has no local feature group.

- Status: `static_profile_documented_not_runtime_accepted`

## ARID_SPIKES

- Source: `biomes/land/dry/desert/red/arid_spikes.yml`
- Class: land
- Vanilla mapping: `minecraft:badlands`
- Inherits: `['ENVIRONMENT_LAND_DRY_RED_DESERT', 'COLOR_XERIC', 'EQ_SPIKES', 'CARVING_LAND', 'ORES_GOLD', 'BASE']`
- Tags: `LAND_CAVES, USE_RED_DESERT_RIVER`
- Local palette entries / slant profiles: 3 / 10
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - **preprocessors** (1): DEL_FLOATING_BLOCKS
  - **flora** (5): GRASS, POPPY_PATCH, DANDELION_PATCH, CACTUS_SPARSE, DRY_GRASS
  - **trees** (4): OAK_BUSHES, SPARSE_OAK_TREES, SPARSE_FALLEN_OAK_TREES, DEAD_TREES_SPARSE
  - **structures** (11): MOB_ROOMS, SPARSE_FOSSILS, FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_WIND_HARPS
  - **landforms** (3): FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT

- Status: `static_profile_documented_not_runtime_accepted`

## ASPEN_FOREST

- Source: `biomes/land/continental/monsoon_continental/forest/aspen_forest.yml`
- Class: land
- Vanilla mapping: `minecraft:birch_forest`
- Inherits: `['ENVIRONMENT_LAND_CONTINENTAL_MONSOON', 'EQ_MULTI_TERRACED_LAND', 'CARVING_LAND', 'BASE']`
- Tags: `LAND_CAVES, USE_RIVER`
- Local palette entries / slant profiles: 3 / 2
- Climate: `{"terra:biome/temperature": 0.88, "terra:biome/downfall": 0.92, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#788f83", "terra:biome/water_color": "#4d8990", "minecraft:visual/water_fog_color": "#4d8990", "minecraft:visual/sky_color": "#91a99a", "terra:biome/grass_color": "#5d9564", "terra:biome/foliage_color": "#477d55"}`
- Local feature groups:
  - **flora** (8): GRASS, POPPY_PATCH, DANDELION_PATCH, ROSE_BUSH_PATCH, PEONY_PATCH, LILAC_PATCH, LILY_OF_THE_VALLEY_PATCH, PUMPKIN_PATCHES
  - **trees** (4): SEASONAL_TREES, SPARSE_FALLEN_BIRCH_TREES, SPARSE_SPRUCE_TREES, SPARSE_FALLEN_ASPEN_TREES
  - **landforms** (3): FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (9): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_WOODLAND_SCHOOLS

- Status: `static_profile_documented_not_runtime_accepted`

## AZALEA_FOREST

- Source: `biomes/land/temperate/subtropical_humid/forest/azalea_forest.yml`
- Class: land
- Vanilla mapping: `minecraft:forest`
- Inherits: `['ENVIRONMENT_LAND_TEMPERATE_SUBTROPICAL_HUMID', 'EQ_MULTI_TERRACED_LAND', 'CARVING_LAND', 'BASE']`
- Tags: `LAND_CAVES, USE_RIVER`
- Local palette entries / slant profiles: 4 / 3
- Climate: `{"terra:biome/temperature": 0.88, "terra:biome/downfall": 0.92, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#788f83", "terra:biome/water_color": "#4d8990", "minecraft:visual/water_fog_color": "#4d8990", "minecraft:visual/sky_color": "#91a99a", "terra:biome/grass_color": "#5d9564", "terra:biome/foliage_color": "#477d55"}`
- Local feature groups:
  - **flora** (10): TALL_GRASS, DRY_GRASS, POPPY_PATCH, DANDELION_PATCH, ROSE_BUSH_PATCH, PEONY_PATCH, LILAC_PATCH, LILY_OF_THE_VALLEY_PATCH, BUSH, AZALEA_BLOCK
  - **trees** (4): DENSE_AZALEA_TREE_PATCHES, SUBTROPICAL_BUSHES, SPARSE_DARK_OAK_TREE_PATCHES, SPARSE_FALLEN_DARK_OAK_TREES
  - **landforms** (5): MOSSY_BOULDERS, SMALL_MOSSY_BOULDER_PATCHES, FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (9): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_APOTHECARY_HALLS

- Status: `static_profile_documented_not_runtime_accepted`

## BADLANDS

- Source: `biomes/land/dry/desert/red/badlands.yml`
- Class: land
- Vanilla mapping: `minecraft:badlands`
- Inherits: `['COLOR_XERIC', 'ENVIRONMENT_LAND_DRY_RED_DESERT', 'EQ_STRATIFIED_LAND', 'CARVING_LAND', 'ORES_GOLD', 'BASE']`
- Tags: `LAND_CAVES, USE_RED_DESERT_RIVER`
- Local palette entries / slant profiles: 2 / 1
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - **flora** (2): CACTUS_SPARSE, DRY_GRASS
  - **landforms** (3): FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (9): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_BANDIT_DENS

- Status: `static_profile_documented_not_runtime_accepted`

## BADLANDS_BUTTES

- Source: `biomes/land/dry/desert/red/badlands_buttes.yml`
- Class: land
- Vanilla mapping: `minecraft:badlands`
- Inherits: `['ENVIRONMENT_LAND_DRY_RED_DESERT', 'EQ_ROCKY_BUTTES', 'CARVING_LAND', 'ORES_GOLD', 'BASE']`
- Tags: `LAND_CAVES, USE_RED_DESERT_RIVER`
- Local palette entries / slant profiles: 3 / 4
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - **flora** (3): CACTUS_SPARSE, GRASS_SPARSE, DRY_GRASS
  - **trees** (2): OAK_BUSH_PATCHES, DEAD_TREES_SPARSE
  - **landforms** (3): FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (9): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_CANYON_STATIONS

- Status: `static_profile_documented_not_runtime_accepted`

## BADLANDS_RIVER

- Source: `biomes/river/dry/desert/badlands_river.yml`
- Class: river
- Vanilla mapping: `None`
- Inherits: `['EQ_GLOBAL_RIVER', 'CARVING_OCEAN', 'BADLANDS']`
- Tags: `none locally declared`
- Local palette entries / slant profiles: 0 / 0
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - None locally declared; profile relies on inheritance or has no local feature group.

- Status: `static_profile_documented_not_runtime_accepted`

## BAMBOO_JUNGLE

- Source: `biomes/land/tropical/equatorial/forest/bamboo_jungle.yml`
- Class: land
- Vanilla mapping: `minecraft:bamboo_jungle`
- Inherits: `['ENVIRONMENT_LAND_TROPICAL_EQUATORIAL', 'EQ_MULTI_TERRACED_LAND', 'CARVING_LAND', 'BASE']`
- Tags: `LAND_CAVES, JUNGLE_CAVES, USE_TROPICAL_RIVER`
- Local palette entries / slant profiles: 4 / 5
- Climate: `{"terra:biome/temperature": 0.88, "terra:biome/downfall": 0.92, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#788f83", "terra:biome/water_color": "#4d8990", "minecraft:visual/water_fog_color": "#4d8990", "minecraft:visual/sky_color": "#91a99a", "terra:biome/grass_color": "#5d9564", "terra:biome/foliage_color": "#477d55"}`
- Local feature groups:
  - **flora** (10): GRASS, LARGE_LEAF_VINES, POPPY_PATCH, DANDELION_PATCH, ROSE_BUSH_PATCH, PEONY_PATCH, LILAC_PATCH, LILY_OF_THE_VALLEY_PATCH, SMALL_DRIPLEAF, BIG_DRIPLEAF
  - **trees** (5): JUNGLE_TREES, JUNGLE_BUSHES, POTATO_PATCHES, BAMBOO_PATCHES, DENSE_FALLEN_JUNGLE_TREES
  - **landforms** (5): MOSSY_BOULDERS, SMALL_MOSSY_BOULDER_PATCHES, FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (9): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_BAMBOO_DOJOS

- Status: `static_profile_documented_not_runtime_accepted`

## BEACH

- Source: `biomes/land/maritime/wet/beach.yml`
- Class: land
- Vanilla mapping: `minecraft:beach`
- Inherits: `['ENVIRONMENT_LAND_MARITIME_WET', 'EQ_FLAT_ERODED', 'CARVING_OCEAN', 'BASE']`
- Tags: `LAND_CAVES, USE_RIVER_TEMPERATE_MARSH`
- Local palette entries / slant profiles: 2 / 1
- Climate: `{"terra:biome/temperature": 0.48, "terra:biome/downfall": 0.62, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#78969a", "terra:biome/water_color": "#4d8793", "minecraft:visual/water_fog_color": "#4d8793", "minecraft:visual/sky_color": "#9bb4b2", "terra:biome/grass_color": "#789d79", "terra:biome/foliage_color": "#648c6b"}`
- Local feature groups:
  - **landforms** (4): SMALL_BOULDER_PATCHES, FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (9): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_NET_LOFTS

- Status: `static_profile_documented_not_runtime_accepted`

## BIRCH_FOREST

- Source: `biomes/land/continental/monsoon_continental/forest/birch_forest.yml`
- Class: land
- Vanilla mapping: `minecraft:birch_forest`
- Inherits: `['ENVIRONMENT_LAND_CONTINENTAL_MONSOON', 'EQ_MULTI_TERRACED_LAND', 'CARVING_LAND', 'BASE']`
- Tags: `LAND_CAVES, USE_RIVER`
- Local palette entries / slant profiles: 3 / 2
- Climate: `{"terra:biome/temperature": 0.88, "terra:biome/downfall": 0.92, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#788f83", "terra:biome/water_color": "#4d8990", "minecraft:visual/water_fog_color": "#4d8990", "minecraft:visual/sky_color": "#91a99a", "terra:biome/grass_color": "#5d9564", "terra:biome/foliage_color": "#477d55"}`
- Local feature groups:
  - **flora** (9): GRASS, POPPY_PATCH, DANDELION_PATCH, ROSE_BUSH_PATCH, PEONY_PATCH, LILAC_PATCH, LILY_OF_THE_VALLEY_PATCH, WILDFLOWERS, BUSH
  - **trees** (2): BIRCH_TREES, SPARSE_FALLEN_BIRCH_TREES
  - **landforms** (3): FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (10): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_PAPER_MILLS, FANTASY_ASPEN_MOOT_HALLS

- Status: `static_profile_documented_not_runtime_accepted`

## BLACK_SAND_BEACH

- Source: `biomes/land/maritime/dry/black_sand_beach.yml`
- Class: land
- Vanilla mapping: `minecraft:stony_shore`
- Inherits: `['ENVIRONMENT_LAND_MARITIME_DRY', 'EQ_FLAT_BUMPY', 'CARVING_OCEAN', 'BASE']`
- Tags: `LAND_CAVES`
- Local palette entries / slant profiles: 4 / 1
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - **landforms** (3): FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (9): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_BASALT_FURNACES

- Status: `static_profile_documented_not_runtime_accepted`

## BOREAL_SHRUBLAND

- Source: `biomes/land/continental/humid_continental/plain/boreal_shrubland.yml`
- Class: land
- Vanilla mapping: `minecraft:meadow`
- Inherits: `['ENVIRONMENT_LAND_CONTINENTAL_HUMID', 'EQ_LAND', 'CARVING_LAND', 'BASE']`
- Tags: `LAND_CAVES, USE_COLD_RIVER`
- Local palette entries / slant profiles: 3 / 3
- Climate: `{"terra:biome/temperature": -0.35, "terra:biome/downfall": 0.42, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#a7b9c8", "terra:biome/water_color": "#7896a8", "minecraft:visual/water_fog_color": "#7896a8", "minecraft:visual/sky_color": "#9bb3c2", "terra:biome/grass_color": "#849eac", "terra:biome/foliage_color": "#7893a2"}`
- Local feature groups:
  - **flora** (9): SWEET_BERRY_BUSH_PATCHES, POPPY_PATCH, DANDELION_PATCH, ROSE_BUSH_PATCH, PEONY_PATCH, LILAC_PATCH, LILY_OF_THE_VALLEY_PATCH, GRASS, FERNS
  - **trees** (2): SPARSE_FALLEN_SPRUCE_TREES, MIXED_BUSHES
  - **landforms** (3): FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (9): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_ANCIENT_RIB_VAULTS

- Status: `static_profile_documented_not_runtime_accepted`

## BROADLEAF_FOREST

- Source: `biomes/land/temperate/oceanic/forest/broadleaf_forest.yml`
- Class: land
- Vanilla mapping: `minecraft:forest`
- Inherits: `['ENVIRONMENT_LAND_TEMPERATE_OCEANIC', 'EQ_MULTI_TERRACED_LAND', 'CARVING_LAND', 'BASE']`
- Tags: `LAND_CAVES, USE_RIVER`
- Local palette entries / slant profiles: 3 / 3
- Climate: `{"terra:biome/temperature": 0.48, "terra:biome/downfall": 0.62, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#78969a", "terra:biome/water_color": "#4d8793", "minecraft:visual/water_fog_color": "#4d8793", "minecraft:visual/sky_color": "#9bb4b2", "terra:biome/grass_color": "#789d79", "terra:biome/foliage_color": "#648c6b"}`
- Local feature groups:
  - **flora** (9): GRASS, POPPY_PATCH, DANDELION_PATCH, ROSE_BUSH_PATCH, PEONY_PATCH, LILAC_PATCH, LILY_OF_THE_VALLEY_PATCH, LEAF_LITTER, BUSH
  - **trees** (2): TEMPERATE_TREES, SPARSE_FALLEN_OAK_TREES
  - **landforms** (5): MOSSY_BOULDERS, SMALL_MOSSY_BOULDER_PATCHES, FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (9): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_SAWMILLS

- Status: `static_profile_documented_not_runtime_accepted`

## CHAPARRAL

- Source: `biomes/land/temperate/mediterranean/plain/chaparral.yml`
- Class: land
- Vanilla mapping: `minecraft:savanna`
- Inherits: `['ENVIRONMENT_LAND_TEMPERATE_MEDITERRANEAN', 'EQ_LAND', 'CARVING_LAND', 'BASE']`
- Tags: `LAND_CAVES, USE_RIVER`
- Local palette entries / slant profiles: 3 / 3
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - **flora** (5): GRASS, DRY_GRASS, POPPY_PATCH, DANDELION_PATCH, FERNS
  - **trees** (5): SPARSE_TEMPERATE_TREE_PATCHES, SPARSE_FALLEN_OAK_TREES, SPRUCE_BUSH_PATCHES, SUBTROPICAL_BUSHES, SPARSE_SMALL_FIR_TREES
  - **landforms** (3): FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (9): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_OLIVE_PRESSES

- Status: `static_profile_documented_not_runtime_accepted`

## CLOUD_FOREST

- Source: `biomes/land/tropical/equatorial/mountain/cloud_forest.yml`
- Class: land
- Vanilla mapping: `minecraft:jungle`
- Inherits: `['ENVIRONMENT_LAND_TROPICAL_EQUATORIAL', 'EQ_GLOBAL_ERODED_PILLARS', 'CARVING_OCEAN', 'ORES_EMERALD', 'DEPOSITS_INFESTED', 'BASE']`
- Tags: `LAND_CAVES, JUNGLE_CAVES, USE_TROPICAL_RIVER, DEEP_DARK`
- Local palette entries / slant profiles: 3 / 7
- Climate: `{"terra:biome/temperature": 0.88, "terra:biome/downfall": 0.92, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#788f83", "terra:biome/water_color": "#4d8990", "minecraft:visual/water_fog_color": "#4d8990", "minecraft:visual/sky_color": "#91a99a", "terra:biome/grass_color": "#5d9564", "terra:biome/foliage_color": "#477d55"}`
- Local feature groups:
  - **flora** (13): GRASS, CROSSING_VINES, LARGE_LEAF_VINES, LARGE_CEILING_VINES, POPPY_PATCH, DANDELION_PATCH, ROSE_BUSH_PATCH, PEONY_PATCH, LILAC_PATCH, LILY_OF_THE_VALLEY_PATCH, SMALL_DRIPLEAF, BIG_DRIPLEAF, BAMBOO_PATCHES
  - **trees** (4): CLOUD_FOREST_TREES, SAKURA_TREES, JUNGLE_BUSHES, DENSE_FALLEN_JUNGLE_TREES
  - **landforms** (3): FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (9): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_ORCHID_CLOISTERS

- Status: `static_profile_documented_not_runtime_accepted`

## COLD_RIVER

- Source: `biomes/river/continental/cold_river.yml`
- Class: river
- Vanilla mapping: `minecraft:river`
- Inherits: `['RIVER_DRIPSTONE', 'ENVIRONMENT_MARINE_RIVER_COLD', 'EQ_GLOBAL_RIVER', 'CARVING_OCEAN', 'BASE']`
- Tags: `none locally declared`
- Local palette entries / slant profiles: 3 / 2
- Climate: `{"terra:biome/temperature": -0.35, "terra:biome/downfall": 0.42, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#a7b9c8", "terra:biome/water_color": "#7896a8", "minecraft:visual/water_fog_color": "#7896a8", "minecraft:visual/sky_color": "#9bb3c2", "terra:biome/grass_color": "#849eac", "terra:biome/foliage_color": "#7893a2"}`
- Local feature groups:
  - **flora** (2): FERNS, GRASS
  - **landforms** (1): RIVER_BOULDERS

- Status: `static_profile_documented_not_runtime_accepted`

## COLD_STEPPE

- Source: `biomes/land/dry/cold_semi_arid/cold_steppe.yml`
- Class: land
- Vanilla mapping: `minecraft:taiga`
- Inherits: `['ENVIRONMENT_LAND_DRY_COLD_SEMI_ARID', 'EQ_LAND', 'CARVING_LAND', 'BASE']`
- Tags: `LAND_CAVES, USE_RIVER`
- Local palette entries / slant profiles: 3 / 3
- Climate: `{"terra:biome/temperature": -0.35, "terra:biome/downfall": 0.42, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#a7b9c8", "terra:biome/water_color": "#7896a8", "minecraft:visual/water_fog_color": "#7896a8", "minecraft:visual/sky_color": "#9bb3c2", "terra:biome/grass_color": "#849eac", "terra:biome/foliage_color": "#7893a2"}`
- Local feature groups:
  - **flora** (3): GRASS, DRY_GRASS, SMALL_GRANITE_BOULDER_PATCHES
  - **landforms** (3): FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (9): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_BURIAL_MOUNDS

- Status: `static_profile_documented_not_runtime_accepted`

## DARK_FOREST

- Source: `biomes/land/temperate/oceanic/forest/dark_forest.yml`
- Class: land
- Vanilla mapping: `minecraft:dark_forest`
- Inherits: `['ENVIRONMENT_LAND_TEMPERATE_OCEANIC', 'EQ_MULTI_TERRACED_LAND', 'CARVING_LAND', 'BASE']`
- Tags: `LAND_CAVES, SPIDER_CAVES, USE_RIVER_TEMPERATE_MARSH`
- Local palette entries / slant profiles: 4 / 2
- Climate: `{"terra:biome/temperature": 0.48, "terra:biome/downfall": 0.62, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#78969a", "terra:biome/water_color": "#4d8793", "minecraft:visual/water_fog_color": "#4d8793", "minecraft:visual/sky_color": "#9bb4b2", "terra:biome/grass_color": "#789d79", "terra:biome/foliage_color": "#648c6b"}`
- Local feature groups:
  - **flora** (2): GRASS, LEAF_LITTER
  - **trees** (3): SPARSE_LARGE_MUSHROOMS, DENSE_DARK_FOREST_TREES, DENSE_FALLEN_DARK_OAK_TREES
  - **landforms** (5): MOSSY_BOULDERS, SMALL_MOSSY_BOULDER_PATCHES, FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **structures** (9): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_WITCH_HUTS

- Status: `static_profile_documented_not_runtime_accepted`

## DENSELY_WOODED_HIGHLANDS

- Source: `biomes/land/temperate/oceanic/mountain/densely_wooded_highlands.yml`
- Class: land
- Vanilla mapping: `minecraft:windswept_hills`
- Inherits: `['ENVIRONMENT_LAND_TEMPERATE_OCEANIC', 'EQ_LAND', 'CARVING_LAND', 'ORES_EMERALD', 'DEPOSITS_INFESTED', 'BASE']`
- Tags: `DEEP_DARK, USE_RIVER`
- Local palette entries / slant profiles: 3 / 4
- Climate: `{"terra:biome/temperature": 0.48, "terra:biome/downfall": 0.62, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#78969a", "terra:biome/water_color": "#4d8793", "minecraft:visual/water_fog_color": "#4d8793", "minecraft:visual/sky_color": "#9bb4b2", "terra:biome/grass_color": "#789d79", "terra:biome/foliage_color": "#648c6b"}`
- Local feature groups:
  - **landforms** (4): SMALL_MOSSY_BOULDER_PATCHES, FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **flora** (4): GRASS, DANDELION_PATCH, SWEET_BERRY_BUSH_PATCHES, WILDFLOWERS
  - **trees** (2): OAK_BUSH_PATCHES, SPRUCE_TREES
  - **structures** (9): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_CHARCOAL_DEPOTS

- Status: `static_profile_documented_not_runtime_accepted`

## DESERT

- Source: `biomes/land/dry/desert/white/desert.yml`
- Class: land
- Vanilla mapping: `minecraft:desert`
- Inherits: `['COLOR_XERIC', 'ENVIRONMENT_LAND_DRY_WHITE_DESERT', 'EQ_GLOBAL_DUNES', 'CARVING_LAND', 'BASE']`
- Tags: `LAND_CAVES, USE_DESERT_RIVER`
- Local palette entries / slant profiles: 2 / 1
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - **flora** (3): CACTUS_SPARSE, DEAD_BUSHES, DRY_GRASS
  - **structures** (12): MOB_ROOMS, DESERT_WELLS, SPARSE_FOSSILS, FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_SUN_TOMBS
  - **landforms** (3): FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT

- Status: `static_profile_documented_not_runtime_accepted`

## DESERT_PILLARS

- Source: `biomes/land/dry/desert/white/desert_pillars.yml`
- Class: land
- Vanilla mapping: `minecraft:desert`
- Inherits: `['COLOR_XERIC', 'ENVIRONMENT_LAND_DRY_WHITE_DESERT', 'EQ_GLOBAL_ERODED_PILLARS', 'CARVING_OCEAN', 'BASE']`
- Tags: `LAND_CAVES, USE_DESERT_RIVER`
- Local palette entries / slant profiles: 2 / 2
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - **flora** (3): CACTUS_SPARSE, DEAD_BUSHES, DRY_GRASS
  - **structures** (12): MOB_ROOMS, DESERT_WELLS, SPARSE_FOSSILS, FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_SAND_ORACLES
  - **landforms** (3): FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT

- Status: `static_profile_documented_not_runtime_accepted`

## DESERT_RIVER

- Source: `biomes/river/dry/desert/white/desert_river.yml`
- Class: river
- Vanilla mapping: `None`
- Inherits: `['EQ_GLOBAL_RIVER', 'CARVING_OCEAN', 'DESERT']`
- Tags: `none locally declared`
- Local palette entries / slant profiles: 0 / 0
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - None locally declared; profile relies on inheritance or has no local feature group.

- Status: `static_profile_documented_not_runtime_accepted`

## DESERT_SPIKES

- Source: `biomes/land/dry/desert/white/desert_spikes.yml`
- Class: land
- Vanilla mapping: `minecraft:desert`
- Inherits: `['COLOR_XERIC', 'ENVIRONMENT_LAND_DRY_WHITE_DESERT', 'EQ_SPIKES', 'CARVING_LAND', 'BASE']`
- Tags: `LAND_CAVES, USE_DESERT_RIVER`
- Local palette entries / slant profiles: 2 / 4
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - **preprocessors** (1): DEL_FLOATING_BLOCKS
  - **flora** (3): CACTUS_SPARSE, DEAD_BUSHES, DRY_GRASS
  - **structures** (12): MOB_ROOMS, DESERT_WELLS, SPARSE_FOSSILS, FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_SUNDIAL_PLAZAS
  - **landforms** (3): FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT

- Status: `static_profile_documented_not_runtime_accepted`

## DESERT_SPIKES_GOLD

- Source: `biomes/land/dry/desert/white/desert_spikes_gold.yml`
- Class: land
- Vanilla mapping: `None`
- Inherits: `DESERT_SPIKES`
- Tags: `LAND_CAVES, USE_DESERT_RIVER`
- Local palette entries / slant profiles: 0 / 4
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - **flora** (3): CACTUS_SPARSE, DEAD_BUSHES, DRY_GRASS
  - **structures** (11): MOB_ROOMS, DESERT_WELLS, SPARSE_FOSSILS, FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES
  - **landforms** (3): FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT

- Status: `static_profile_documented_not_runtime_accepted`

## DESERT_TERRACES

- Source: `biomes/land/dry/desert/white/desert_terraces.yml`
- Class: land
- Vanilla mapping: `minecraft:desert`
- Inherits: `['ENVIRONMENT_LAND_DRY_WHITE_DESERT', 'EQ_STRATIFIED_LAND', 'CARVING_LAND', 'BASE']`
- Tags: `LAND_CAVES, USE_DESERT_RIVER`
- Local palette entries / slant profiles: 2 / 2
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - **landforms** (4): SMALL_SANDSTONE_BOULDER_PATCHES, FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **flora** (3): CACTUS_SPARSE, DEAD_BUSHES, DRY_GRASS
  - **structures** (12): MOB_ROOMS, DESERT_WELLS, SPARSE_FOSSILS, FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_CAMEL_CORRALS

- Status: `static_profile_documented_not_runtime_accepted`

## DIKSAM_PLATEAU

- Source: `biomes/land/dry/warm_semi_arid/mountain/white/diksam_plateau.yml`
- Class: land
- Vanilla mapping: `minecraft:desert`
- Inherits: `['COLOR_XERIC', 'ENVIRONMENT_LAND_DRY_WARM_SEMI_ARID', 'EQ_ROCKY_BUTTES', 'CARVING_LAND', 'ORES_EMERALD', 'DEPOSITS_INFESTED', 'BASE']`
- Tags: `DEEP_DARK`
- Local palette entries / slant profiles: 3 / 2
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - **landforms** (5): BOULDERS_FLAT, SMALL_BOULDER_PATCHES_FLAT, FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **flora** (4): GRASS, DEAD_BUSHES, CACTUS_SPARSE, DENSE_DRY_GRASS
  - **trees** (3): OAK_BUSHES, SPARSE_OAK_TREES, DRAGON_BLOOD_TREES
  - **structures** (9): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_STAR_DOMES

- Status: `static_profile_documented_not_runtime_accepted`

## DRYBRUSH

- Source: `biomes/land/dry/warm_semi_arid/plain/white/drybrush.yml`
- Class: land
- Vanilla mapping: `minecraft:savanna`
- Inherits: `['COLOR_XERIC', 'ENVIRONMENT_LAND_DRY_WARM_SEMI_ARID', 'EQ_LAND', 'CARVING_LAND', 'BASE']`
- Tags: `LAND_CAVES, USE_DESERT_RIVER`
- Local palette entries / slant profiles: 3 / 3
- Climate: `{"terra:biome/temperature": 1.45, "terra:biome/downfall": 0.08, "terra:biome/has_precipitation": true}`
- Visual colors: `{"minecraft:visual/fog_color": "#b9a17d", "terra:biome/water_color": "#8aa6a5", "minecraft:visual/water_fog_color": "#8aa6a5", "minecraft:visual/sky_color": "#c6ad83", "terra:biome/grass_color": "#a58a58", "terra:biome/foliage_color": "#8c784d"}`
- Local feature groups:
  - **landforms** (5): BOULDERS, SMALL_BOULDER_PATCHES, FANTASY_FLOATING_ISLANDS, FANTASY_FLOATING_ISLANDS_SMALL, FANTASY_FLOATING_ISLANDS_GIANT
  - **flora** (5): TALL_GRASS, DENSE_DRY_GRASS, POPPY_PATCH, DANDELION_PATCH, BLUE_ORCHID_PATCH
  - **trees** (3): DENSE_FIR_TREE_PATCHES, CACTUS_SPARSE, DEAD_TREES_SPARSE
  - **structures** (9): FANTASY_RUINED_WATCHTOWERS, FANTASY_CASTLE_KEEPS, FANTASY_ANCIENT_SANCTUARIES, FANTASY_VILLAGES, FANTASY_HOMESTEADS, FANTASY_ANCIENT_CITIES, FANTASY_LAKES, FANTASY_WATER_BRIDGES, FANTASY_AMPHITHEATRES

- Status: `static_profile_documented_not_runtime_accepted`

## Audit limitations

- Passports record local YAML declarations; Terra inheritance is not flattened or simulated.
- Feature names are recorded as authored; runtime registration and spawn success are not proven.
- Climate values and visuals are configuration data, not evidence of in-game seasonal or weather behavior.
- No biome is marked accepted by this static audit.
