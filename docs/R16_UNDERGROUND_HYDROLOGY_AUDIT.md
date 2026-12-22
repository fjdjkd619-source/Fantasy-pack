# R16 — подземная гидрология: аудит связей (Iteration 18)

Проверено профилей: **18**. Профилей с явными локальными водными/лавовыми/криогенными feature-ссылками: **12**. Явных совпадений feature-ссылок: **33**.

## По биомам

- **ANCIENT_CAVES** — явной локальной водной/лавовой/криогенной feature-ссылки не найдено
- **DEEP_DARK** — явной локальной водной/лавовой/криогенной feature-ссылки не найдено
- **DEEP_DARK_GROVE** — явной локальной водной/лавовой/криогенной feature-ссылки не найдено
- **DRIPSTONE_CAVES** — `DRIPSTONE_COLUMNS` (preprocessors; ice_or_drip); `DRIPSTONE_CAVE_POOLS` (preprocessors; water, lava, ice_or_drip); `CEILING_DRIPSTONE` (preprocessors; ice_or_drip); `DRIPSTONE_CAVES_LARGE_CEILING_DRIPSTONE` (landforms; ice_or_drip); `DRIPSTONE_CAVES_BOULDER_PATCHES` (landforms; ice_or_drip); `DRIPSTONE_CAVES_CEILING_POINTED_DRIPSTONE` (flora; ice_or_drip); `DRIPSTONE_CAVES_FLOOR_POINTED_DRIPSTONE` (flora; ice_or_drip)
- **FANTASY_CRYSTAL_CAVES** — `SMALL_DRIPLEAF_CAVES` (flora; water); `BIG_DRIPLEAF_CAVES` (flora; water)
- **FANTASY_DEEPSLATE_ABYSS** — явной локальной водной/лавовой/криогенной feature-ссылки не найдено
- **FANTASY_MOSS_GROTTO** — `LUSH_CAVE_WATER_POOLS` (preprocessors; water); `SMALL_DRIPLEAF_CAVES` (flora; water); `BIG_DRIPLEAF_CAVES` (flora; water)
- **LUMEN_MYCOGLEN** — явной локальной водной/лавовой/криогенной feature-ссылки не найдено
- **ROOTWOUND_HOLLOW** — `PALE_MOSS_CARPET_CAVES` (flora; ice_or_drip)
- **ICE_CAVES** — `ICE_CAVE_STALACTITES` (landforms; ice_or_drip); `ICE_CAVE_STALAGMITES` (landforms; ice_or_drip); `ICE_CAVE_SNOW` (postprocessors; ice_or_drip); `FANTASY_FROST_THRONES` (structures; ice_or_drip)
- **JUNGLE_CAVES** — `CAVE_BLUE_ORCHID_PATCH` (flora; ice_or_drip)
- **LAVA_TUBES** — `HORNITOS` (landforms; water, lava); `MOLTEN_ROCKS` (landforms; lava); `LAVA_TUNNEL` (landforms; lava); `FANTASY_MAGMA_CONDUITS` (structures; lava)
- **LUSH_CAVES** — `LUSH_CAVE_WATER_POOLS` (preprocessors; water); `SMALL_DRIPLEAF_CAVES` (flora; water); `BIG_DRIPLEAF_CAVES` (flora; water)
- **ICE_MUSHROOM_CAVES** — `CAVE_GLOW_LICHEN` (flora; water); `ICE_CAVE_STALACTITES` (landforms; ice_or_drip); `ICE_CAVE_STALAGMITES` (landforms; ice_or_drip); `ICE_CAVE_SNOW` (postprocessors; ice_or_drip)
- **MUSHROOM_CAVES** — `CAVE_GLOW_LICHEN` (flora; water)
- **TROPICAL_MUSHROOM_CAVES** — `CAVE_GLOW_LICHEN` (flora; water)
- **RESIN_ROOTS** — `PALE_MOSS_CARPET_CAVES` (flora; ice_or_drip); `EYEBLOSSOM_PATCH_CAVES` (flora; ice_or_drip)
- **SPIDER_CAVES** — явной локальной водной/лавовой/криогенной feature-ссылки не найдено

## Кандидаты подземных жидкостных feature-ресурсов

- `LAVA_TUNNEL` — `features/geological/volcano/lava_tunnel.yml`; ссылка из cave-профиля: **да**; extends: `None`
- `UNDERGROUND_WATER_LAKES` — `features/geological/underground_water_lakes.yml`; ссылка из cave-профиля: **нет**; extends: `None`
- `UNDERGROUND_WATER_STREAMS` — `features/geological/underground_water_streams.yml`; ссылка из cave-профиля: **нет**; extends: `None`
- `VOLCANO_WATER` — `features/geological/volcano/volcano_water.yml`; ссылка из cave-профиля: **нет**; extends: `VOLCANO_FLUID`

## Выводы и ограничения

- Безопасная статическая находка: 6 профилей не имеют явной локальной ссылки на водную/лавовую/криогенную feature.
- `UNDERGROUND_WATER_STREAMS` существует как feature-ресурс, но не привязан к локальным спискам 18 cave-профилей. Это кандидат на последующее проектное решение, не доказательство дефекта: наследование и целевая стадия требуют проверки.
- Не добавлялись неподтверждённые ссылки или новые распределители.

## Ограничения

- Classification is lexical and based on explicit feature IDs/source text; it does not prove that a feature places liquid blocks successfully.
- Inherited feature groups are not expanded.
- No feature was attached to a biome in this iteration because the repository does not establish a safe, intended cave-stage binding for the orphan underground stream candidate.
- No Terra compilation, world generation, fluid simulation, chunk-boundary, or visual test was run.
