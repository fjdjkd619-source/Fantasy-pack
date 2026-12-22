#!/usr/bin/env python3
"""Create a conservative per-file TerraScript hot-spot inventory.

This is a static prioritization aid, not a profiler. It deliberately does not
rewrite getBlock() calls or infer runtime cost from source counts.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path

from validate_r16 import sanitize_terrascript

ROOT = Path(__file__).resolve().parents[1]

def count(pattern: str, text: str) -> int:
    return len(re.findall(pattern, text))


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--report", default="reports/iteration11-terrascript-performance.json")
    args = parser.parse_args()
    rows = []
    totals = {"terrascript_files": 0, "files_with_getBlock": 0, "getBlock_calls": 0,
              "block_calls": 0, "check_calls": 0, "nested_structure_calls": 0}
    for path in sorted((ROOT / "structures").rglob("*.tesf")):
        raw = path.read_text(encoding="utf-8")
        code = sanitize_terrascript(raw)
        row = {
            "file": path.relative_to(ROOT).as_posix(),
            "bytes": path.stat().st_size,
            "block_calls": count(r"\bblock\s*\(", code),
            "getBlock_calls": count(r"\bgetBlock\s*\(", code),
            "check_calls": count(r"\bcheck\s*\(", code),
            "nested_structure_calls": count(r"\bstructure\s*\(", code),
            "if_count": count(r"\bif\s*\(", code),
            "for_count": count(r"\bfor\s*\(", code),
        }
        totals["terrascript_files"] += 1
        for key in ("block_calls", "getBlock_calls", "check_calls", "nested_structure_calls"):
            totals[key] += row[key]
        if row["getBlock_calls"]:
            totals["files_with_getBlock"] += 1
            rows.append(row)
    rows.sort(key=lambda r: (r["getBlock_calls"], r["bytes"]), reverse=True)
    report = {
        "static_only": True,
        "warning": "Counts are source-level indicators, not runtime profiling. Inspect each predicate before replacing getBlock() with check().",
        "totals": totals,
        "files_ranked_by_getBlock_calls": rows,
    }
    out = ROOT / args.report
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps(report, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"totals": totals, "top_10": rows[:10]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
