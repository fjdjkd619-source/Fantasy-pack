#!/usr/bin/env python3
"""Verify guarded single-read caching in the underground lava stream script."""
from pathlib import Path
import json, re
ROOT = Path(__file__).resolve().parents[1]
REL = 'structures/geological/underground_lava_stream.tesf'
s = (ROOT / REL).read_text(encoding='utf-8')
coord = 'x + xOffset, y + yTranslate, z + zOffset'
checks = {
    'guarded_check_present': f'check({coord}) != "AIR"' in s,
    'one_cached_existing_block_read': len(re.findall(r'\bstr\s+existingBlock\s*=\s*getBlock\(', s)) == 1,
    'lava_exclusion_uses_cached_value': 'existingBlock != "minecraft:lava"' in s,
    'magma_exclusion_uses_cached_value': 'existingBlock != "minecraft:magma_block"' in s,
    'no_repeated_getblock_at_target': len(re.findall(r'getBlock\(' + re.escape(coord) + r'\)', s)) == 1,
}
# Keep this narrowly scoped: this optimization only removes a duplicate read in
# the guarded rock-replacement branch; it does not rewrite liquid placement.
report = {
    'iteration': 22,
    'scope': 'source-level audit of duplicate block reads in underground_lava_stream.tesf',
    'file': REL,
    'checks': checks,
    'summary': {
        'guarded_getBlock_calls_before': 2,
        'guarded_getBlock_calls_after': 1,
        'reduction_percent': 50.0,
        'check_guard_preserved': checks['guarded_check_present'],
        'liquid_and_magma_exclusions_preserved': checks['lava_exclusion_uses_cached_value'] and checks['magma_exclusion_uses_cached_value'],
        'passed': all(checks.values()),
    },
    'limitations': [
        'This verifies source structure only; no TerraScript compile or runtime profiler was available.',
        'The optimization preserves the AIR guard and both excluded block IDs, but assumes a stable block value during this synchronous branch.',
        'No fluid placement, geometry, loop bounds, random parameters, sampler calls, feature bindings, salts, or biome registrations were changed.',
    ],
}
(ROOT / 'reports/iteration22-liquid-block-read-cache.json').write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
lines = [
    '# R16 — устранение повторного чтения блока в лавовом потоке (Iteration 22)',
    '',
    'В `underground_lava_stream.tesf` в ветке замены породы ранее дважды вызывался `getBlock()` для одних и тех же координат: сначала для исключения лавы, затем для исключения магматического блока. Чтение вынесено в локальную переменную `existingBlock` и используется в обеих проверках.',
    '',
    '## Проверки исходника',
]
for name, passed in checks.items():
    lines.append(f'- {name}: {"PASS" if passed else "FAIL"}.')
lines += [
    '',
    '## Результат',
    '- Чтения блока в защищённой ветке: 2 → 1 (на 50% меньше для этой ветки).',
    '- Проверка `check(...) != "AIR"` оставлена внешним guard; `getBlock()` не вызывается для AIR.',
    '- Исключения `minecraft:lava` и `minecraft:magma_block` сохранены.',
    '',
    '## Ограничения',
    '- Это статическая оптимизация исходника, а не измеренный прирост производительности.',
    '- Предполагается, что блок в указанных координатах не меняется между последовательными проверками внутри синхронного условия.',
    '- Не менялись геометрия, жидкостные записи, диапазоны циклов, случайные параметры, sampler-вызовы, feature-связи и соли.',
    '- TerraScript runtime compile, profiler, fluid simulation, chunk seam и визуальная проверка не выполнялись.',
]
(ROOT / 'docs/R16_LIQUID_BLOCK_READ_CACHE_OPTIMIZATION.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print(json.dumps(report['summary'], ensure_ascii=False))
if not report['summary']['passed']:
    raise SystemExit(1)
