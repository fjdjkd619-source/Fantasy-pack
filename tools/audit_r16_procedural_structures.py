#!/usr/bin/env python3
"""Static semantic/performance audit for the two formerly procedural candidates."""
from __future__ import annotations
import argparse, json, re
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
LOOP=re.compile(r"for \(num ([xyz]) = (-?\d+); \1 <= (-?\d+); \1 = \1 \+ 1\) \{")
BLOCK=re.compile(r'block\(([^,]+),\s*([^,]+),\s*([^,]+),\s*"(minecraft:[^"]+)",\s*true\);')

def audit_dark(path):
    errors=[]; coordinates=set(); materials=Counter(); writes=0; loop_statements=0; loop_headers=0
    mins=[10**9]*3; maxs=[-10**9]*3
    for line_no,line in enumerate(path.read_text(encoding="utf-8").splitlines(),1):
        if not line.strip() or line.lstrip().startswith("//"): continue
        block=BLOCK.search(line)
        if not block:
            errors.append(f"dark_citadel:{line_no}: unrecognized statement"); continue
        ranges={}
        for m in LOOP.finditer(line):
            ranges[m.group(1)]=(int(m.group(2)),int(m.group(3)))
        loop_statements+=1;loop_headers+=len(ranges)
        args=[x.strip() for x in block.groups()[:3]]
        if any(a not in ranges and not re.fullmatch(r"-?\d+",a) for a in args):
            errors.append(f"dark_citadel:{line_no}: unsupported coordinate expression {args}");continue
        variables=list(ranges)
        def walk(index,values):
            nonlocal writes
            if index==len(variables):
                xyz=tuple(int(values[a]) if a in values else int(args[i]) for i,a in enumerate(("x","y","z")))
                key=xyz
                if key in coordinates: errors.append(f"dark_citadel:{line_no}: duplicate final write at {key}")
                coordinates.add(key);writes+=1;materials[block.group(4)]+=1
                for i,v in enumerate(xyz): mins[i]=min(mins[i],v);maxs[i]=max(maxs[i],v)
                return
            var=variables[index];lo,hi=ranges[var]
            for value in range(lo,hi+1):
                values[var]=value;walk(index+1,values)
        walk(0,{})
    if writes!=132935: errors.append(f"dark_citadel: expected 132935 unique placements, found {writes}")
    if loop_statements!=810: errors.append(f"dark_citadel: expected 810 normalized cuboids, found {loop_statements}")
    return {"cuboid_statements":loop_statements,"loop_headers":loop_headers,"block_placements":writes,
            "unique_coordinates":len(coordinates),"duplicate_writes":writes-len(coordinates),
            "unique_materials":len(materials),"material_counts":dict(sorted(materials.items())),
            "bounds":{"x":[mins[0],maxs[0]],"y":[mins[1],maxs[1]],"z":[mins[2],maxs[2]]},
            "errors":errors}

def audit_dragon(path):
    source=path.read_text(encoding="utf-8")
    required='for (num y=-4; y<=h; y=y+1) { if(y<=46) {'
    old='for (num y=-4; y<=46; y=y+1) { if(y<=h) {'
    errors=[]
    if required not in source: errors.append("dragon_roost: computed-height vertical loop or 46-block cap is missing")
    if old in source: errors.append("dragon_roost: old fixed 51-step vertical scan remains")
    loop_headers=len(re.findall(r"for\s*\(num\s+",source))
    fixed_bone_statements=len(re.findall(r'block\(x,y,z,"minecraft:bone_block",true\);',source))
    return {"loop_headers":loop_headers,"bone_block_loop_statements":fixed_bone_statements,
            "computed_height_loop":required in source,"fixed_scan_removed":old not in source,
            "errors":errors}

def main():
    ap=argparse.ArgumentParser();ap.add_argument("--report",default="reports/r16-procedural-structure-audit.json");args=ap.parse_args()
    dark=audit_dark(ROOT/"structures/fantasy/fantasy_dark_citadel.tesf")
    dragon=audit_dragon(ROOT/"structures/fantasy/fantasy_dragon_roost.tesf")
    errors=dark["errors"]+dragon["errors"]
    payload={"static_only":True,"dark_citadel":dark,"dragon_roost":dragon,"errors":errors,
      "note":"Dark Citadel normalization reconstructs a deterministic final voxel map from constant loops and verifies that the rewritten cuboids place each final coordinate exactly once. Dragon Roost's dynamic height loop skips empty vertical iterations above the computed surface while preserving the original upper cap. Neither check compiles TerraScript or benchmarks Terra/PNX runtime."}
    out=ROOT/args.report;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    print(json.dumps({"dark_citadel":{"cuboids":dark["cuboid_statements"],"placements":dark["block_placements"],"duplicates":dark["duplicate_writes"]},
      "dragon_roost":{"loop_headers":dragon["loop_headers"],"computed_height_loop":dragon["computed_height_loop"]},
      "errors":len(errors),"report":str(out)},ensure_ascii=False,indent=2))
    if errors: print("\n".join(errors[:100]));raise SystemExit(1)
if __name__=="__main__":main()
