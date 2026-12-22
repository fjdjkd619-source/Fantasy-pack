# R16 — статический аудит размещения подземных жидкостей (Iteration 19)

Проверены пять существующих feature-конфигураций. Ни одна связь с биомом не изменялась.

## Результаты по ресурсам

### `UNDERGROUND_WATER_LAKES`
- Файл: `features/geological/underground_water_lakes.yml`
- Наследование: `None`
- Distributor: `PADDED_GRID`; width=33; padding=87; salt=1146
- Locator: `AND`
- Вертикальные выражения: `${meta.yml:deepslate-top} + 5`, `${meta.yml:ocean-level} - 20`
- Цели: `large_underground_water_lake`
- Совпадения salt: не обнаружены

### `UNDERGROUND_WATER_STREAMS`
- Файл: `features/geological/underground_water_streams.yml`
- Наследование: `None`
- Distributor: `PADDED_GRID`; width=23; padding=47; salt=5678
- Locator: `AND`
- Вертикальные выражения: `${meta.yml:bottom-y} + 14`, `${meta.yml:ocean-level} - 20`
- Цели: `underground_water_stream`, `blank`
- Совпадения salt: не обнаружены

### `UNDERGROUND_LAVA_LAKES`
- Файл: `features/geological/underground_lava_lakes.yml`
- Наследование: `None`
- Distributor: `PADDED_GRID`; width=33; padding=87; salt=5368
- Locator: `AND`
- Вертикальные выражения: `${meta.yml:deepslate-top} + 5`, `${meta.yml:ocean-level} - 20`
- Цели: `large_underground_lava_lake`
- Совпадения salt: SPARSE_HORNITOS

### `UNDERGROUND_LAVA_STREAMS`
- Файл: `features/geological/underground_lava_streams.yml`
- Наследование: `None`
- Distributor: `PADDED_GRID`; width=23; padding=47; salt=6894
- Locator: `AND`
- Вертикальные выражения: `${meta.yml:bottom-y} + 14`, `${meta.yml:ocean-level} - 20`
- Цели: `underground_lava_stream`, `blank`
- Совпадения salt: не обнаружены

### `VOLCANO_WATER`
- Файл: `features/geological/volcano/volcano_water.yml`
- Наследование: `VOLCANO_FLUID`
- Distributor: `None`; width=None; padding=None; salt=None
- Locator: `None`
- Вертикальные выражения: не извлечены
- Цели: `BLOCK:minecraft:water`
- Совпадения salt: не обнаружены

## Сводка

- Озёрные ресурсы используют вертикальный диапазон от `deepslate-top + 5` до `ocean-level - 20`.
- Потоковые ресурсы используют диапазон от `bottom-y + 14` до `ocean-level - 20`.
- `VOLCANO_WATER` наследует абстрактный `VOLCANO_FLUID` и использует отдельную sampler-геометрию.
- Наличие целей в исходниках не подтверждает, что Terra корректно разрешает ресурсы или размещает жидкости.

## Ограничения

- YAML source inspection only; no expression evaluation against actual world metadata.
- No validation of feature stage compatibility, inherited feature semantics, liquid containment, fluid updates, chunk seams, or runtime placement.
- Block literal syntax and structure file stems are not a complete registry/API validation.

- **Замечание по salt:** `UNDERGROUND_LAVA_LAKES` и `SPARSE_HORNITOS` используют один distributor salt `5368`. Это подтверждённое совпадение поля distributor.salt, но влияние на корреляцию размещения не установлено. Значение не менялось без проверки Terra runtime.
