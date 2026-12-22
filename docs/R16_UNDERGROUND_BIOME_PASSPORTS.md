# R16 — паспорта подземных биомов

Сформировано из текущих YAML-профилей `biomes/cave/`. Документ фиксирует только сведения, явно присутствующие в профилях. Наследуемые параметры и фактическое поведение Terra не считаются подтверждёнными без runtime-проверки.

Всего профилей: **18**.

## ANCIENT_CAVES

- Файл: `biomes/cave/ancient_caves.yml`
- Базовые профили: `CAVE`, `BASE`
- Ванильная опора: `minecraft:dripstone_caves`
- Палитра: `ANCIENT_CAVES`, `ANCIENT_CAVES_DEEPSLATE`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **9**
  - `flora`: `ANCIENT_FLOWER_COVER`
  - `preprocessors`: `SUSPICIOUS_SAND_DEPOSITS`, `SUSPICIOUS_GRAVEL_DEPOSITS`
  - `postprocessors`: `TRIAL_RUIN_REMNANTS`, `SUSPICIOUS_SAND`, `SUSPICIOUS_GRAVEL`
  - `landforms`: `GREAT_BAOBAB_TREES`, `FOSSILS`
  - `structures`: `FANTASY_ABANDONED_MINES`
- Явно задан полный климатический набор: **нет**
- Ограничение аудита: Полный климатический набор не задан непосредственно в этом файле; возможное наследование не проверялось runtime.

## DEEP_DARK

- Файл: `biomes/cave/deep_dark.yml`
- Базовые профили: `CAVE`, `BASE`
- Ванильная опора: `minecraft:deep_dark`
- Палитра: `BLOCK:minecraft:stone`, `<< meta.yml:palette-bottom`
- Локальные feature-ссылки: **6**
  - `preprocessors`: `SCULK_WEBS`, `SCULK_PATCHES`, `SCULK_TENDRIL`
  - `trees`: `SCULK_BLOBS`
  - `flora`: `SCULK_FLORA`
  - `structures`: `FANTASY_ECHO_LABYRINTHS`
- Явно задан полный климатический набор: **нет**
- Ограничение аудита: Полный климатический набор не задан непосредственно в этом файле; возможное наследование не проверялось runtime.

## DEEP_DARK_GROVE

- Файл: `biomes/cave/deep_dark_grove.yml`
- Базовые профили: `CAVE`, `EQ_GLOBAL_OCEAN`, `BASE`
- Ванильная опора: `minecraft:deep_dark`
- Палитра: `DEEP_DARK_GROVE`, `DEEP_DARK_GROVE_DEEPSLATE`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **8**
  - `preprocessors`: `SCULK_WEBS`, `SCULK_PATCHES`, `SCULK_TENDRIL`
  - `trees`: `SCULK_BLOBS`
  - `flora`: `SCULK_FLORA`, `LARGE_CEILING_VINES_UNDERGROUND`, `LARGE_OAK_LEAF_VINES_UNDERGROUND`, `GRASS_CAVES`
- Явно задан полный климатический набор: **нет**
- Ограничение аудита: Полный климатический набор не задан непосредственно в этом файле; возможное наследование не проверялось runtime.
- Ограничение аудита: Локальная группа structures отсутствует; наследование/размещение структур не подтверждено этим паспортом.

## DRIPSTONE_CAVES

- Файл: `biomes/cave/dripstone_caves.yml`
- Базовые профили: `CAVE`, `BASE`
- Ванильная опора: `minecraft:dripstone_caves`
- Палитра: `DRIPSTONE_CAVES`, `DRIPSTONE_CAVES_DEEPSLATE`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **8**
  - `preprocessors`: `DRIPSTONE_COLUMNS`, `DRIPSTONE_CAVE_POOLS`, `CEILING_DRIPSTONE`
  - `landforms`: `DRIPSTONE_CAVES_LARGE_CEILING_DRIPSTONE`, `DRIPSTONE_CAVES_BOULDER_PATCHES`
  - `flora`: `DRIPSTONE_CAVES_CEILING_POINTED_DRIPSTONE`, `DRIPSTONE_CAVES_FLOOR_POINTED_DRIPSTONE`
  - `structures`: `FANTASY_FOSSIL_GALLERIES`
- Явно задан полный климатический набор: **нет**
- Ограничение аудита: Полный климатический набор не задан непосредственно в этом файле; возможное наследование не проверялось runtime.

## FANTASY_CRYSTAL_CAVES

- Файл: `biomes/cave/fantasy/fantasy_crystal_caves.yml`
- Базовые профили: `CAVE`, `BASE`
- Ванильная опора: `minecraft:dripstone_caves`
- Палитра: `ANCIENT_CAVES`, `ANCIENT_CAVES_DEEPSLATE`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **9**
  - `landforms`: `FANTASY_CRYSTAL_CLUSTERS`
  - `flora`: `CAVE_SPORE_BLOSSOMS`, `CAVE_GLOW_BERRIES`, `SMALL_DRIPLEAF_CAVES`, `BIG_DRIPLEAF_CAVES`
  - `structures`: `FANTASY_UNDERGROUND_CRYPTS`, `FANTASY_UNDERGROUND_HALLS`, `FANTASY_UNDERGROUND_CATACOMBS`, `FANTASY_CRYSTAL_CHOIRS`
- Явно задан полный климатический набор: **да**

## FANTASY_DEEPSLATE_ABYSS

- Файл: `biomes/cave/fantasy/fantasy_deepslate_abyss.yml`
- Базовые профили: `CAVE`, `BASE`
- Ванильная опора: `minecraft:dripstone_caves`
- Палитра: `ANCIENT_CAVES`, `ANCIENT_CAVES_DEEPSLATE`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **11**
  - `flora`: `ANCIENT_FLOWER_COVER`
  - `preprocessors`: `SUSPICIOUS_SAND_DEPOSITS`, `SUSPICIOUS_GRAVEL_DEPOSITS`
  - `postprocessors`: `TRIAL_RUIN_REMNANTS`, `SUSPICIOUS_SAND`, `SUSPICIOUS_GRAVEL`
  - `landforms`: `FANTASY_CRYSTAL_CLUSTERS`, `FOSSILS`
  - `structures`: `FANTASY_UNDERGROUND_CRYPTS`, `FANTASY_UNDERGROUND_CATACOMBS`, `FANTASY_ABYSS_CHECKPOINTS`
- Явно задан полный климатический набор: **да**

## FANTASY_MOSS_GROTTO

- Файл: `biomes/cave/fantasy/fantasy_moss_grotto.yml`
- Базовые профили: `CAVE`, `BASE`
- Ванильная опора: `minecraft:lush_caves`
- Палитра: `LUSH_CAVES`, `LUSH_CAVES_DEEPSLATE`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **16**
  - `preprocessors`: `LUSH_CAVE_WATER_POOLS`
  - `landforms`: `FANTASY_CRYSTAL_CLUSTERS`, `GREAT_AZALEA_TREES`, `LARGE_UNDERGROUND_BEE_NESTS`
  - `flora`: `LARGE_LEAF_VINES_UNDERGROUND`, `MOSS_CARPET`, `CAVE_GLOW_BERRIES`, `CAVE_SPORE_BLOSSOMS`, `SMALL_DRIPLEAF_CAVES`, `BIG_DRIPLEAF_CAVES`, `GRASS_CAVES`, `AZALEA_BLOCK`, `FLOWERING_AZALEA_BLOCK`
  - `structures`: `FANTASY_UNDERGROUND_HALLS`, `FANTASY_SPORE_TERRACES`
  - `postprocessors`: `HONEY_DRIPS`
- Явно задан полный климатический набор: **да**

## ICE_CAVES

- Файл: `biomes/cave/ice_caves.yml`
- Базовые профили: `CAVE`, `BASE`
- Ванильная опора: `minecraft:dripstone_caves`
- Палитра: `ICE_CAVES`, `ICE_CAVES_DEEPSLATE`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **4**
  - `landforms`: `ICE_CAVE_STALACTITES`, `ICE_CAVE_STALAGMITES`
  - `postprocessors`: `ICE_CAVE_SNOW`
  - `structures`: `FANTASY_FROST_THRONES`
- Явно задан полный климатический набор: **нет**
- Ограничение аудита: Полный климатический набор не задан непосредственно в этом файле; возможное наследование не проверялось runtime.

## ICE_MUSHROOM_CAVES

- Файл: `biomes/cave/mushroom/ice/ice_mushroom_caves.yml`
- Базовые профили: `MUSHROOM_CAVES`
- Ванильная опора: `minecraft:dripstone_caves`
- Палитра: `ICE_MUSHROOM_CAVES`, `ICE_MUSHROOM_CAVES_DEEPSLATE`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **10**
  - `flora`: `CAVE_GLOW_LICHEN`, `CAVE_SMALL_MUSHROOMS`, `HANGING_ROOTS`
  - `trees`: `CAVE_MUSHROOM_DISK_PATCHES`, `CAVE_MEDIUM_MUSHROOMS`
  - `landforms`: `GREAT_MUSHROOMS`, `ICE_CAVE_STALACTITES`, `ICE_CAVE_STALAGMITES`
  - `postprocessors`: `GLOW_LICHEN_TENDRIL_CAVES`, `ICE_CAVE_SNOW`
- Явно задан полный климатический набор: **нет**
- Ограничение аудита: Полный климатический набор не задан непосредственно в этом файле; возможное наследование не проверялось runtime.
- Ограничение аудита: Локальная группа structures отсутствует; наследование/размещение структур не подтверждено этим паспортом.

## JUNGLE_CAVES

- Файл: `biomes/cave/jungle_caves.yml`
- Базовые профили: `CAVE`, `BASE`, `MOB_JUNGLE`
- Ванильная опора: `minecraft:dripstone_caves`
- Палитра: `JUNGLE_CAVES`, `JUNGLE_CAVES_DEEPSLATE`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **8**
  - `flora`: `GRASS_CAVES`, `LARGE_CEILING_VINES_UNDERGROUND`, `LARGE_JUNGLE_LEAF_VINES_UNDERGROUND`, `CAVE_BLUE_ORCHID_PATCH`
  - `trees`: `JUNGLE_VINES_UNDERGROUND`
  - `landforms`: `LARGE_UNDERGROUND_BEE_NESTS`
  - `postprocessors`: `HONEY_DRIPS`
  - `structures`: `FANTASY_ROOT_LIBRARIES`
- Явно задан полный климатический набор: **нет**
- Ограничение аудита: Полный климатический набор не задан непосредственно в этом файле; возможное наследование не проверялось runtime.

## LAVA_TUBES

- Файл: `biomes/cave/lava_tubes.yml`
- Базовые профили: `CAVE`, `BASE`
- Ванильная опора: `minecraft:dripstone_caves`
- Палитра: `LAVA_CRACKS`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **5**
  - `landforms`: `HORNITOS`, `MOLTEN_ROCKS`, `TUFF_BOULDERS`, `LAVA_TUNNEL`
  - `structures`: `FANTASY_MAGMA_CONDUITS`
- Явно задан полный климатический набор: **нет**
- Ограничение аудита: Полный климатический набор не задан непосредственно в этом файле; возможное наследование не проверялось runtime.

## LUMEN_MYCOGLEN

- Файл: `biomes/cave/fantasy/lumen_mycoglen.yml`
- Базовые профили: `CAVE`, `BASE`
- Ванильная опора: `minecraft:lush_caves`
- Палитра: `MUSHROOM_CAVES: $meta.yml:top-y`, `MUSHROOM_CAVES_DEEPSLATE: $meta.yml:deepslate-top`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **10**
  - `flora`: `CAVE_MEDIUM_MUSHROOMS`, `CAVE_SMALL_MUSHROOMS`, `CAVE_SPORE_BLOSSOMS`, `MUSHROOM_DISK_PATCHES`
  - `landforms`: `FANTASY_CRYSTAL_CLUSTERS`
  - `structures`: `FANTASY_SPORE_GARDENS`, `FANTASY_SPORE_BELLS`, `FANTASY_SPORE_TERRACES`, `FANTASY_UNDERGROUND_HALLS`, `FANTASY_CRYSTAL_CHOIRS`
- Явно задан полный климатический набор: **да**

## LUSH_CAVES

- Файл: `biomes/cave/lush_caves.yml`
- Базовые профили: `CAVE`, `BASE`
- Ванильная опора: `minecraft:lush_caves`
- Палитра: `LUSH_CAVES`, `LUSH_CAVES_DEEPSLATE`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **12**
  - `preprocessors`: `LUSH_CAVE_WATER_POOLS`
  - `landforms`: `GREAT_AZALEA_TREES`
  - `flora`: `LARGE_LEAF_VINES_UNDERGROUND`, `MOSS_CARPET`, `CAVE_GLOW_BERRIES`, `CAVE_SPORE_BLOSSOMS`, `SMALL_DRIPLEAF_CAVES`, `BIG_DRIPLEAF_CAVES`, `GRASS_CAVES`, `AZALEA_BLOCK`, `FLOWERING_AZALEA_BLOCK`
  - `structures`: `FANTASY_MOSS_CISTERNS`
- Явно задан полный климатический набор: **нет**
- Ограничение аудита: Полный климатический набор не задан непосредственно в этом файле; возможное наследование не проверялось runtime.

## MUSHROOM_CAVES

- Файл: `biomes/cave/mushroom/mushroom_caves.yml`
- Базовые профили: `CAVE`, `BASE`
- Ванильная опора: `minecraft:dripstone_caves`
- Палитра: `MUSHROOM_CAVES`, `MUSHROOM_CAVES_DEEPSLATE`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **7**
  - `flora`: `CAVE_GLOW_LICHEN`, `CAVE_SMALL_MUSHROOMS`, `HANGING_ROOTS`
  - `trees`: `CAVE_MUSHROOM_DISK_PATCHES`, `CAVE_MEDIUM_MUSHROOMS`
  - `landforms`: `GREAT_MUSHROOMS`
  - `postprocessors`: `GLOW_LICHEN_TENDRIL_CAVES`
- Явно задан полный климатический набор: **нет**
- Ограничение аудита: Полный климатический набор не задан непосредственно в этом файле; возможное наследование не проверялось runtime.
- Ограничение аудита: Локальная группа structures отсутствует; наследование/размещение структур не подтверждено этим паспортом.

## RESIN_ROOTS

- Файл: `biomes/cave/resin_roots.yml`
- Базовые профили: `CAVE`, `BASE`
- Ванильная опора: `minecraft:dripstone_caves`
- Палитра: `RESIN_ROOTS`, `RESIN_ROOTS_DEEPSLATE`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **9**
  - `flora`: `GRASS_CAVES`, `PALE_MOSS_CARPET_CAVES`, `EYEBLOSSOM_PATCH_CAVES`, `PALE_HANGING_MOSS_CAVES`
  - `landforms`: `WEEPING_WILLOW_TREES`
  - `trees`: `PALE_OAK_VINES_UNDERGROUND`
  - `postprocessors`: `CREAKING_HEARTS_CAVES`, `GLOW_LICHEN_TENDRIL_CAVES`
  - `structures`: `FANTASY_RESIN_WORKSHOPS`
- Явно задан полный климатический набор: **нет**
- Ограничение аудита: Полный климатический набор не задан непосредственно в этом файле; возможное наследование не проверялось runtime.

## ROOTWOUND_HOLLOW

- Файл: `biomes/cave/fantasy/rootwound_hollow.yml`
- Базовые профили: `CAVE`, `BASE`
- Ванильная опора: `minecraft:dripstone_caves`
- Палитра: `RESIN_ROOTS: $meta.yml:top-y`, `RESIN_ROOTS_DEEPSLATE: $meta.yml:deepslate-top`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **9**
  - `flora`: `PALE_HANGING_MOSS_CAVES`, `PALE_MOSS_CARPET_CAVES`, `LARGE_OAK_LEAF_VINES_UNDERGROUND`
  - `landforms`: `MOSSY_BOULDERS`
  - `structures`: `FANTASY_ROOT_LIBRARIES`, `FANTASY_UNDERGROUND_CATACOMBS`, `FANTASY_ECHO_LABYRINTHS`, `FANTASY_UNDERGROUND_CRYPTS`, `FANTASY_UNDERGROUND_HALLS`
- Явно задан полный климатический набор: **да**

## SPIDER_CAVES

- Файл: `biomes/cave/spider_caves.yml`
- Базовые профили: `CAVE`, `BASE`, `MOB_SPIDER`
- Ванильная опора: `minecraft:dripstone_caves`
- Палитра: `SPIDER_CAVES`, `SPIDER_CAVES_DEEPSLATE`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **6**
  - `landforms`: `SPIDER_NESTS`, `DENSE_PROCEDURAL_COBWEBS`
  - `postprocessors`: `WEB_CROSS_STRANDS`, `HANGING_WEB_STRANDS`
  - `flora`: `GRASS_CAVES`
  - `structures`: `FANTASY_SILK_PRISONS`
- Явно задан полный климатический набор: **нет**
- Ограничение аудита: Полный климатический набор не задан непосредственно в этом файле; возможное наследование не проверялось runtime.

## TROPICAL_MUSHROOM_CAVES

- Файл: `biomes/cave/mushroom/tropical_mushroom_caves.yml`
- Базовые профили: `CAVE`, `BASE`
- Ванильная опора: `minecraft:dripstone_caves`
- Палитра: `MUSHROOM_CAVES`, `MUSHROOM_CAVES_DEEPSLATE`, `<< meta.yml:palette-bedrock`
- Локальные feature-ссылки: **10**
  - `flora`: `CAVE_GLOW_LICHEN`, `CAVE_SMALL_MUSHROOMS`, `HANGING_ROOTS`, `LARGE_CEILING_VINES_UNDERGROUND`, `LARGE_JUNGLE_LEAF_VINES_UNDERGROUND`
  - `trees`: `CAVE_MUSHROOM_DISK_PATCHES`, `CAVE_MEDIUM_MUSHROOMS`, `JUNGLE_VINES_UNDERGROUND`
  - `landforms`: `GREAT_MUSHROOMS`
  - `postprocessors`: `GLOW_LICHEN_TENDRIL_CAVES`
- Явно задан полный климатический набор: **нет**
- Ограничение аудита: Полный климатический набор не задан непосредственно в этом файле; возможное наследование не проверялось runtime.
- Ограничение аудита: Локальная группа structures отсутствует; наследование/размещение структур не подтверждено этим паспортом.

## Границы аудита

- Наличие ссылки в YAML не доказывает, что feature корректно размещается в мире.
- Ванильная опора не доказывает отдельную генерационную форму пещер.
- Отсутствие локального поля не означает отсутствие значения после наследования.
- Совместимость с конкретными версиями Terra/PNX и визуальный результат не проверялись.
