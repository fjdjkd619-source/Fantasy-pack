#!/usr/bin/env python3
"""Inventory likely BlockEntity block placements and fail on uninitialized R16 tranche assets."""
from __future__ import annotations
import argparse, json, re
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
RISK={
 "barrel","chest","trapped_chest","ender_chest","shulker_box","furnace","blast_furnace","smoker",
 "brewing_stand","hopper","dispenser","dropper","campfire","soul_campfire","beehive","bee_nest",
 "sign","hanging_sign","wall_sign","lectern","jukebox","banner","skull","player_head","spawner",
 "beacon","conduit","decorated_pot","chiseled_bookshelf","crafter","trial_spawner","vault"
}
STRICT={
 "fantasy_apothecary_hall","fantasy_archery_range","fantasy_bamboo_dojo","fantasy_bandit_den",
 "fantasy_basalt_furnace","fantasy_charcoal_kiln","fantasy_forge","fantasy_hunting_lodge",
 "fantasy_hunting_pit","fantasy_jousting_field","fantasy_leviathan_cage","fantasy_peat_cutting",
 "fantasy_timber_stockade","fantasy_dark_citadel","fantasy_dragon_roost",
 "fantasy_alpine_chapel","fantasy_castle_keep","fantasy_underground_crypt","fantasy_village"
}
def main():
 ap=argparse.ArgumentParser();ap.add_argument("--report",default="reports/r16-block-entity-risk-audit.json");args=ap.parse_args()
 rows=[];errors=[];totals=Counter()
 for path in sorted((ROOT/"structures"/"fantasy").glob("*.tesf")):
  source=path.read_text(encoding="utf-8")
  ids=Counter(re.findall(r'"minecraft:([a-z0-9_]+)(?:\[[^"]*\])?"',source))
  used={k:v for k,v in ids.items() if k in RISK}
  if not used: continue
  state_calls=len(re.findall(r"\bstate\s*\(",source));loot_calls=len(re.findall(r"\bloot\s*\(",source))
  row={"structure":path.stem,"block_entity_like_ids":dict(sorted(used.items())),"state_calls":state_calls,"loot_calls":loot_calls}
  rows.append(row)
  for k,v in used.items():totals[k]+=v
  if path.stem in STRICT:
   errors.append(f"{path.stem}: strict tranche contains uninitialized BlockEntity-like block IDs {dict(used)}")
 payload={"static_only":True,"strict_roots_checked":len(STRICT),"strict_roots_with_risky_ids":len(errors),
  "structures_with_block_entity_like_ids":len(rows),"block_id_totals":dict(sorted(totals.items())),
  "structures":rows,"errors":errors,
  "note":"This conservative inventory flags common inventory, text, spawner, and other BlockEntity-like blocks. It does not prove platform-specific BlockEntity behavior. The strict newly redesigned roots are expected to avoid these dependencies unless a dedicated state/loot implementation is audited."}
 out=ROOT/args.report;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(payload,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
 print(json.dumps({"strict_roots_checked":len(STRICT),"strict_roots_with_risky_ids":len(errors),
  "structures_with_block_entity_like_ids":len(rows),"block_id_totals":dict(sorted(totals.items())),
  "findings":[{"structure":x["structure"],"ids":x["block_entity_like_ids"],"state_calls":x["state_calls"],"loot_calls":x["loot_calls"]} for x in rows],"errors":len(errors),"report":str(out)},ensure_ascii=False,indent=2))
 if errors: print("\n".join(errors));raise SystemExit(1)
if __name__=="__main__":main()
