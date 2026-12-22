#!/usr/bin/env python3
"""Verify guarded single-read caching in the underground water stream script."""
from pathlib import Path
import json, re
ROOT = Path(__file__).resolve().parents[1]
REL = 'structures/geological/underground_water_stream.tesf'
s = (ROOT / REL).read_text(encoding='utf-8')
coord = 'x + xOffset, y + yTranslate, z + zOffset'
checks = {
    'guarded_check_present': f'check({coord}) != "AIR"' in s,
    'one_cached_existing_block_read': len(re.findall(r'\bstr\s+existingBlock\s*=\s*getBlock\(', s)) == 1,
    'water_exclusion_uses_cached_value': 'existingBlock != "minecraft:water"' in s,
    'no_repeated_getblock_at_target': len(re.findall(r'getBlock\(' + re.escape(coord) + r'\)', s)) == 1,
    'water_write_unchanged': 'block(x + xOffset, y + yTranslate, z + zOffset, "minecraft:water", true, true);' in s,
}
report = {
    'iteration': 23,
    'scope': 'source-level audit of duplicate block reads in underground_water_stream.tesf',
    'file': REL,
    'checks': checks,
    'summary': {
        'guarded_getBlock_calls_before': 1,
        'guarded_getBlock_calls_after': 1,
        'duplicate_reads_removed': 0,
        'reduction_percent_in_guarded_branch': 0.0,
        'passed': all(checks.values()),
    },
    'limitations': [
        'The original condition contained one getBlock call, so this change restructures the guard for explicit single-read caching but does not reduce its call count.',
        'This verifies source structure only; no TerraScript compile or runtime profiler was available.',
        'The optimization assumes a stable block value during this synchronous branch.',
        'No fluid placement, geometry, loop bounds, random parameters, sampler calls, feature bindings, salts, or biome registrations were changed.',
    ],
}
(ROOT / 'reports/iteration23-water-stream-block-read-cache.json').write_text(json.dumps(report, indent=2, ensure_ascii=False) + '\n', encoding='utf-8')
lines = [
    '# R16 — явное кэширование чтения блока в водном потоке (Iteration 23)',
    '',
    'В `underground_water_stream.tesf` проверка AIR оставлена внешним guard, а результат единственного `getBlock()` сохраняется в `existingBlock` и используется для проверки воды. Исходная версия уже содержала только один вызов `getBlock()` в этой ветке, поэтому сокращения числа чтений нет; изменение делает порядок чтения и условие явными и симметричными с лавовым потоком.',
    '',
    '## Проверки исходника',
]
for name, passed in checks.items():
    lines.append(f'- {name}: {"PASS" if passed else "FAIL"}.')
lines += [
    '',
    '## Результат и ограничения',
    '- Вызовы `getBlock()` в целевой ветке: 1 → 1; количественного ускорения не заявляется.',
    '- AIR guard и исключение `minecraft:water` сохранены.',
    '- Запись воды, геометрия, диапазоны циклов, случайные параметры, sampler-вызовы, feature-связи и соли не менялись.',
    '- TerraScript runtime compile, profiler, fluid simulation, chunk seam и визуальная проверка не выполнялись.',
]
(ROOT / 'docs/R16_WATER_STREAM_BLOCK_READ_CACHE.md').write_text('\n'.join(lines) + '\n', encoding='utf-8')
print(json.dumps(report['summary'], ensure_ascii=False))
if not report['summary']['passed']:
    raise SystemExit(1)
