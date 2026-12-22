#!/usr/bin/env python3
"""Audit the 30 designated rare/fantasy biome profiles without claiming runtime acceptance."""
from __future__ import annotations
import argparse, json, sys
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'tools'))
from build_r16_catalog import FANTASY_RARE_IDS, load_yaml, palette_ids
REQUIRED=('terra:biome/temperature','terra:biome/downfall','minecraft:visual/fog_color','terra:biome/water_color','minecraft:visual/sky_color')
def main():
    ap=argparse.ArgumentParser(description=__doc__); ap.add_argument('--report',default='reports/iteration11-biome-profile-audit.json'); args=ap.parse_args()
    ymls=sorted((ROOT/'biomes').rglob('*.yml')); by_id={}
    for p in ymls:
        d=load_yaml(p) or {}
        if isinstance(d,dict) and d.get('type')=='BIOME' and d.get('id'):
            by_id[str(d['id'])]=(p,d)
    distribution='\n'.join(p.read_text(encoding='utf-8') for p in (ROOT/'biome-distribution').rglob('*.yml'))
    colors=load_yaml(ROOT/'biomes'/'colors.yml') or {}
    rows=[]; errors=[]; sigs={}
    for bid in sorted(FANTASY_RARE_IDS):
        if bid not in by_id:
            errors.append(f'{bid}: missing biome config'); continue
        p,d=by_id[bid]; attrs=d.get('attributes') or {}; stages=d.get('features') or {}
        missing=[k for k in REQUIRED if k not in attrs]
        if missing: errors.append(f'{bid}: missing climate/atmosphere attributes {missing}')
        if bid not in colors: errors.append(f'{bid}: missing color map entry')
        if bid not in distribution: errors.append(f'{bid}: not found in biome distribution configs')
        if not isinstance(d.get('palette'),list) or len(d.get('palette',[]))<2: errors.append(f'{bid}: incomplete surface palette')
        if not isinstance(stages,dict) or not stages: errors.append(f'{bid}: no feature stages')
        signature=(tuple(d.get('extends',[])),tuple(map(str,d.get('palette',[]))),tuple((k,tuple(v) if isinstance(v,list) else ()) for k,v in sorted(stages.items())))
        sig=sigs.get(signature)
        if sig: errors.append(f'{bid}: duplicate biome design signature with {sig}')
        else: sigs[signature]=bid
        rows.append({'id':bid,'source':p.relative_to(ROOT).as_posix(),'vanilla_mapping':d.get('vanilla'),'temperature':attrs.get('terra:biome/temperature'),'downfall':attrs.get('terra:biome/downfall'),'has_precipitation':attrs.get('terra:biome/has_precipitation'),'palette_entries':len(d.get('palette',[])),'feature_stages':{k:len(v) if isinstance(v,list) else 0 for k,v in stages.items()},'explicit_climate_complete':not missing,'color_registered':bid in colors,'distribution_registered':bid in distribution,'status':'configured_unverified'})
    payload={'iteration':11,'category':'30 designated rare/fantasy profiles','static_only':True,'configured_profiles':len(rows),'profiles_with_complete_explicit_climate':sum(r['explicit_climate_complete'] for r in rows),'unique_design_signatures':len(sigs),'errors':errors,'biomes':rows,'note':'This verifies config completeness and signature diversity only. It does not test generated biome distribution, terrain visuals, weather simulation, or seasonal transitions.'}
    out=ROOT/args.report; out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'configured_profiles':len(rows),'complete_climate':payload['profiles_with_complete_explicit_climate'],'unique_signatures':len(sigs),'errors':len(errors),'report':str(out)},ensure_ascii=False,indent=2))
    if errors: print('\n'.join(errors)); raise SystemExit(1)
if __name__=='__main__': main()
