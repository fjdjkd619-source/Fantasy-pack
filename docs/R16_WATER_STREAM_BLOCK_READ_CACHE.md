# R16 — явное кэширование чтения блока в водном потоке (Iteration 23)

В `underground_water_stream.tesf` проверка AIR оставлена внешним guard, а результат единственного `getBlock()` сохраняется в `existingBlock` и используется для проверки воды. Исходная версия уже содержала только один вызов `getBlock()` в этой ветке, поэтому сокращения числа чтений нет; изменение делает порядок чтения и условие явными и симметричными с лавовым потоком.

## Проверки исходника
- guarded_check_present: PASS.
- one_cached_existing_block_read: PASS.
- water_exclusion_uses_cached_value: PASS.
- no_repeated_getblock_at_target: PASS.
- water_write_unchanged: PASS.

## Результат и ограничения
- Вызовы `getBlock()` в целевой ветке: 1 → 1; количественного ускорения не заявляется.
- AIR guard и исключение `minecraft:water` сохранены.
- Запись воды, геометрия, диапазоны циклов, случайные параметры, sampler-вызовы, feature-связи и соли не менялись.
- TerraScript runtime compile, profiler, fluid simulation, chunk seam и визуальная проверка не выполнялись.
