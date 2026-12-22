#!/usr/bin/env python3
"""Build source-grounded passports for configured underground biome profiles."""
from pathlib import Path
import json, re
import yaml

ROOT = Path(__file__).resolve().parents[1]
BASE = ROOT / 'biomes' / 'cave'
OUT_JSON = ROOT / 'reports' / 'iteration14-underground-biome-passports.json'
OUT_MD = ROOT / 'docs' / 'R16_UNDERGROUND_BIOME_PASSPORTS.md'

def flatten_files():
    return sorted(BASE.rglob('*.yml'))

def clean_ref(value):
    if isinstance(value, str):
        return value.split(':', 1)[0].strip()
    return str(value)

records=[]
for path in flatten_files():
    raw = yaml.safe_load(path.read_text(encoding='utf-8')) or {}
    features = raw.get('features') or {}
    if not isinstance(features, dict): features={}
    groups={}
    for group, values in features.items():
        if isinstance(values, list): groups[group]=[clean_ref(x) for x in values]
    attrs=raw.get('attributes') or {}
    palette=raw.get('palette') or []
    palette_entries=[]
    for item in palette:
        if isinstance(item, dict):
            palette_entries.extend(str(k) for k in item.keys())
        else: palette_entries.append(str(item))
    rec={
      'id': raw.get('id'), 'file': path.relative_to(ROOT).as_posix(),
      'extends': raw.get('extends', []), 'vanilla_anchor': raw.get('vanilla'),
      'palette_entries': palette_entries,
      'feature_groups': groups,
      'feature_count': sum(len(v) for v in groups.values()),
      'explicit_climate_fields': sorted(k for k in attrs if k.startswith('terra:biome/') or k.startswith('minecraft:visual/')),
      'climate_complete_explicitly': all(k in attrs for k in ['terra:biome/temperature','terra:biome/downfall','terra:biome/has_precipitation']),
      'notes': []
    }
    if not rec['climate_complete_explicitly']:
        rec['notes'].append('Полный климатический набор не задан непосредственно в этом файле; возможное наследование не проверялось runtime.')
    if not groups.get('structures'):
        rec['notes'].append('Локальная группа structures отсутствует; наследование/размещение структур не подтверждено этим паспортом.')
    rec['feature_refs_total']=rec['feature_count']
    records.append(rec)

records.sort(key=lambda x: (x['id'] or '', x['file']))
OUT_JSON.parent.mkdir(parents=True, exist_ok=True)
OUT_JSON.write_text(json.dumps({'iteration':14,'scope':'biomes/cave/**/*.yml','count':len(records),'biomes':records},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
lines=['# R16 — паспорта подземных биомов','',
       'Сформировано из текущих YAML-профилей `biomes/cave/`. Документ фиксирует только сведения, явно присутствующие в профилях. Наследуемые параметры и фактическое поведение Terra не считаются подтверждёнными без runtime-проверки.','',
       f'Всего профилей: **{len(records)}**.','']
for r in records:
    lines += [f"## {r['id']}",'',f"- Файл: `{r['file']}`",f"- Базовые профили: {', '.join('`'+str(x)+'`' for x in (r['extends'] if isinstance(r['extends'],list) else [r['extends']])) or 'не указаны'}",f"- Ванильная опора: `{r['vanilla_anchor'] or 'не указана'}`",f"- Палитра: {', '.join('`'+x+'`' for x in r['palette_entries']) or 'не задана'}",f"- Локальные feature-ссылки: **{r['feature_count']}**"]
    for group, refs in r['feature_groups'].items():
        lines.append(f"  - `{group}`: {', '.join('`'+x+'`' for x in refs)}")
    lines.append(f"- Явно задан полный климатический набор: **{'да' if r['climate_complete_explicitly' ] else 'нет'}**")
    for note in r['notes']: lines.append(f'- Ограничение аудита: {note}')
    lines.append('')
lines += ['## Границы аудита','',
          '- Наличие ссылки в YAML не доказывает, что feature корректно размещается в мире.',
          '- Ванильная опора не доказывает отдельную генерационную форму пещер.',
          '- Отсутствие локального поля не означает отсутствие значения после наследования.',
          '- Совместимость с конкретными версиями Terra/PNX и визуальный результат не проверялись.','']
OUT_MD.write_text('\n'.join(lines),encoding='utf-8')
print(json.dumps({'biomes':len(records),'feature_refs':sum(r['feature_count'] for r in records),'explicit_climate_complete':sum(r['climate_complete_explicitly'] for r in records),'with_local_structures':sum(bool(r['feature_groups'].get('structures')) for r in records),'json':str(OUT_JSON.relative_to(ROOT)),'markdown':str(OUT_MD.relative_to(ROOT))},ensure_ascii=False))
