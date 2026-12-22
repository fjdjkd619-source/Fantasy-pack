#!/usr/bin/env python3
"""Static geometry and registration audit for the Iteration 11 structure tranche.

This is not a TerraScript compiler and does not prove PNX runtime behavior.
"""
from __future__ import annotations
import argparse, json, re
from pathlib import Path
import yaml

IDS = [
    'fantasy_high_pass_monastery',
    'fantasy_ashen_sky_observatory',
    'fantasy_aspen_moot_hall',
    'fantasy_wraithbone_ossuary',
    'fantasy_glasswind_wayhouse',
    'fantasy_tide_chart_house',
]
FEATURES = {
    'FANTASY_HIGH_PASS_MONASTERIES': ('fantasy_high_pass_monastery', ['biomes/land/polar/tundra/mountain/snowy_mountains.yml']),
    'FANTASY_ASHEN_SKY_OBSERVATORIES': ('fantasy_ashen_sky_observatory', ['biomes/land/temperate/mediterranean/fantasy/frostfire_caldera.yml', 'biomes/land/temperate/mediterranean/fantasy/obsidian_crown_range.yml']),
    'FANTASY_ASPEN_MOOT_HALLS': ('fantasy_aspen_moot_hall', ['biomes/land/continental/monsoon_continental/forest/birch_forest.yml', 'biomes/land/continental/humid_continental/forest/golden_aspen_sanctum.yml']),
    'FANTASY_WRAITHBONE_OSSUARIES': ('fantasy_wraithbone_ossuary', ['biomes/land/dry/cold_semi_arid/wraithbone_steppe.yml']),
    'FANTASY_GLASSWIND_WAYHOUSES': ('fantasy_glasswind_wayhouse', ['biomes/land/dry/desert/red/glasswind_badlands.yml']),
    'FANTASY_TIDE_CHART_HOUSES': ('fantasy_tide_chart_house', ['biomes/land/maritime/wet/sapphire_tidal_reach.yml']),
}
BLOCK_RE = re.compile(r'^\s*block\(\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*(-?\d+)\s*,\s*"([^"]+)"\s*\)\s*;\s*$')

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--root',default=str(Path(__file__).resolve().parents[1]))
    ap.add_argument('--report')
    args=ap.parse_args(); root=Path(args.root)
    all_block_ids=set()
    tranche_paths = {root/'structures'/'fantasy'/f'{sid}.tesf' for sid in IDS}
    for p in (root/'structures').rglob('*.tesf'):
        if p in tranche_paths:
            continue
        for m in re.finditer(r'\bblock\([^\n]*?,\s*"([^"]+)"',p.read_text(encoding='utf-8',errors='replace')):
            all_block_ids.add(m.group(1))
    results=[]; errors=[]
    for sid in IDS:
        p=root/'structures'/'fantasy'/f'{sid}.tesf'
        if not p.exists(): errors.append(f'missing structure file: {p.relative_to(root)}'); continue
        coords={}; used=set(); lines=p.read_text(encoding='utf-8').splitlines()
        for n,line in enumerate(lines,1):
            stripped=line.strip()
            if not stripped or stripped.startswith('//'): continue
            m=BLOCK_RE.match(line)
            if not m:
                errors.append(f'{p.name}:{n}: unsupported or malformed statement in tranche audit'); continue
            x,y,z,block=m.groups(); pos=(int(x),int(y),int(z));
            if pos in coords: errors.append(f'{p.name}:{n}: duplicate coordinate {pos} also written at line {coords[pos]}')
            coords[pos]=n; used.add(block)
        if not coords: errors.append(f'{p.name}: no block placements')
        unknown_ids = used - all_block_ids
        if unknown_ids: errors.append(f'{p.name}: block IDs not used elsewhere in baseline pack: {sorted(unknown_ids)}')
        xs=[c[0] for c in coords]; ys=[c[1] for c in coords]; zs=[c[2] for c in coords]
        results.append({
            'id':sid,'path':p.relative_to(root).as_posix(),'block_calls':len(coords),
            'unique_block_ids':len(used),'block_ids':sorted(used),
            'unknown_to_existing_pack_registry':sorted(used-all_block_ids),
            'bounds':{'x':[min(xs),max(xs)],'y':[min(ys),max(ys)],'z':[min(zs),max(zs)]},
            'status':'configured_unverified'
        })
    feature_results=[]
    feature_dir=root/'features'/'fantasy'
    used_salts = {}
    for fid,(sid,biome_rels) in FEATURES.items():
        candidates=[]
        for p in feature_dir.glob('*.yml'):
            d=yaml.safe_load(p.read_text(encoding='utf-8')) or {}
            if d.get('id')==fid: candidates.append((p,d))
        if len(candidates)!=1:
            errors.append(f'{fid}: expected exactly one feature config, found {len(candidates)}'); continue
        p,d=candidates[0]
        salt=(d.get('distributor') or {}).get('salt')
        if salt in used_salts: errors.append(f'{fid}: salt {salt} duplicates {used_salts[salt]}')
        used_salts[salt]=fid
        target=(d.get('structures') or {}).get('structures')
        if target!=sid: errors.append(f'{fid}: target {target!r} does not match {sid!r}')
        biome_entries=[]
        for biome_rel in biome_rels:
            bp=root/biome_rel
            bd=yaml.safe_load(bp.read_text(encoding='utf-8')) or {}
            refs=(bd.get('features') or {}).get('structures',[])
            if fid not in refs: errors.append(f'{fid}: not registered in {biome_rel}')
            biome_entries.append({'biome':bd.get('id'),'biome_path':biome_rel,'registered':fid in refs})
        feature_results.append({'feature_id':fid,'target':target,'feature_path':p.relative_to(root).as_posix(),'biomes':biome_entries,'salt':(d.get('distributor') or {}).get('salt')})
    payload={'iteration':11,'scope':'six newly authored structure roots only','static_only':True,'errors':errors,'structures':results,'feature_links':feature_results,'note':'No TerraScript compilation, block-registry check against the actual PNX server, terrain fit, inter-chunk, visual or gameplay acceptance is performed by this audit.'}
    target=Path(args.report) if args.report else root/'reports'/'iteration11-geometry-audit.json'
    target.parent.mkdir(parents=True,exist_ok=True); target.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps({'structures':len(results),'total_block_placements':sum(x['block_calls'] for x in results),'feature_links':len(feature_results),'errors':len(errors),'report':str(target)},ensure_ascii=False,indent=2))
    if errors:
        print('\n'.join(errors)); raise SystemExit(1)

if __name__=='__main__': main()
