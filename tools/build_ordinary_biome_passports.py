#!/usr/bin/env python3
"""Build static, source-faithful passports for the 30 ordinary biome tranche."""
from __future__ import annotations
import argparse, json
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]
IDS=json.loads((ROOT/'reports/iteration12-ordinary-biome-climate.json').read_text())['changed_biomes']
FEATURE_GROUPS=('landforms','flora','trees','structures','preprocessors','postprocessors','slabs')
CLIMATE=('terra:biome/temperature','terra:biome/downfall','terra:biome/has_precipitation')
def load(p):
    try: return yaml.safe_load(p.read_text(encoding='utf-8')) or {}
    except Exception: return {}
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--json',default='reports/iteration13-ordinary-biome-passports.json'); ap.add_argument('--markdown',default='docs/R16_ORDINARY_BIOME_PASSPORTS.md'); a=ap.parse_args()
    index={}
    for p in sorted((ROOT/'biomes').rglob('*.yml')):
        d=load(p)
        if isinstance(d,dict) and d.get('type')=='BIOME' and d.get('id'): index[str(d['id'])]=(p,d)
    rows=[]; errors=[]; warnings=[]
    for bid in IDS:
        if bid not in index:
            errors.append(f'{bid}: missing source'); continue
        p,d=index[bid]; attrs=d.get('attributes') or {}; features=d.get('features') or {}
        groups={k:list(v) if isinstance(v,list) else [] for k,v in features.items() if k in FEATURE_GROUPS}
        climate_missing=[k for k in CLIMATE if k not in attrs]
        if climate_missing: warnings.append(f'{bid}: climate inherited/implicit fields not explicit: {", ".join(climate_missing)}')
        if not d.get('palette') and not d.get('extends'): errors.append(f'{bid}: no local palette or inheritance')
        if not d.get('extends'): warnings.append(f'{bid}: no declared parent chain')
        if not groups and 'river' not in p.parts: warnings.append(f'{bid}: no local feature groups')
        rows.append({'id':bid,'source':p.relative_to(ROOT).as_posix(),'biome_class':'river' if 'river' in p.parts else 'land','vanilla_mapping':d.get('vanilla'),'extends':d.get('extends',[]),'tags':d.get('tags',[]),'palette_entries':len(d.get('palette') or []),'slant_profiles':len(d.get('slant') or []),'slant_depth':d.get('slant-depth'),'climate':{k:attrs.get(k) for k in CLIMATE},'visual_palette':{k:attrs.get(k) for k in ('minecraft:visual/fog_color','terra:biome/water_color','minecraft:visual/water_fog_color','minecraft:visual/sky_color','terra:biome/grass_color','terra:biome/foliage_color')},'local_feature_groups':groups,'local_feature_counts':{k:len(v) for k,v in groups.items()},'local_feature_total':sum(map(len,groups.values())),'passport_status':'static_profile_documented_not_runtime_accepted'})
    payload={'iteration':13,'scope':'30 ordinary biome profiles changed in iteration 12','static_only':True,'profile_count':len(rows),'land_profiles':sum(r['biome_class']=='land' for r in rows),'river_profiles':sum(r['biome_class']=='river' for r in rows),'profiles_with_explicit_climate':sum(not any(k not in (index[r['id']][1].get('attributes') or {}) for k in CLIMATE) for r in rows),'local_feature_references':sum(r['local_feature_total'] for r in rows),'errors':errors,'warnings':warnings,'profiles':rows,'limitations':['Passports record local YAML declarations; Terra inheritance is not flattened or simulated.','Feature names are recorded as authored; runtime registration and spawn success are not proven.','Climate values and visuals are configuration data, not evidence of in-game seasonal or weather behavior.','No biome is marked accepted by this static audit.']}
    jp=ROOT/a.json; jp.parent.mkdir(parents=True,exist_ok=True); jp.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
    lines=['# R16 — Ordinary Biome Passports (Iteration 13)','',f"Static catalog of {len(rows)} ordinary profiles from the Iteration 12 climate tranche.",'','> These passports preserve local YAML declarations. They do not flatten Terra inheritance or claim runtime/visual acceptance.','']
    for r in rows:
        lines += [f"## {r['id']}",'',f"- Source: `{r['source']}`",f"- Class: {r['biome_class']}",f"- Vanilla mapping: `{r['vanilla_mapping']}`",f"- Inherits: `{r['extends']}`",f"- Tags: `{', '.join(r['tags']) or 'none locally declared'}`",f"- Local palette entries / slant profiles: {r['palette_entries']} / {r['slant_profiles']}",f"- Climate: `{json.dumps(r['climate'],ensure_ascii=False)}`",f"- Visual colors: `{json.dumps(r['visual_palette'],ensure_ascii=False)}`",'- Local feature groups:']
        if r['local_feature_groups']:
            for k,v in r['local_feature_groups'].items(): lines.append(f"  - **{k}** ({len(v)}): {', '.join(map(str,v))}")
        else: lines.append('  - None locally declared; profile relies on inheritance or has no local feature group.')
        lines += ['',f"- Status: `{r['passport_status']}`",'']
    lines += ['## Audit limitations','']+[f'- {x}' for x in payload['limitations']]
    md=ROOT/a.markdown; md.parent.mkdir(parents=True,exist_ok=True); md.write_text('\n'.join(lines)+'\n')
    print(json.dumps({k:payload[k] for k in ('profile_count','land_profiles','river_profiles','profiles_with_explicit_climate','local_feature_references','errors','warnings')},ensure_ascii=False,indent=2))
    if errors: raise SystemExit(1)
if __name__=='__main__': main()
