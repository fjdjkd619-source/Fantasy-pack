# R16 — аудит цепочек подземной генерации (Iteration 15)

Профилей: **18**; явных локальных feature-ссылок: **157**; feature-конфигураций с целями структур: **109**; ссылок на цели структур: **88**.

Аудит проходит только по локальным ссылкам YAML. Наследуемые группы не разворачиваются.

## ANCIENT_CAVES

- Файл: `biomes/cave/ancient_caves.yml`
- Локальные feature-ссылки: 9
- Feature-конфигурации с целями структур: 7
- `flora`:
  - `ANCIENT_FLOWER_COVER` (`features/vegetation/flowers/torchflower_cover.yml`)
- `preprocessors`:
  - `SUSPICIOUS_SAND_DEPOSITS` (`features/geological/deposits/deposits/suspicious/suspicious_sand_deposits.yml`) → `SUSPICIOUS_SAND_DEPOSIT`
  - `SUSPICIOUS_GRAVEL_DEPOSITS` (`features/geological/deposits/deposits/suspicious/suspicious_gravel_deposits.yml`) → `SUSPICIOUS_GRAVEL_DEPOSIT`
- `postprocessors`:
  - `TRIAL_RUIN_REMNANTS` (`features/misc/trial_ruin_remnants.yml`) → `trial_ruin_remnant`
  - `SUSPICIOUS_SAND` (`features/geological/deposits/deposits/suspicious/suspicious_sand.yml`) → `suspicious_sand`
  - `SUSPICIOUS_GRAVEL` (`features/geological/deposits/deposits/suspicious/suspicious_gravel.yml`) → `suspicious_gravel`
- `landforms`:
  - `GREAT_BAOBAB_TREES` (`features/vegetation/trees/great_baobab_trees.yml`) → `place_great_baobab_tree_underground`
  - `FOSSILS` (`features/geological/fossils.yml`)
- `structures`:
  - `FANTASY_ABANDONED_MINES` (`features/fantasy/abandoned_mines.yml`) → `fantasy_abandoned_mine`

## DEEP_DARK

- Файл: `biomes/cave/deep_dark.yml`
- Локальные feature-ссылки: 6
- Feature-конфигурации с целями структур: 3
- `preprocessors`:
  - `SCULK_WEBS` (`features/vegetation/sculk/sculk_webs.yml`) → `BLOCK:minecraft:sculk`
  - `SCULK_PATCHES` (`features/vegetation/sculk/sculk_patches.yml`)
  - `SCULK_TENDRIL` (`features/vegetation/sculk/sculk_tendril.yml`)
- `trees`:
  - `SCULK_BLOBS` (`features/vegetation/sculk/sculk_blobs.yml`) → `sculk_blob`
- `flora`:
  - `SCULK_FLORA` (`features/vegetation/sculk/sculk_flora.yml`)
- `structures`:
  - `FANTASY_ECHO_LABYRINTHS` (`features/fantasy/echo_labyrinths.yml`) → `fantasy_echo_labyrinth`

## DEEP_DARK_GROVE

- Файл: `biomes/cave/deep_dark_grove.yml`
- Локальные feature-ссылки: 8
- Feature-конфигурации с целями структур: 4
- `preprocessors`:
  - `SCULK_WEBS` (`features/vegetation/sculk/sculk_webs.yml`) → `BLOCK:minecraft:sculk`
  - `SCULK_PATCHES` (`features/vegetation/sculk/sculk_patches.yml`)
  - `SCULK_TENDRIL` (`features/vegetation/sculk/sculk_tendril.yml`)
- `trees`:
  - `SCULK_BLOBS` (`features/vegetation/sculk/sculk_blobs.yml`) → `sculk_blob`
- `flora`:
  - `SCULK_FLORA` (`features/vegetation/sculk/sculk_flora.yml`)
  - `LARGE_CEILING_VINES_UNDERGROUND` (`features/vegetation/vines/large_ceiling_vines_underground.yml`) → `large_ceiling_vines`
  - `LARGE_OAK_LEAF_VINES_UNDERGROUND` (`features/vegetation/vines/large_oak_leaf_vines_underground.yml`) → `BLOCK:minecraft:oak_leaves[persistent=true]`
  - `GRASS_CAVES` (`features/vegetation/grass/grass_caves.yml`)

## DRIPSTONE_CAVES

- Файл: `biomes/cave/dripstone_caves.yml`
- Локальные feature-ссылки: 8
- Feature-конфигурации с целями структур: 7
- `preprocessors`:
  - `DRIPSTONE_COLUMNS` (`features/geological/dripstone/dripstone_columns.yml`) → `dripstone_column`
  - `DRIPSTONE_CAVE_POOLS` (`features/geological/dripstone/dripstone_cave_pools.yml`)
  - `CEILING_DRIPSTONE` (`features/geological/dripstone/ceiling_dripstone_blocks.yml`) → `BLOCK:minecraft:dripstone_block`
- `landforms`:
  - `DRIPSTONE_CAVES_LARGE_CEILING_DRIPSTONE` (`features/geological/dripstone/dripstone_caves_large_ceiling_dripstone.yml`) → `large_ceiling_pointed_dripstone`
  - `DRIPSTONE_CAVES_BOULDER_PATCHES` (`features/geological/boulders/dripstone_caves_boulder_patches.yml`) → `dripstone_caves_boulder`
- `flora`:
  - `DRIPSTONE_CAVES_CEILING_POINTED_DRIPSTONE` (`features/geological/dripstone/dripstone_caves_ceiling_pointed_dripstone.yml`) → `small_ceiling_pointed_dripstone`
  - `DRIPSTONE_CAVES_FLOOR_POINTED_DRIPSTONE` (`features/geological/dripstone/dripstone_caves_floor_pointed_dripstone.yml`) → `small_floor_pointed_dripstone`
- `structures`:
  - `FANTASY_FOSSIL_GALLERIES` (`features/fantasy/fossil_galleries.yml`) → `fantasy_fossil_gallery`

## FANTASY_CRYSTAL_CAVES

- Файл: `biomes/cave/fantasy/fantasy_crystal_caves.yml`
- Локальные feature-ссылки: 9
- Feature-конфигурации с целями структур: 8
- `landforms`:
  - `FANTASY_CRYSTAL_CLUSTERS` (`features/fantasy/crystal_clusters.yml`) → `fantasy_crystal_cluster`
- `flora`:
  - `CAVE_SPORE_BLOSSOMS` (`features/vegetation/cave_spore_blossoms.yml`)
  - `CAVE_GLOW_BERRIES` (`features/vegetation/vines/cave_glow_berries.yml`) → `glow_berries`
  - `SMALL_DRIPLEAF_CAVES` (`features/vegetation/dripleaf/small_dripleaf_caves.yml`) → `small_dripleaf`
  - `BIG_DRIPLEAF_CAVES` (`features/vegetation/dripleaf/big_dripleaf_caves.yml`) → `big_dripleaf`
- `structures`:
  - `FANTASY_UNDERGROUND_CRYPTS` (`features/fantasy/underground_crypts.yml`) → `fantasy_underground_crypt`
  - `FANTASY_UNDERGROUND_HALLS` (`features/fantasy/underground_halls.yml`) → `fantasy_underground_hall`
  - `FANTASY_UNDERGROUND_CATACOMBS` (`features/fantasy/underground_catacombs.yml`) → `fantasy_underground_catacombs`
  - `FANTASY_CRYSTAL_CHOIRS` (`features/fantasy/crystal_choirs.yml`) → `fantasy_crystal_choir`

## FANTASY_DEEPSLATE_ABYSS

- Файл: `biomes/cave/fantasy/fantasy_deepslate_abyss.yml`
- Локальные feature-ссылки: 11
- Feature-конфигурации с целями структур: 9
- `flora`:
  - `ANCIENT_FLOWER_COVER` (`features/vegetation/flowers/torchflower_cover.yml`)
- `preprocessors`:
  - `SUSPICIOUS_SAND_DEPOSITS` (`features/geological/deposits/deposits/suspicious/suspicious_sand_deposits.yml`) → `SUSPICIOUS_SAND_DEPOSIT`
  - `SUSPICIOUS_GRAVEL_DEPOSITS` (`features/geological/deposits/deposits/suspicious/suspicious_gravel_deposits.yml`) → `SUSPICIOUS_GRAVEL_DEPOSIT`
- `postprocessors`:
  - `TRIAL_RUIN_REMNANTS` (`features/misc/trial_ruin_remnants.yml`) → `trial_ruin_remnant`
  - `SUSPICIOUS_SAND` (`features/geological/deposits/deposits/suspicious/suspicious_sand.yml`) → `suspicious_sand`
  - `SUSPICIOUS_GRAVEL` (`features/geological/deposits/deposits/suspicious/suspicious_gravel.yml`) → `suspicious_gravel`
- `landforms`:
  - `FANTASY_CRYSTAL_CLUSTERS` (`features/fantasy/crystal_clusters.yml`) → `fantasy_crystal_cluster`
  - `FOSSILS` (`features/geological/fossils.yml`)
- `structures`:
  - `FANTASY_UNDERGROUND_CRYPTS` (`features/fantasy/underground_crypts.yml`) → `fantasy_underground_crypt`
  - `FANTASY_UNDERGROUND_CATACOMBS` (`features/fantasy/underground_catacombs.yml`) → `fantasy_underground_catacombs`
  - `FANTASY_ABYSS_CHECKPOINTS` (`features/fantasy/abyss_checkpoints.yml`) → `fantasy_abyss_checkpoint`

## FANTASY_MOSS_GROTTO

- Файл: `biomes/cave/fantasy/fantasy_moss_grotto.yml`
- Локальные feature-ссылки: 16
- Feature-конфигурации с целями структур: 12
- `preprocessors`:
  - `LUSH_CAVE_WATER_POOLS` (`features/geological/lush_cave_water_pools.yml`) → `BLOCK:minecraft:water`
- `landforms`:
  - `FANTASY_CRYSTAL_CLUSTERS` (`features/fantasy/crystal_clusters.yml`) → `fantasy_crystal_cluster`
  - `GREAT_AZALEA_TREES` (`features/vegetation/trees/great_azalea_trees.yml`) → `place_great_azalea_tree_underground`
  - `LARGE_UNDERGROUND_BEE_NESTS` (`features/misc/bee-nest/large_underground_bee_nests.yml`)
- `flora`:
  - `LARGE_LEAF_VINES_UNDERGROUND` (`features/vegetation/vines/large_leaf_vines_underground.yml`)
  - `MOSS_CARPET` (`features/vegetation/moss_carpet.yml`) → `BLOCK:minecraft:moss_carpet`
  - `CAVE_GLOW_BERRIES` (`features/vegetation/vines/cave_glow_berries.yml`) → `glow_berries`
  - `CAVE_SPORE_BLOSSOMS` (`features/vegetation/cave_spore_blossoms.yml`)
  - `SMALL_DRIPLEAF_CAVES` (`features/vegetation/dripleaf/small_dripleaf_caves.yml`) → `small_dripleaf`
  - `BIG_DRIPLEAF_CAVES` (`features/vegetation/dripleaf/big_dripleaf_caves.yml`) → `big_dripleaf`
  - `GRASS_CAVES` (`features/vegetation/grass/grass_caves.yml`)
  - `AZALEA_BLOCK` (`features/vegetation/bushes/azalea_block.yml`) → `BLOCK:minecraft:azalea`
  - `FLOWERING_AZALEA_BLOCK` (`features/vegetation/bushes/flowering_azalea_block.yml`) → `BLOCK:minecraft:flowering_azalea`
- `structures`:
  - `FANTASY_UNDERGROUND_HALLS` (`features/fantasy/underground_halls.yml`) → `fantasy_underground_hall`
  - `FANTASY_SPORE_TERRACES` (`features/fantasy/spore_terraces.yml`) → `fantasy_spore_terrace`
- `postprocessors`:
  - `HONEY_DRIPS` (`features/misc/bee-nest/honey_drips.yml`) → `honey_drip`

## LUMEN_MYCOGLEN

- Файл: `biomes/cave/fantasy/lumen_mycoglen.yml`
- Локальные feature-ссылки: 10
- Feature-конфигурации с целями структур: 7
- `flora`:
  - `CAVE_MEDIUM_MUSHROOMS` (`features/vegetation/mushrooms/cave_medium_mushrooms.yml`)
  - `CAVE_SMALL_MUSHROOMS` (`features/vegetation/mushrooms/cave_small_mushrooms.yml`)
  - `CAVE_SPORE_BLOSSOMS` (`features/vegetation/cave_spore_blossoms.yml`)
  - `MUSHROOM_DISK_PATCHES` (`features/vegetation/mushrooms/mushroom_disk_patches.yml`) → `small_brown_mushroom_disk`
- `landforms`:
  - `FANTASY_CRYSTAL_CLUSTERS` (`features/fantasy/crystal_clusters.yml`) → `fantasy_crystal_cluster`
- `structures`:
  - `FANTASY_SPORE_GARDENS` (`features/fantasy/spore_gardens.yml`) → `fantasy_spore_garden`
  - `FANTASY_SPORE_BELLS` (`features/fantasy/spore_bells.yml`) → `fantasy_spore_bell`
  - `FANTASY_SPORE_TERRACES` (`features/fantasy/spore_terraces.yml`) → `fantasy_spore_terrace`
  - `FANTASY_UNDERGROUND_HALLS` (`features/fantasy/underground_halls.yml`) → `fantasy_underground_hall`
  - `FANTASY_CRYSTAL_CHOIRS` (`features/fantasy/crystal_choirs.yml`) → `fantasy_crystal_choir`

## ROOTWOUND_HOLLOW

- Файл: `biomes/cave/fantasy/rootwound_hollow.yml`
- Локальные feature-ссылки: 9
- Feature-конфигурации с целями структур: 9
- `flora`:
  - `PALE_HANGING_MOSS_CAVES` (`features/vegetation/pale_hanging_moss_caves.yml`) → `pale_hanging_moss_caves`
  - `PALE_MOSS_CARPET_CAVES` (`features/vegetation/pale_moss_carpet_caves.yml`) → `pale_moss_carpet`
  - `LARGE_OAK_LEAF_VINES_UNDERGROUND` (`features/vegetation/vines/large_oak_leaf_vines_underground.yml`) → `BLOCK:minecraft:oak_leaves[persistent=true]`
- `landforms`:
  - `MOSSY_BOULDERS` (`features/geological/boulders/mossy_boulders.yml`) → `boulder_textured`
- `structures`:
  - `FANTASY_ROOT_LIBRARIES` (`features/fantasy/root_libraries.yml`) → `fantasy_root_library`
  - `FANTASY_UNDERGROUND_CATACOMBS` (`features/fantasy/underground_catacombs.yml`) → `fantasy_underground_catacombs`
  - `FANTASY_ECHO_LABYRINTHS` (`features/fantasy/echo_labyrinths.yml`) → `fantasy_echo_labyrinth`
  - `FANTASY_UNDERGROUND_CRYPTS` (`features/fantasy/underground_crypts.yml`) → `fantasy_underground_crypt`
  - `FANTASY_UNDERGROUND_HALLS` (`features/fantasy/underground_halls.yml`) → `fantasy_underground_hall`

## ICE_CAVES

- Файл: `biomes/cave/ice_caves.yml`
- Локальные feature-ссылки: 4
- Feature-конфигурации с целями структур: 4
- `landforms`:
  - `ICE_CAVE_STALACTITES` (`features/geological/ice/ice_cave_stalactites.yml`) → `ice_stalactite`
  - `ICE_CAVE_STALAGMITES` (`features/geological/ice/ice_cave_stalagmites.yml`) → `ice_stalagmite`
- `postprocessors`:
  - `ICE_CAVE_SNOW` (`features/geological/ice_cave_snow.yml`) → `BLOCK:minecraft:snow`
- `structures`:
  - `FANTASY_FROST_THRONES` (`features/fantasy/frost_thrones.yml`) → `fantasy_frost_throne`

## JUNGLE_CAVES

- Файл: `biomes/cave/jungle_caves.yml`
- Локальные feature-ссылки: 8
- Feature-конфигурации с целями структур: 4
- `flora`:
  - `GRASS_CAVES` (`features/vegetation/grass/grass_caves.yml`)
  - `LARGE_CEILING_VINES_UNDERGROUND` (`features/vegetation/vines/large_ceiling_vines_underground.yml`) → `large_ceiling_vines`
  - `LARGE_JUNGLE_LEAF_VINES_UNDERGROUND` (`features/vegetation/vines/large_jungle_leaf_vines_underground.yml`) → `BLOCK:minecraft:jungle_leaves[persistent=true]`
  - `CAVE_BLUE_ORCHID_PATCH` (`features/vegetation/flowers/cave_blue_orchid_patch.yml`)
- `trees`:
  - `JUNGLE_VINES_UNDERGROUND` (`features/vegetation/vines/jungle_vines_underground.yml`)
- `landforms`:
  - `LARGE_UNDERGROUND_BEE_NESTS` (`features/misc/bee-nest/large_underground_bee_nests.yml`)
- `postprocessors`:
  - `HONEY_DRIPS` (`features/misc/bee-nest/honey_drips.yml`) → `honey_drip`
- `structures`:
  - `FANTASY_ROOT_LIBRARIES` (`features/fantasy/root_libraries.yml`) → `fantasy_root_library`

## LAVA_TUBES

- Файл: `biomes/cave/lava_tubes.yml`
- Локальные feature-ссылки: 5
- Feature-конфигурации с целями структур: 5
- `landforms`:
  - `HORNITOS` (`features/geological/hornitos.yml`) → `hornito`
  - `MOLTEN_ROCKS` (`features/geological/molten_rocks.yml`) → `molten_rock`
  - `TUFF_BOULDERS` (`features/geological/boulders/tuff_boulders.yml`) → `tuff_boulder`
  - `LAVA_TUNNEL` (`features/geological/volcano/lava_tunnel.yml`) → `place_lava_tunnel_underground`
- `structures`:
  - `FANTASY_MAGMA_CONDUITS` (`features/fantasy/magma_conduits.yml`) → `fantasy_magma_conduit`

## LUSH_CAVES

- Файл: `biomes/cave/lush_caves.yml`
- Локальные feature-ссылки: 12
- Feature-конфигурации с целями структур: 9
- `preprocessors`:
  - `LUSH_CAVE_WATER_POOLS` (`features/geological/lush_cave_water_pools.yml`) → `BLOCK:minecraft:water`
- `landforms`:
  - `GREAT_AZALEA_TREES` (`features/vegetation/trees/great_azalea_trees.yml`) → `place_great_azalea_tree_underground`
- `flora`:
  - `LARGE_LEAF_VINES_UNDERGROUND` (`features/vegetation/vines/large_leaf_vines_underground.yml`)
  - `MOSS_CARPET` (`features/vegetation/moss_carpet.yml`) → `BLOCK:minecraft:moss_carpet`
  - `CAVE_GLOW_BERRIES` (`features/vegetation/vines/cave_glow_berries.yml`) → `glow_berries`
  - `CAVE_SPORE_BLOSSOMS` (`features/vegetation/cave_spore_blossoms.yml`)
  - `SMALL_DRIPLEAF_CAVES` (`features/vegetation/dripleaf/small_dripleaf_caves.yml`) → `small_dripleaf`
  - `BIG_DRIPLEAF_CAVES` (`features/vegetation/dripleaf/big_dripleaf_caves.yml`) → `big_dripleaf`
  - `GRASS_CAVES` (`features/vegetation/grass/grass_caves.yml`)
  - `AZALEA_BLOCK` (`features/vegetation/bushes/azalea_block.yml`) → `BLOCK:minecraft:azalea`
  - `FLOWERING_AZALEA_BLOCK` (`features/vegetation/bushes/flowering_azalea_block.yml`) → `BLOCK:minecraft:flowering_azalea`
- `structures`:
  - `FANTASY_MOSS_CISTERNS` (`features/fantasy/moss_cisterns.yml`) → `fantasy_moss_cistern`

## ICE_MUSHROOM_CAVES

- Файл: `biomes/cave/mushroom/ice/ice_mushroom_caves.yml`
- Локальные feature-ссылки: 10
- Feature-конфигурации с целями структур: 6
- `flora`:
  - `CAVE_GLOW_LICHEN` (`features/vegetation/cave_glow_lichen.yml`) → `glow_lichen`
  - `CAVE_SMALL_MUSHROOMS` (`features/vegetation/mushrooms/cave_small_mushrooms.yml`)
  - `HANGING_ROOTS` (`features/vegetation/hanging_roots.yml`) → `BLOCK:minecraft:hanging_roots`
- `trees`:
  - `CAVE_MUSHROOM_DISK_PATCHES` (`features/vegetation/mushrooms/cave_mushroom_disk_patches.yml`)
  - `CAVE_MEDIUM_MUSHROOMS` (`features/vegetation/mushrooms/cave_medium_mushrooms.yml`)
- `landforms`:
  - `GREAT_MUSHROOMS` (`features/vegetation/mushrooms/great_mushrooms.yml`) → `place_great_mushroom_underground`
  - `ICE_CAVE_STALACTITES` (`features/geological/ice/ice_cave_stalactites.yml`) → `ice_stalactite`
  - `ICE_CAVE_STALAGMITES` (`features/geological/ice/ice_cave_stalagmites.yml`) → `ice_stalagmite`
- `postprocessors`:
  - `GLOW_LICHEN_TENDRIL_CAVES` (`features/vegetation/glow_lichen_tendril_caves.yml`)
  - `ICE_CAVE_SNOW` (`features/geological/ice_cave_snow.yml`) → `BLOCK:minecraft:snow`

## MUSHROOM_CAVES

- Файл: `biomes/cave/mushroom/mushroom_caves.yml`
- Локальные feature-ссылки: 7
- Feature-конфигурации с целями структур: 3
- `flora`:
  - `CAVE_GLOW_LICHEN` (`features/vegetation/cave_glow_lichen.yml`) → `glow_lichen`
  - `CAVE_SMALL_MUSHROOMS` (`features/vegetation/mushrooms/cave_small_mushrooms.yml`)
  - `HANGING_ROOTS` (`features/vegetation/hanging_roots.yml`) → `BLOCK:minecraft:hanging_roots`
- `trees`:
  - `CAVE_MUSHROOM_DISK_PATCHES` (`features/vegetation/mushrooms/cave_mushroom_disk_patches.yml`)
  - `CAVE_MEDIUM_MUSHROOMS` (`features/vegetation/mushrooms/cave_medium_mushrooms.yml`)
- `landforms`:
  - `GREAT_MUSHROOMS` (`features/vegetation/mushrooms/great_mushrooms.yml`) → `place_great_mushroom_underground`
- `postprocessors`:
  - `GLOW_LICHEN_TENDRIL_CAVES` (`features/vegetation/glow_lichen_tendril_caves.yml`)

## TROPICAL_MUSHROOM_CAVES

- Файл: `biomes/cave/mushroom/tropical_mushroom_caves.yml`
- Локальные feature-ссылки: 10
- Feature-конфигурации с целями структур: 5
- `flora`:
  - `CAVE_GLOW_LICHEN` (`features/vegetation/cave_glow_lichen.yml`) → `glow_lichen`
  - `CAVE_SMALL_MUSHROOMS` (`features/vegetation/mushrooms/cave_small_mushrooms.yml`)
  - `HANGING_ROOTS` (`features/vegetation/hanging_roots.yml`) → `BLOCK:minecraft:hanging_roots`
  - `LARGE_CEILING_VINES_UNDERGROUND` (`features/vegetation/vines/large_ceiling_vines_underground.yml`) → `large_ceiling_vines`
  - `LARGE_JUNGLE_LEAF_VINES_UNDERGROUND` (`features/vegetation/vines/large_jungle_leaf_vines_underground.yml`) → `BLOCK:minecraft:jungle_leaves[persistent=true]`
- `trees`:
  - `CAVE_MUSHROOM_DISK_PATCHES` (`features/vegetation/mushrooms/cave_mushroom_disk_patches.yml`)
  - `CAVE_MEDIUM_MUSHROOMS` (`features/vegetation/mushrooms/cave_medium_mushrooms.yml`)
  - `JUNGLE_VINES_UNDERGROUND` (`features/vegetation/vines/jungle_vines_underground.yml`)
- `landforms`:
  - `GREAT_MUSHROOMS` (`features/vegetation/mushrooms/great_mushrooms.yml`) → `place_great_mushroom_underground`
- `postprocessors`:
  - `GLOW_LICHEN_TENDRIL_CAVES` (`features/vegetation/glow_lichen_tendril_caves.yml`)

## RESIN_ROOTS

- Файл: `biomes/cave/resin_roots.yml`
- Локальные feature-ссылки: 9
- Feature-конфигурации с целями структур: 6
- `flora`:
  - `GRASS_CAVES` (`features/vegetation/grass/grass_caves.yml`)
  - `PALE_MOSS_CARPET_CAVES` (`features/vegetation/pale_moss_carpet_caves.yml`) → `pale_moss_carpet`
  - `EYEBLOSSOM_PATCH_CAVES` (`features/vegetation/flowers/eyeblossom_patch_caves.yml`) → `BLOCK:minecraft:closed_eyeblossom`
  - `PALE_HANGING_MOSS_CAVES` (`features/vegetation/pale_hanging_moss_caves.yml`) → `pale_hanging_moss_caves`
- `landforms`:
  - `WEEPING_WILLOW_TREES` (`features/vegetation/trees/great_willow_trees.yml`) → `place_weeping_willow_tree_underground`
- `trees`:
  - `PALE_OAK_VINES_UNDERGROUND` (`features/vegetation/vines/pale_oak_vines_underground.yml`)
- `postprocessors`:
  - `CREAKING_HEARTS_CAVES` (`features/vegetation/creaking_hearts_caves.yml`) → `creaking_heart`
  - `GLOW_LICHEN_TENDRIL_CAVES` (`features/vegetation/glow_lichen_tendril_caves.yml`)
- `structures`:
  - `FANTASY_RESIN_WORKSHOPS` (`features/fantasy/resin_workshops.yml`) → `fantasy_resin_workshop`

## SPIDER_CAVES

- Файл: `biomes/cave/spider_caves.yml`
- Локальные feature-ссылки: 6
- Feature-конфигурации с целями структур: 1
- `landforms`:
  - `SPIDER_NESTS` (`features/misc/web/spider_nests.yml`)
  - `DENSE_PROCEDURAL_COBWEBS` (`features/misc/dense_procedural_cobwebs.yml`)
- `postprocessors`:
  - `WEB_CROSS_STRANDS` (`features/misc/web/spider_web_strands.yml`)
  - `HANGING_WEB_STRANDS` (`features/misc/web/hanging_web_strands.yml`)
- `flora`:
  - `GRASS_CAVES` (`features/vegetation/grass/grass_caves.yml`)
- `structures`:
  - `FANTASY_SILK_PRISONS` (`features/fantasy/silk_prisons.yml`) → `fantasy_silk_prison`

## Ограничения

- Only explicit local feature lists are counted; inherited feature groups are not expanded.
- A feature reference and target ID do not prove Terra placement or successful generation.
- No TerraScript compilation, runtime, cross-chunk, or visual test was run.
