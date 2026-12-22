#!/usr/bin/env python3
"""Static consistency checks for Fantasy R16.

This is not Terra's config loader or TerraScript compiler. Passing it proves only
that the checked static invariants hold; PNX runtime acceptance is separate.
"""
from __future__ import annotations

import argparse
import json
import re
from collections import Counter, defaultdict
from pathlib import Path

try:
    import yaml
except ImportError as exc:  # pragma: no cover
    raise SystemExit("PyYAML is required: pip install pyyaml") from exc

FANTASY_RARE_IDS = {
    "FANTASY_CRYSTAL_CAVES", "FANTASY_DEEPSLATE_ABYSS", "FANTASY_MOSS_GROTTO",
    "MESQUITE_RIFTS", "TIDAL_GROTTO_CLIFFS", "ANCIENT_HIGHLANDS_MEDITERRANEAN",
    "CRYSTAL_HIGHLANDS_MEDITERRANEAN", "FANTASY_CANYONLANDS", "ANCIENT_HIGHLANDS",
    "CRYSTAL_HIGHLANDS", "ENCHANTED_GROVE", "FANTASY_WHISPERING_PLAINS",
    "FANTASY_WHISPERING_VALLEYS", "ENCHANTED_GROVE_SUBTROPICAL", "BASALT_SMOKER_FIELD",
    "FROSTFIRE_CALDERA", "GLASSWIND_BADLANDS", "THUNDERROOT_WOODLAND",
    "MOONLIT_CYPRESS_MARSH", "AZURE_MIST_FEN", "OBSIDIAN_CROWN_RANGE",
    "SKYFALL_MEADOW", "WRAITHBONE_STEPPE", "GOLDEN_ASPEN_SANCTUM",
    "SAPPHIRE_TIDAL_REACH", "GLOAMFATHOM_TRENCH", "EMBERGLASS_VENTS",
    "SUNKEN_KELP_CATHEDRAL", "LUMEN_MYCOGLEN", "ROOTWOUND_HOLLOW",
}
REQUIRED_ADDONS = {
    "config-feature", "config-locators", "config-distributors",
    "structure-terrascript-loader", "structure-sponge-loader",
    "language-yaml", "generation-stage-feature",
}


def read_yaml(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def extract_targets(data: dict) -> list[str]:
    raw = data.get("structures")
    if not isinstance(raw, dict):
        return []
    value = raw.get("structures")
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        out: list[str] = []
        for item in value:
            if isinstance(item, str):
                out.append(item)
            elif isinstance(item, dict):
                out.extend(str(key) for key in item)
        return out
    if isinstance(value, dict):
        return [str(key) for key in value]
    return []


def palette_refs(data: dict) -> list[str]:
    values = data.get("palette", [])
    if not isinstance(values, list):
        return []
    out: list[str] = []
    for item in values:
        if isinstance(item, str) and not item.lstrip().startswith("<<"):
            key = item.split(":", 1)[0].strip()
            if key and key != "BLOCK":
                out.append(key)
    return out


def sanitize_terrascript(source: str) -> str:
    """Blank out comments/strings but preserve delimiters outside them."""
    out = list(source)
    i = 0
    state = "normal"
    quote = ""
    while i < len(source):
        ch = source[i]
        nxt = source[i + 1] if i + 1 < len(source) else ""
        if state == "normal":
            if ch == '"' or ch == "'":
                state, quote = "string", ch
                out[i] = " "
            elif ch == "/" and nxt == "/":
                state = "line_comment"
                out[i] = out[i + 1] = " "
                i += 1
            elif ch == "/" and nxt == "*":
                state = "block_comment"
                out[i] = out[i + 1] = " "
                i += 1
        elif state == "string":
            out[i] = " "
            if ch == "\\" and i + 1 < len(source):
                out[i + 1] = " "
                i += 1
            elif ch == quote:
                state, quote = "normal", ""
        elif state == "line_comment":
            if ch == "\n":
                state = "normal"
            else:
                out[i] = " "
        elif state == "block_comment":
            out[i] = " "
            if ch == "*" and nxt == "/":
                out[i + 1] = " "
                state = "normal"
                i += 1
        i += 1
    return "".join(out)


def delimiter_errors(source: str) -> list[str]:
    clean = sanitize_terrascript(source)
    pairs = {")": "(", "}": "{", "]": "["}
    stack: list[tuple[str, int]] = []
    problems: list[str] = []
    for pos, ch in enumerate(clean):
        if ch in "({[":
            stack.append((ch, pos))
        elif ch in ")}]":
            if not stack or stack[-1][0] != pairs[ch]:
                line = clean.count("\n", 0, pos) + 1
                problems.append(f"unexpected {ch} at line {line}")
            else:
                stack.pop()
    for ch, pos in stack:
        line = clean.count("\n", 0, pos) + 1
        problems.append(f"unclosed {ch} from line {line}")
    return problems


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--root", type=Path, default=Path(__file__).resolve().parents[1])
    parser.add_argument("--report", type=Path, default=None)
    args = parser.parse_args()
    root = args.root.resolve()

    errors: list[str] = []
    warnings: list[str] = []
    yaml_files = sorted(list(root.rglob("*.yml")) + list(root.rglob("*.yaml")))
    parsed: dict[Path, object] = {}
    yaml_errors = []
    for path in yaml_files:
        try:
            parsed[path] = read_yaml(path)
        except Exception as exc:
            yaml_errors.append({"file": path.relative_to(root).as_posix(), "error": str(exc)})
    if yaml_errors:
        errors.extend(f"YAML parse error: {e['file']}: {e['error']}" for e in yaml_errors)

    features = {
        str(data["id"]): (path, data)
        for path, data in parsed.items()
        if isinstance(data, dict) and data.get("type") == "FEATURE" and "features" in path.parts
        and data.get("id") is not None
    }
    biomes = {
        str(data["id"]): (path, data)
        for path, data in parsed.items()
        if isinstance(data, dict) and data.get("type") == "BIOME" and "biomes" in path.parts
        and "abstract" not in path.parts and data.get("id") is not None
    }
    palettes = {
        str(data["id"]): path
        for path, data in parsed.items()
        if isinstance(data, dict) and data.get("type") == "PALETTE" and data.get("id") is not None
    }
    typed_ids: dict[str, Counter] = defaultdict(Counter)
    for data in parsed.values():
        if isinstance(data, dict) and data.get("type") and data.get("id") is not None:
            typed_ids[str(data["type"])][str(data["id"])] += 1
    duplicate_ids = {
        kind: {identifier: count for identifier, count in counts.items() if count > 1}
        for kind, counts in typed_ids.items()
    }
    duplicate_ids = {k: v for k, v in duplicate_ids.items() if v}
    for kind, duplicates in duplicate_ids.items():
        errors.append(f"Duplicate IDs within type {kind}: {', '.join(duplicates)}")

    known_structure_ids = {
        path.stem for path in (root / "structures").rglob("*.tesf")
    } | {
        path.stem for path in (root / "structures").rglob("*.schem")
    }
    for path, data in parsed.items():
        if "structures" in path.parts and isinstance(data, dict) and data.get("id") is not None:
            known_structure_ids.add(str(data["id"]))

    # Biome feature references and per-biome palette refs.
    missing_feature_refs = []
    missing_palette_refs = []
    for biome_id, (path, data) in biomes.items():
        for stage, names in (data.get("features", {}) or {}).items() if isinstance(data.get("features", {}), dict) else []:
            if isinstance(names, list):
                for name in names:
                    if str(name) not in features:
                        missing_feature_refs.append((biome_id, str(stage), str(name), path))
        for palette_id in palette_refs(data):
            if palette_id not in palettes:
                missing_palette_refs.append((biome_id, palette_id, path))
    for biome_id, stage, name, path in missing_feature_refs:
        errors.append(f"Biome {biome_id} references missing feature {name} ({stage}) at {path.relative_to(root)}")
    for biome_id, name, path in missing_palette_refs:
        errors.append(f"Biome {biome_id} references missing palette {name} at {path.relative_to(root)}")

    # Feature -> structure references.
    missing_structure_refs = []
    for feature_id, (path, data) in features.items():
        for target in extract_targets(data):
            if target.startswith("BLOCK:") or target in {"AIR", "BLANK"}:
                continue
            if target not in known_structure_ids:
                missing_structure_refs.append((feature_id, target, path))
    for feature_id, target, path in missing_structure_refs:
        errors.append(f"Feature {feature_id} references missing structure {target} at {path.relative_to(root)}")

    # All rare-fantasy IDs must have actual biome configs and be part of the distribution config.
    missing_rare_configs = sorted(FANTASY_RARE_IDS - set(biomes))
    for biome_id in missing_rare_configs:
        errors.append(f"Rare-fantasy catalog ID has no BIOME config: {biome_id}")
    distribution_text = "\n".join(
        path.read_text(encoding="utf-8") for path in (root / "biome-distribution").rglob("*.yml")
    )
    missing_rare_distribution = sorted(bid for bid in FANTASY_RARE_IDS if bid in biomes and bid not in distribution_text)
    for biome_id in missing_rare_distribution:
        errors.append(f"Rare-fantasy biome is not referenced by any distribution config: {biome_id}")

    # Validate that all biomes with explicit color references have a matching colors.yml key.
    color_path = root / "biomes" / "colors.yml"
    colors = read_yaml(color_path) or {}
    missing_colors = []
    for biome_id, (path, data) in biomes.items():
        value = data.get("color")
        if isinstance(value, str) and value.startswith("$biomes/colors.yml:"):
            key = value.split(":", 1)[1]
            if key not in colors:
                missing_colors.append((biome_id, key, path))
    for biome_id, key, path in missing_colors:
        errors.append(f"Biome {biome_id} color key {key} missing in colors.yml ({path.relative_to(root)})")

    # Check manifest's core addons.
    pack = read_yaml(root / "pack.yml") or {}
    addon_names = set((pack.get("addons") or {}).keys())
    missing_addons = sorted(REQUIRED_ADDONS - addon_names)
    for addon in missing_addons:
        errors.append(f"pack.yml missing required addon: {addon}")

    # TerraScript delimiter scan and nested structure() targets.
    tesf_files = sorted((root / "structures").rglob("*.tesf"))
    tesf_delimiter_errors = []
    nested_structure_refs = []
    repeated_block_loops = []
    block_calls = 0
    script_getblock_calls = 0
    literal_block_ids = Counter()
    for path in tesf_files:
        source = path.read_text(encoding="utf-8")
        for problem in delimiter_errors(source):
            tesf_delimiter_errors.append((path, problem))
        block_calls += len(re.findall(r"\bblock\s*\(", sanitize_terrascript(source)))
        script_getblock_calls += len(re.findall(r"\bgetBlock\s*\(", sanitize_terrascript(source)))
        for match in re.finditer(r'\bblock\s*\(\s*[^,]+,\s*[^,]+,\s*[^,]+,\s*("(?:\\.|[^"\\])*")', source):
            try:
                literal = json.loads(match.group(1))
            except Exception:
                literal = match.group(1).strip('"')
            literal_block_ids[literal] += 1
        for match in re.finditer(r'\bstructure\s*\(\s*[^,]+,\s*[^,]+,\s*[^,]+,\s*("(?:\\.|[^"\\])*")', source):
            try:
                target = json.loads(match.group(1))
            except Exception:
                target = match.group(1).strip('"')
            nested_structure_refs.append((path, target))
        seen: set[str] = set()
        for line_num, line in enumerate(source.splitlines(), start=1):
            stripped = line.strip()
            if stripped.startswith("for (num ") and "block(" in stripped:
                if stripped in seen:
                    repeated_block_loops.append((path, line_num))
                seen.add(stripped)
    for path, problem in tesf_delimiter_errors:
        errors.append(f"TerraScript delimiter issue in {path.relative_to(root)}: {problem}")
    missing_nested_refs = [(p, target) for p, target in nested_structure_refs if target not in known_structure_ids]
    for path, target in missing_nested_refs:
        errors.append(f"Nested TerraScript structure() target missing: {target} in {path.relative_to(root)}")
    if repeated_block_loops:
        warnings.append(f"Identical top-level block-placement loops remain in {len(repeated_block_loops)} locations; review manually.")
    if script_getblock_calls:
        warnings.append(f"TerraScript getBlock() calls found: {script_getblock_calls}; official docs recommend check() where possible.")

    unreferenced_features = sorted(set(features) - {
        str(name)
        for _, data in biomes.values()
        for names in (data.get("features", {}) or {}).values()
        if isinstance(names, list)
        for name in names
    })

    result = {
        "root": ".",
        "static_only": True,
        "note": "This report does not run Terra's config loader, compile TerraScript, validate the PNX block registry, generate chunks, or visually inspect structures.",
        "counts": {
            "yaml_files": len(yaml_files),
            "yaml_parsed": len(parsed),
            "yaml_parse_errors": len(yaml_errors),
            "configured_non_abstract_biomes": len(biomes),
            "catalogued_rare_fantasy_biomes": len(FANTASY_RARE_IDS),
            "feature_configs": len(features),
            "registered_structure_resources": len(known_structure_ids),
            "terrascript_files": len(tesf_files),
            "fantasy_terrascript_files": len(list((root / "structures" / "fantasy").glob("*.tesf"))),
            "terrascript_block_calls": block_calls,
            "terrascript_literal_block_ids": len(literal_block_ids),
            "terrascript_getBlock_calls": script_getblock_calls,
            "nested_structure_calls": len(nested_structure_refs),
            "fully_accepted_biomes": 0,
            "fully_accepted_structures": 0,
        },
        "checks": {
            "duplicate_ids_by_type": duplicate_ids,
            "missing_biome_feature_refs": len(missing_feature_refs),
            "missing_biome_palette_refs": len(missing_palette_refs),
            "missing_feature_structure_refs": len(missing_structure_refs),
            "missing_rare_biome_configs": missing_rare_configs,
            "rare_biomes_missing_distribution": missing_rare_distribution,
            "missing_biome_color_keys": len(missing_colors),
            "missing_required_addons": missing_addons,
            "terrascript_delimiter_errors": len(tesf_delimiter_errors),
            "missing_nested_structure_refs": len(missing_nested_refs),
            "unreferenced_feature_configs": unreferenced_features,
        },
        "errors": errors,
        "warnings": warnings,
    }
    report_path = args.report or (root / "reports" / "iteration8-static-validation.json")
    report_path.parent.mkdir(parents=True, exist_ok=True)
    report_path.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    print(json.dumps(result["counts"], ensure_ascii=False, indent=2))
    print(json.dumps(result["checks"], ensure_ascii=False, indent=2))
    print(f"HARD ERRORS: {len(errors)} | WARNINGS: {len(warnings)} | REPORT: {report_path}")
    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors[:80]:
        print(f"ERROR: {error}")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
