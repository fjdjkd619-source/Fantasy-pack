#!/usr/bin/env python3
"""Conservative static geometry/workload audit for underground liquid TESF scripts.
No TerraScript evaluation or runtime performance claims are made."""
from pathlib import Path
import json, math, re, yaml
ROOT=Path(__file__).resolve().parents[1]
CASES={
 'large_underground_water_lake': {'kind':'lake','radius_min':4.5,'radius_max':5.49,'warp':3,'length_min':0,'length_max':0,'squish_min':1.0},
 'large_underground_lava_lake': {'kind':'lake','radius_min':5.0,'radius_max':7.97,'warp':3,'length_min':0,'length_max':0,'squish_min':1.0},
 'underground_water_stream': {'kind':'stream','radius_min':4.5,'radius_max':5.49,'warp':3,'length_min':10,'length_max':21,'squish_min':1.0},
 'underground_lava_stream': {'kind':'stream','radius_min':4.5,'radius_max':5.49,'warp':3,'length_min':10,'length_max':21,'squish_min':1.0},
}
records=[]
for stem,c in CASES.items():
 p=ROOT/'structures'/'geological'/f'{stem}.tesf'
 raw=p.read_text(encoding='utf-8')
 r=c['radius_max']; w=c['warp']; half=c['length_max']/2
 # A unit direction vector has each horizontal component bounded by 1.
 horizontal= r+w+half
 vertical=(r+w)/c['squish_min']
 # Conservative integer loop counts from open interval bounds; endpoints are not evaluated.
 side=math.ceil(2*(r+w))
 yside=math.ceil(2*vertical)
 cross_section=side*yside*side
 longitudinal=c['length_max'] if c['kind']=='stream' else 1
 estimated=cross_section*longitudinal
 records.append({
  'id':stem,'file':p.relative_to(ROOT).as_posix(),'kind':c['kind'],
  'radius_range':[c['radius_min'],c['radius_max']],'warp':w,'length_range':[c['length_min'],c['length_max']],
  'squish_lower_bound':c['squish_min'],'conservative_horizontal_half_extent_blocks':round(horizontal,2),
  'conservative_vertical_half_extent_blocks':round(vertical,2),'conservative_cross_section_loop_bound':cross_section,
  'conservative_total_inner_loop_bound':estimated,'sampler_calls_per_inner_iteration':3,
  'estimated_sampler_call_upper_bound':estimated*3,
  'getBlock_calls_per_inner_iteration':len(re.findall(r'\bgetBlock\s*\(',raw)),
  'check_calls_per_inner_iteration':len(re.findall(r'\bcheck\s*\(',raw)),
  'uses_origin_coordinates_in_sampler':bool(re.search(r'origin[XYZ]\s*\(',raw)),
  'uses_offset_coordinates_for_writes':bool(re.search(r'block\(x\s*\+\s*xOffset',raw)),
  'notes':[]})
# Verify relevant distributor envelopes without interpreting Terra's runtime math.
feature_ids={'large_underground_water_lake':'UNDERGROUND_WATER_LAKES','large_underground_lava_lake':'UNDERGROUND_LAVA_LAKES','underground_water_stream':'UNDERGROUND_WATER_STREAMS','underground_lava_stream':'UNDERGROUND_LAVA_STREAMS'}
feature_index={}
for fp in (ROOT/'features').rglob('*.yml'):
 try: d=yaml.safe_load(fp.read_text(encoding='utf-8')) or {}
 except Exception: continue
 if isinstance(d,dict) and d.get('id'): feature_index[str(d['id'])]=(fp,d)
for rec in records:
 fid=feature_ids[rec['id']]
 if fid in feature_index:
  fp,d=feature_index[fid]; dist=d.get('distributor') or {}
  rec['feature_id']=fid; rec['feature_file']=fp.relative_to(ROOT).as_posix()
  rec['distributor']={k:dist.get(k) for k in ('type','width','padding','salt')}
  rec['padding_minus_horizontal_extent']=round((dist.get('padding') or 0)-rec['conservative_horizontal_half_extent_blocks'],2)
  if rec['conservative_total_inner_loop_bound']>50000:
   rec['notes'].append('Conservative nested-loop bound exceeds 50,000 iterations per placement; profile before tuning or changing geometry.')
  if rec['padding_minus_horizontal_extent']<0:
   rec['notes'].append('Static envelope exceeds declared padding; requires Terra placement semantics review.')
summary={'iteration':20,'scope':'static geometry and source-level workload bounds for four liquid TESF structures; no source geometry modified','records':records,'findings':[
 'Stream structures repeat a warped cross-section along a randomized direction; the conservative horizontal bound includes radius, warp, and half-length.',
 'The stream loop multiplies cross-section work by its longitudinal iteration count. The reported loop bounds are deliberately conservative estimates, not measured executed iterations.',
 'Each inner iteration computes three simplex sampler values. This makes stream scripts a priority for controlled profiling on the target Terra runtime.',
 'Structure writes are offset along the stream axis while the shape predicate is evaluated in the local cross-section coordinates; this appears intentional for a swept tube but needs visual/runtime confirmation.',
 'Chunk-seam safety cannot be established from the script alone; it depends on Terra feature padding, structure execution bounds, and chunk scheduling semantics.'
], 'limitations':['Random integer endpoint semantics and TESF loop execution were not evaluated by a Terra interpreter.','No world metadata, block registry, fluid simulation, chunk scheduler, or runtime profiler was available.','The horizontal bounds assume the normalized direction vector has component magnitudes no greater than one.','No feature bindings, salts, or structure scripts were changed.']}
(ROOT/'reports/iteration20-underground-liquid-geometry.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['# R16 — аудит геометрии подземных жидкостных структур (Iteration 20)','','Проверены четыре TESF-скрипта озёр и потоков. Исходная геометрия и feature-привязки не изменялись.','','## Оценки по скриптам','']
for r in records:
 lines += [f"### `{r['id']}`",f"- Радиус: `{r['radius_range'][0]}–{r['radius_range'][1]}`; warp: `{r['warp']}`; длина: `{r['length_range'][0]}–{r['length_range'][1]}`.",f"- Консервативная горизонтальная полу-граница: `{r['conservative_horizontal_half_extent_blocks']}` блока; вертикальная: `{r['conservative_vertical_half_extent_blocks']}`.",f"- Верхняя оценка вложенных итераций: `{r['conservative_total_inner_loop_bound']}`; вызовов sampler: до `{r['estimated_sampler_call_upper_bound']}`.",f"- Feature distributor: `{r.get('distributor')}`.",f"- getBlock() на внутреннюю итерацию: `{r['getBlock_calls_per_inner_iteration']}`; check(): `{r['check_calls_per_inner_iteration']}`."]
 if r['notes']: lines += [f"- Замечания: {'; '.join(r['notes'])}."]
 lines += ['']
lines += ['## Выводы','']+[f'- {x}' for x in summary['findings']]+['','## Ограничения','']+[f'- {x}' for x in summary['limitations']]
(ROOT/'docs/R16_UNDERGROUND_LIQUID_GEOMETRY_AUDIT.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({'iteration':20,'records':records},ensure_ascii=False,indent=2))
