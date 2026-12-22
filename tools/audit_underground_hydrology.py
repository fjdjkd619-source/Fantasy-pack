#!/usr/bin/env python3
"""Inventory explicit underground liquid-generation chains without inferring runtime behavior."""
from pathlib import Path
from collections import Counter
import json, re, yaml
ROOT=Path(__file__).resolve().parents[1]
feature_index={}
for path in sorted((ROOT/'features').rglob('*.yml')):
    try: data=yaml.safe_load(path.read_text(encoding='utf-8')) or {}
    except Exception: continue
    if isinstance(data,dict) and data.get('id'):
        feature_index.setdefault(str(data['id']),(path,data))
liquid_patterns={
 'water': re.compile(r'minecraft:water|water_pool|water_stream|waterfall|spring|dripstone_cave_pools',re.I),
 'lava': re.compile(r'minecraft:lava|lava_tunnel|molten_rock|hornito|magma',re.I),
 'ice_or_drip': re.compile(r'ice|dripstone|snow|frost',re.I),
}
profiles=[]; referenced=set(); feature_records={}
for path in sorted((ROOT/'biomes'/'cave').rglob('*.yml')):
    data=yaml.safe_load(path.read_text(encoding='utf-8')) or {}; groups=data.get('features') or {}
    local=[]
    if isinstance(groups,dict):
        for stage,ids in groups.items():
            if not isinstance(ids,list): continue
            for raw_id in ids:
                fid=str(raw_id); referenced.add(fid)
                if fid not in feature_index: continue
                fp,fd=feature_index[fid]; source=fp.read_text(encoding='utf-8',errors='replace')
                classes=[name for name,pattern in liquid_patterns.items() if pattern.search(fid) or pattern.search(source)]
                if classes:
                    rec={'id':fid,'stage':str(stage),'file':fp.relative_to(ROOT).as_posix(),'classes':classes,'extends':fd.get('extends')}
                    local.append(rec); feature_records.setdefault(fid,rec)
    profiles.append({'id':data.get('id'),'file':path.relative_to(ROOT).as_posix(),'local_liquid_or_cryogenic_features':local,'local_feature_count':sum(len(v) for v in groups.values() if isinstance(v,list))})
# Inventory candidate underground water features even when not attached to a cave profile.
candidates=[]
for fid,(path,data) in sorted(feature_index.items()):
    if path.is_relative_to(ROOT/'features') and any(t in fid.lower() or t in path.as_posix().lower() for t in ('underground_water','water_stream','lava_tunnel','volcano_water')):
        candidates.append({'id':fid,'file':path.relative_to(ROOT).as_posix(),'referenced_by_cave_profile':fid in referenced,'extends':data.get('extends')})
summary={
 'iteration':18,'scope':'explicit local feature references in biomes/cave/**/*.yml plus candidate feature inventory',
 'cave_profile_count':len(profiles),'profiles_with_explicit_liquid_or_cryogenic_feature':sum(bool(p['local_liquid_or_cryogenic_features']) for p in profiles),
 'profiles_without_explicit_liquid_or_cryogenic_feature':[p['id'] for p in profiles if not p['local_liquid_or_cryogenic_features']],
 'feature_reference_count':sum(len(p['local_liquid_or_cryogenic_features']) for p in profiles),
 'feature_classes':dict(Counter(c for p in profiles for f in p['local_liquid_or_cryogenic_features'] for c in f['classes'])),
 'candidate_features':candidates,'profiles':profiles,
 'limitations':['Classification is lexical and based on explicit feature IDs/source text; it does not prove that a feature places liquid blocks successfully.',
 'Inherited feature groups are not expanded.',
 'No feature was attached to a biome in this iteration because the repository does not establish a safe, intended cave-stage binding for the orphan underground stream candidate.',
 'No Terra compilation, world generation, fluid simulation, chunk-boundary, or visual test was run.']}
(ROOT/'reports').mkdir(exist_ok=True)
(ROOT/'reports/iteration18-underground-hydrology.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['# R16 — подземная гидрология: аудит связей (Iteration 18)','',f"Проверено профилей: **{len(profiles)}**. Профилей с явными локальными водными/лавовыми/криогенными feature-ссылками: **{summary['profiles_with_explicit_liquid_or_cryogenic_feature']}**. Явных совпадений feature-ссылок: **{summary['feature_reference_count']}**.",'','## По биомам','']
for p in profiles:
    items=p['local_liquid_or_cryogenic_features']
    lines.append(f"- **{p['id']}** — "+('; '.join(f"`{x['id']}` ({x['stage']}; {', '.join(x['classes'])})" for x in items) if items else 'явной локальной водной/лавовой/криогенной feature-ссылки не найдено'))
lines += ['', '## Кандидаты подземных жидкостных feature-ресурсов','']
for c in candidates: lines.append(f"- `{c['id']}` — `{c['file']}`; ссылка из cave-профиля: **{'да' if c['referenced_by_cave_profile'] else 'нет'}**; extends: `{c['extends']}`")
lines += ['', '## Выводы и ограничения','',f"- Безопасная статическая находка: {len(summary['profiles_without_explicit_liquid_or_cryogenic_feature'])} профилей не имеют явной локальной ссылки на водную/лавовую/криогенную feature.",'- `UNDERGROUND_WATER_STREAMS` существует как feature-ресурс, но не привязан к локальным спискам 18 cave-профилей. Это кандидат на последующее проектное решение, не доказательство дефекта: наследование и целевая стадия требуют проверки.', '- Не добавлялись неподтверждённые ссылки или новые распределители.', '']
lines += ['## Ограничения','']+[f'- {x}' for x in summary['limitations']]
(ROOT/'docs/R16_UNDERGROUND_HYDROLOGY_AUDIT.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({k:v for k,v in summary.items() if k not in ('profiles','limitations')},ensure_ascii=False,indent=2))
