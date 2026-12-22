#!/usr/bin/env python3
"""Audit explicit cave-biome -> feature -> structure chains; no inheritance/runtime claims."""
from pathlib import Path
from collections import Counter
import json, yaml
ROOT=Path(__file__).resolve().parents[1]
parsed={}
for p in ROOT.rglob('*.yml'):
    try:
        d=yaml.safe_load(p.read_text(encoding='utf-8'))
    except Exception:
        continue
    if isinstance(d,dict) and d.get('id') is not None:
        parsed.setdefault(str(d['id']),[]).append((p,d))
features={k:v[0] for k,v in parsed.items() if v[0][1].get('type')=='FEATURE' and 'features' in v[0][0].parts}
known_structures={p.stem for p in (ROOT/'structures').rglob('*.tesf')} | {p.stem for p in (ROOT/'structures').rglob('*.schem')}
for vals in parsed.values():
    for p,d in vals:
        if 'structures' in p.parts and d.get('id') is not None: known_structures.add(str(d['id']))
records=[]
for p in sorted((ROOT/'biomes'/'cave').rglob('*.yml')):
    d=yaml.safe_load(p.read_text(encoding='utf-8')) or {}
    groups=d.get('features') or {}; stages={}; missing=[]; structure_targets=[]
    if not isinstance(groups,dict): groups={}
    for stage,ids in groups.items():
        if not isinstance(ids,list): continue
        stages[stage]=[]
        for fid in ids:
            fid=str(fid); item={'id':fid,'feature_file':None,'targets':[]}
            if fid not in features:
                missing.append({'stage':stage,'feature':fid})
            else:
                fp,fd=features[fid]; item['feature_file']=fp.relative_to(ROOT).as_posix()
                raw=(fd.get('structures') or {}).get('structures') if isinstance(fd.get('structures'),dict) else None
                if isinstance(raw,str): targets=[raw]
                elif isinstance(raw,list): targets=[str(x) for x in raw if isinstance(x,str)]
                elif isinstance(raw,dict): targets=[str(x) for x in raw]
                else: targets=[]
                item['targets']=targets
                for target in targets:
                    if target.startswith('BLOCK:') or target in ('AIR','BLANK'): continue
                    structure_targets.append({'feature':fid,'target':target,'known':target in known_structures})
            stages[stage].append(item)
    records.append({'id':d.get('id'),'file':p.relative_to(ROOT).as_posix(),'extends':d.get('extends',[]),'local_feature_count':sum(len(v) for v in stages.values()),'stages':stages,'missing_features':missing,'structure_targets':structure_targets,'local_structure_feature_count':sum(1 for s in stages.values() for f in s if f['targets'])})
summary={'iteration':15,'scope':'explicit local references in biomes/cave/**/*.yml','cave_profile_count':len(records),'local_feature_references':sum(x['local_feature_count'] for x in records),'missing_feature_references':sum(len(x['missing_features']) for x in records),'feature_configs_with_structure_targets':sum(x['local_structure_feature_count'] for x in records),'structure_target_references':sum(len(x['structure_targets']) for x in records),'unknown_structure_targets':[{'biome':x['id'],**t} for x in records for t in x['structure_targets'] if not t['known']],'stage_counts':dict(Counter(stage for x in records for stage in x['stages'])),'biomes':records,'limitations':['Only explicit local feature lists are counted; inherited feature groups are not expanded.','A feature reference and target ID do not prove Terra placement or successful generation.','No TerraScript compilation, runtime, cross-chunk, or visual test was run.']}
(ROOT/'reports').mkdir(exist_ok=True)
(ROOT/'reports/iteration15-underground-feature-chains.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['# R16 — аудит цепочек подземной генерации (Iteration 15)','',f"Профилей: **{summary['cave_profile_count']}**; явных локальных feature-ссылок: **{summary['local_feature_references']}**; feature-конфигураций с целями структур: **{summary['feature_configs_with_structure_targets']}**; ссылок на цели структур: **{summary['structure_target_references']}**.",'', 'Аудит проходит только по локальным ссылкам YAML. Наследуемые группы не разворачиваются.','']
for x in records:
    lines += [f"## {x['id']}",'',f"- Файл: `{x['file']}`",f"- Локальные feature-ссылки: {x['local_feature_count']}",f"- Feature-конфигурации с целями структур: {x['local_structure_feature_count']}"]
    for stage,items in x['stages'].items():
        lines.append(f"- `{stage}`:")
        for item in items:
            suffix=f" → {', '.join('`'+t+'`' for t in item['targets'])}" if item['targets'] else ''
            lines.append(f"  - `{item['id']}` ({'`'+item['feature_file']+'`' if item['feature_file'] else 'MISSING'}){suffix}")
    if x['missing_features']: lines.append(f"- **Отсутствующие feature IDs:** {x['missing_features']}")
    lines.append('')
lines += ['## Ограничения','']+[f'- {s}' for s in summary['limitations']]
(ROOT/'docs/R16_UNDERGROUND_FEATURE_CHAIN_AUDIT.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in summary.items() if k not in ('biomes','limitations')},ensure_ascii=False))
