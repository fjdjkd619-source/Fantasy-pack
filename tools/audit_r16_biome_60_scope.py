#!/usr/bin/env python3
"""Audit the exact 30 ordinary + 30 rare/fantasy biome acceptance inventory."""
from __future__ import annotations
import argparse, json
from collections import Counter
from pathlib import Path
import yaml
ROOT=Path(__file__).resolve().parents[1]
from build_r16_catalog import FANTASY_RARE_IDS, palette_ids, feature_structure_targets

def load(path):
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f) or {}

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument("--report",default="reports/r16-biome-60-scope-audit.json")
    args=ap.parse_args()
    ordinary=json.loads((ROOT/"reports/iteration12-ordinary-biome-climate.json").read_text(encoding="utf-8"))["changed_biomes"]
    rare=sorted(FANTASY_RARE_IDS)
    candidates=[("ordinary",x) for x in ordinary]+[("rare_fantasy",x) for x in rare]
    errors=[]; warnings=[]
    by_id={}; all_ids=Counter()
    for path in sorted((ROOT/"biomes").rglob("*.yml"))+sorted((ROOT/"biomes").rglob("*.yaml")):
        data=load(path)
        if isinstance(data,dict) and data.get("type")=="BIOME" and data.get("id") is not None:
            bid=str(data["id"]); all_ids[bid]+=1
            by_id.setdefault(bid,(path,data))
    features={}
    for path in sorted((ROOT/"features").rglob("*.yml"))+sorted((ROOT/"features").rglob("*.yaml")):
        data=load(path)
        if isinstance(data,dict) and data.get("type")=="FEATURE" and data.get("id") is not None:
            features[str(data["id"])]=(path,data)
    palettes={}
    for path in sorted((ROOT/"palettes").rglob("*.yml"))+sorted((ROOT/"palettes").rglob("*.yaml")):
        data=load(path)
        if isinstance(data,dict) and data.get("type")=="PALETTE" and data.get("id") is not None:
            palettes[str(data["id"])]=path
    structure_ids={p.stem for p in (ROOT/"structures").rglob("*.tesf")} | {p.stem for p in (ROOT/"structures").rglob("*.schem")}
    for path in (ROOT/"structures").rglob("*.yml"):
        data=load(path)
        if isinstance(data,dict) and data.get("id") is not None: structure_ids.add(str(data["id"]))
    colors=load(ROOT/"biomes"/"colors.yml") or {}
    distribution="\n".join(p.read_text(encoding="utf-8") for p in (ROOT/"biome-distribution").rglob("*.yml"))
    rows=[]; signatures=Counter(); structure_signatures=Counter()
    for category,bid in candidates:
        if bid not in by_id:
            errors.append(f"{bid}: missing BIOME profile"); continue
        path,data=by_id[bid]
        if all_ids[bid]!=1: errors.append(f"{bid}: duplicate BIOME id count {all_ids[bid]}")
        extends=data.get("extends") or []
        if not isinstance(extends,list): extends=[extends]
        missing_parents=[str(x) for x in extends if str(x) not in by_id]
        if missing_parents: errors.append(f"{bid}: unresolved parent IDs {missing_parents}")
        stage_map=data.get("features") or {}
        if not isinstance(stage_map,dict): stage_map={}
        local_features=[str(x) for values in stage_map.values() if isinstance(values,list) for x in values]
        missing_features=sorted(set(x for x in local_features if x not in features))
        if missing_features: errors.append(f"{bid}: unresolved feature IDs {missing_features}")
        pref=palette_ids(data)
        missing_palettes=sorted(set(x for x in pref if x not in palettes))
        if missing_palettes: errors.append(f"{bid}: unresolved palette IDs {missing_palettes}")
        if not data.get("palette") and not extends: errors.append(f"{bid}: neither local palette nor inheritance")
        color_ref=data.get("color")
        color_key=color_ref.split(":",1)[1] if isinstance(color_ref,str) and color_ref.startswith("$biomes/colors.yml:") else None
        color_ok=bool(color_key and color_key in colors)
        if color_ref and not color_ok: errors.append(f"{bid}: color reference unresolved: {color_ref}")
        if not color_ref: warnings.append(f"{bid}: no local color reference; inheritance/runtime behavior needs review")
        distribution_ok=bid in distribution
        if not distribution_ok: errors.append(f"{bid}: not found in biome-distribution YAML")
        effective_struct_features=set()
        seen=set()
        def visit(name):
            if name in seen or name not in by_id: return
            seen.add(name)
            pp,dd=by_id[name]
            ff=dd.get("features") or {}
            if isinstance(ff,dict):
                for v in ff.get("structures",[]) if isinstance(ff.get("structures",[]),list) else []:
                    effective_struct_features.add(str(v))
            parents=dd.get("extends") or []
            if not isinstance(parents,list): parents=[parents]
            for parent in parents: visit(str(parent))
        visit(bid)
        targets=set()
        for fid in effective_struct_features:
            entry=features.get(fid)
            if entry: targets.update(feature_structure_targets(entry[1]))
        missing_targets=sorted(x for x in targets if x not in structure_ids)
        if missing_targets: errors.append(f"{bid}: structure feature targets unresolved {missing_targets}")
        if not effective_struct_features: warnings.append(f"{bid}: no local or inherited structure feature stage")
        attrs=data.get("attributes") or {}
        signature=(tuple(map(str,extends)),tuple(map(str,data.get("palette") or [])),tuple((str(k),tuple(map(str,v)) if isinstance(v,list) else ()) for k,v in sorted(stage_map.items())))
        signatures[signature]+=1
        structure_signatures[tuple(sorted(targets))]+=1
        rows.append({
            "id":bid,"category":category,"source":path.relative_to(ROOT).as_posix(),
            "parents":list(map(str,extends)),"palette_refs":pref,"local_feature_count":len(local_features),
            "local_structure_feature_count":len(stage_map.get("structures",[])) if isinstance(stage_map.get("structures",[]),list) else 0,
            "effective_structure_feature_count":len(effective_struct_features),"effective_structure_target_count":len(targets),
            "color_registered":color_ok,"distribution_registered":distribution_ok,
            "temperature":attrs.get("terra:biome/temperature"),"downfall":attrs.get("terra:biome/downfall"),
            "status":"configured_static_unverified"
        })
    payload={
        "scope":"30 ordinary + 30 rare/fantasy biome profiles","static_only":True,
        "counts":{"target_profiles":60,"ordinary_candidates":len(ordinary),"rare_fantasy_candidates":len(rare),
          "profiles_found":len(rows),"ordinary_found":sum(x["category"]=="ordinary" for x in rows),
          "rare_fantasy_found":sum(x["category"]=="rare_fantasy" for x in rows),
          "profiles_with_structure_targets":sum(x["effective_structure_target_count"]>0 for x in rows),
          "unique_full_profile_signatures":len(signatures),"unique_effective_structure_sets":len(structure_signatures)},
        "errors":errors,"warnings":warnings,"profiles":rows,
        "note":"Checks source IDs, parent/feature/palette references, biome distribution presence, color-key references and inherited structure targets. It does not flatten Terra's actual runtime inheritance, prove feature placement, compile TerraScript, generate terrain, or visually accept biomes."
    }
    out=ROOT/args.report;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"counts":payload["counts"],"errors":len(errors),"warnings":len(warnings),"report":str(out)},ensure_ascii=False,indent=2))
    if errors:
        print("\n".join(errors[:100]));raise SystemExit(1)
if __name__=="__main__":main()
