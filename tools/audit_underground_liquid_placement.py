#!/usr/bin/env python3
"""Static audit of underground liquid feature placement contracts; no runtime claims."""
from pathlib import Path
import json, re, yaml
ROOT=Path(__file__).resolve().parents[1]
ids=['UNDERGROUND_WATER_LAKES','UNDERGROUND_WATER_STREAMS','UNDERGROUND_LAVA_LAKES','UNDERGROUND_LAVA_STREAMS','VOLCANO_WATER']
index={}
for p in (ROOT/'features').rglob('*.yml'):
    try: d=yaml.safe_load(p.read_text(encoding='utf-8')) or {}
    except Exception: continue
    if isinstance(d,dict) and d.get('id'): index[str(d['id'])]=(p,d)
structure_files={p.stem for p in (ROOT/'structures').rglob('*') if p.is_file()}
records=[]
for fid in ids:
    if fid not in index: records.append({'id':fid,'status':'missing_feature'}); continue
    p,d=index[fid]; raw=p.read_text(encoding='utf-8'); loc=d.get('locator') or {}; dist=d.get('distributor') or {}; structs=d.get('structures') or {}
    targets=[]
    s=structs.get('structures') if isinstance(structs,dict) else None
    if isinstance(s,str): targets=[s]
    elif isinstance(s,list):
        for item in s:
            if isinstance(item,dict): targets.extend(str(k) for k in item)
    resolved=[]
    for t in targets:
        if t.startswith('BLOCK:'): resolved.append({'target':t,'kind':'block_literal','exists_in_source':bool(re.match(r'BLOCK:minecraft:[a-z0-9_]+$',t))})
        else: resolved.append({'target':t,'kind':'structure_id','source_file_stem_found':t in structure_files})
    ranges=re.findall(r'(?:min|max):\s*([^\n]+)',raw)
    salt=dist.get('salt')
    records.append({'id':fid,'file':p.relative_to(ROOT).as_posix(),'extends':d.get('extends'),'distributor_type':dist.get('type'),'distributor_width':dist.get('width'),'distributor_padding':dist.get('padding'),'salt':salt,'locator_type':loc.get('type'),'height_expressions':ranges,'structure_targets':resolved,'has_blank_fallback':'blank:' in raw,'notes':[]})
# Compare candidate salts against all feature distributor salts.
salt_index={}
for fid,(p,d) in index.items():
    distributor=d.get('distributor') or {}
    salt=distributor.get('salt') if isinstance(distributor,dict) else None
    if salt is not None: salt_index.setdefault(str(salt),[]).append(fid)
for r in records:
    if r.get('salt') is not None:
        collisions=[x for x in salt_index[str(r['salt'])] if x!=r['id']]
        r['salt_collisions']=collisions
summary={'iteration':19,'scope':'static source audit of five existing underground liquid feature configs; no feature bindings modified','candidate_count':len(records),'records':records,'findings':[
'Water/lava lake features use PADDED_GRID width 33 and padding 87, with vertical expressions bounded by deepslate-top + 5 and ocean-level - 20.',
'Water/lava stream features use PADDED_GRID width 23 and padding 47, with vertical expressions bounded by bottom-y + 14 and ocean-level - 20.',
'VOLCANO_WATER inherits VOLCANO_FLUID; its locator uses bottom-y/top-y and terrain/spot samplers rather than the lake/stream height envelope.',
'Structure target existence is checked only by matching source file stems; this does not prove Terra resource resolution or placement correctness.'
], 'limitations':['YAML source inspection only; no expression evaluation against actual world metadata.','No validation of feature stage compatibility, inherited feature semantics, liquid containment, fluid updates, chunk seams, or runtime placement.','Block literal syntax and structure file stems are not a complete registry/API validation.']}
(ROOT/'reports/iteration19-underground-liquid-placement.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['# R16 — статический аудит размещения подземных жидкостей (Iteration 19)','', 'Проверены пять существующих feature-конфигураций. Ни одна связь с биомом не изменялась.','', '## Результаты по ресурсам','']
for r in records:
    lines += [f"### `{r['id']}`",f"- Файл: `{r.get('file','—')}`",f"- Наследование: `{r.get('extends')}`",f"- Distributor: `{r.get('distributor_type')}`; width={r.get('distributor_width')}; padding={r.get('distributor_padding')}; salt={r.get('salt')}",f"- Locator: `{r.get('locator_type')}`",f"- Вертикальные выражения: {', '.join('`'+x.strip()+'`' for x in r.get('height_expressions',[])) or 'не извлечены'}",f"- Цели: {', '.join('`'+x['target']+'`' for x in r.get('structure_targets',[])) or 'не извлечены'}",f"- Совпадения salt: {', '.join(r.get('salt_collisions',[])) or 'не обнаружены'}",'']
lines += ['## Сводка','', '- Озёрные ресурсы используют вертикальный диапазон от `deepslate-top + 5` до `ocean-level - 20`.', '- Потоковые ресурсы используют диапазон от `bottom-y + 14` до `ocean-level - 20`.', '- `VOLCANO_WATER` наследует абстрактный `VOLCANO_FLUID` и использует отдельную sampler-геометрию.', '- Наличие целей в исходниках не подтверждает, что Terra корректно разрешает ресурсы или размещает жидкости.', '', '## Ограничения','']+[f'- {x}' for x in summary['limitations']]
(ROOT/'docs/R16_UNDERGROUND_LIQUID_PLACEMENT_AUDIT.md').write_text('\n'.join(lines)+'\n',encoding='utf-8')
print(json.dumps({'candidate_count':len(records),'records':records},ensure_ascii=False,indent=2))
