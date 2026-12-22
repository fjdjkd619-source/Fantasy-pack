# R16 — аудит геометрии подземных жидкостных структур (Iteration 20)

Проверены четыре TESF-скрипта озёр и потоков. Исходная геометрия и feature-привязки не изменялись.

## Оценки по скриптам

### `large_underground_water_lake`
- Радиус: `4.5–5.49`; warp: `3`; длина: `0–0`.
- Консервативная горизонтальная полу-граница: `8.49` блока; вертикальная: `8.49`.
- Верхняя оценка вложенных итераций: `4913`; вызовов sampler: до `14739`.
- Feature distributor: `{'type': 'PADDED_GRID', 'width': 33, 'padding': 87, 'salt': 1146}`.
- getBlock() на внутреннюю итерацию: `0`; check(): `1`.

### `large_underground_lava_lake`
- Радиус: `5.0–7.97`; warp: `3`; длина: `0–0`.
- Консервативная горизонтальная полу-граница: `10.97` блока; вертикальная: `10.97`.
- Верхняя оценка вложенных итераций: `10648`; вызовов sampler: до `31944`.
- Feature distributor: `{'type': 'PADDED_GRID', 'width': 33, 'padding': 87, 'salt': 5368}`.
- getBlock() на внутреннюю итерацию: `4`; check(): `1`.

### `underground_water_stream`
- Радиус: `4.5–5.49`; warp: `3`; длина: `10–21`.
- Консервативная горизонтальная полу-граница: `18.99` блока; вертикальная: `8.49`.
- Верхняя оценка вложенных итераций: `103173`; вызовов sampler: до `309519`.
- Feature distributor: `{'type': 'PADDED_GRID', 'width': 23, 'padding': 47, 'salt': 5678}`.
- getBlock() на внутреннюю итерацию: `1`; check(): `1`.
- Замечания: Conservative nested-loop bound exceeds 50,000 iterations per placement; profile before tuning or changing geometry..

### `underground_lava_stream`
- Радиус: `4.5–5.49`; warp: `3`; длина: `10–21`.
- Консервативная горизонтальная полу-граница: `18.99` блока; вертикальная: `8.49`.
- Верхняя оценка вложенных итераций: `103173`; вызовов sampler: до `309519`.
- Feature distributor: `{'type': 'PADDED_GRID', 'width': 23, 'padding': 47, 'salt': 6894}`.
- getBlock() на внутреннюю итерацию: `2`; check(): `1`.
- Замечания: Conservative nested-loop bound exceeds 50,000 iterations per placement; profile before tuning or changing geometry..

## Выводы

- Stream structures repeat a warped cross-section along a randomized direction; the conservative horizontal bound includes radius, warp, and half-length.
- The stream loop multiplies cross-section work by its longitudinal iteration count. The reported loop bounds are deliberately conservative estimates, not measured executed iterations.
- Each inner iteration computes three simplex sampler values. This makes stream scripts a priority for controlled profiling on the target Terra runtime.
- Structure writes are offset along the stream axis while the shape predicate is evaluated in the local cross-section coordinates; this appears intentional for a swept tube but needs visual/runtime confirmation.
- Chunk-seam safety cannot be established from the script alone; it depends on Terra feature padding, structure execution bounds, and chunk scheduling semantics.

## Ограничения

- Random integer endpoint semantics and TESF loop execution were not evaluated by a Terra interpreter.
- No world metadata, block registry, fluid simulation, chunk scheduler, or runtime profiler was available.
- The horizontal bounds assume the normalized direction vector has component magnitudes no greater than one.
- No feature bindings, salts, or structure scripts were changed.
