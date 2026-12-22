#!/usr/bin/env python3
"""Verify per-voxel distance-expression caching in underground liquid TESF scripts."""
from pathlib import Path
import json, re
ROOT=Path(__file__).resolve().parents[1]
FILES=[
 'structures/geological/large_underground_water_lake.tesf',
 'structures/geological/large_underground_lava_lake.tesf',
 'structures/geological/underground_water_stream.tesf',
 'structures/geological/underground_lava_stream.tesf',
]
EXPR='pow(x + warpX, 2) + pow((y + warpY) * squish, 2) + pow(z + warpZ, 2)'
rows=[]
for rel in FILES:
 p=ROOT/rel; s=p.read_text(encoding='utf-8')
 declaration='num distanceSquared = '+EXPR+';'
 count_decl=s.count(declaration)
 count_uses=len(re.findall(r'\bdistanceSquared\s*<',s))
 count_inline=s.count(EXPR)-count_decl
 samplers=len(re.findall(r'\bsampler\s*\(',s))
 checks=len(re.findall(r'\bcheck\s*\(',s)); gets=len(re.findall(r'\bgetBlock\s*\(',s))
 ok=(count_decl==1 and count_uses==3 and count_inline==0 and samplers==3)
 rows.append({'file':rel,'cache_declarations':count_decl,'distance_threshold_uses':count_uses,'remaining_inline_distance_expressions':count_inline,'simplex_sampler_calls_per_voxel':samplers,'check_calls_per_voxel':checks,'getBlock_calls_per_voxel':gets,'pow_calls_in_distance_expression_before':9,'pow_calls_in_distance_expression_after':3,'distance_pow_call_reduction_percent':round((1-3/9)*100,1),'passed':ok})
if not all(x['passed'] for x in rows): raise SystemExit('distance-cache audit failed')
report={'iteration':21,'scope':'source-level verification of repeated distance-expression caching in four underground liquid TESF scripts','records':rows,'summary':{'scripts_checked':len(rows),'scripts_passed':sum(x['passed'] for x in rows),'distance_expression_evaluations_per_voxel_before':3,'distance_expression_evaluations_per_voxel_after':1,'pow_calls_per_distance_expression_before':9,'pow_calls_per_distance_expression_after':3,'distance_pow_call_reduction_percent':66.7,'simplex_sampler_calls_unchanged':True},'limitations':['This is a source-level operation-count comparison, not a measured runtime speedup.','Sampler calls, block reads/writes, loop bounds, geometry, random parameters, feature bindings, salts, and biome registrations were not changed.','TerraScript parser/runtime compatibility and generated terrain shape require target-runtime validation.']}
(ROOT/'reports/iteration21-liquid-distance-cache.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
lines=['# R16 — кэширование расчёта расстояния в жидкостных структурах (Iteration 21)','','В четырёх TESF-скриптах одно и то же выражение расстояния вычислялось трижды для каждой точки объёма: отдельно для оболочки, жидкости и воздушной полости. Выражение вынесено в `distanceSquared`, вычисляемое один раз после трёх sampler-вызовов.','','## Проверка исходников','']
for r in rows:
 lines += [f"### `{Path(r['file']).name}`",f"- Объявлений cache: {r['cache_declarations']}; использований порогов: {r['distance_threshold_uses']}; оставшихся inline-выражений: {r['remaining_inline_distance_expressions']}.",f"- Вызовов simplex sampler на точку: {r['simplex_sampler_calls_per_voxel']} (не изменено).",f"- `pow()` в выражении расстояния: 9 → 3; сокращение на {r['distance_pow_call_reduction_percent']}%.",f"- Результат аудита: {'PASS' if r['passed'] else 'FAIL'}.",'']
lines += ['## Границы утверждений','- Сокращено количество повторных вычислений выражения расстояния на уровне исходного кода; фактическое ускорение не измерялось.','- Геометрия, радиусы, warp, squish, длина потоков, случайные параметры, sampler-вызовы, чтения/записи блоков и feature-привязки не менялись.','- Необходимы TerraScript runtime compile и визуальная проверка формы в целевой сборке; до них оптимизация считается статически проверенной, но не runtime-принятой.']
(ROOT/'docs/R16_LIQUID_DISTANCE_CACHE_OPTIMIZATION.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps(report['summary'],ensure_ascii=False))
