#!/usr/bin/env python3
"""Build traceable R16 biome/structure inventories from the Terra config files.

This produces an inventory only. It never labels a biome or structure as accepted;
acceptance requires Terra/PNX runtime and in-world visual tests.
"""
from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

try:
    import yaml
except ImportError as exc:  # pragma: no cover
    raise SystemExit("PyYAML is required to build the R16 catalog: pip install pyyaml") from exc

ROOT = Path(__file__).resolve().parents[1]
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
NEW_BIOME_NOTES = {
    "FROSTFIRE_CALDERA": "Активная вулканическая кальдера: лавовые трещины, туфовые склоны, редкая обугленная растительность и кузнечные/драконьи ориентиры.",
    "GLASSWIND_BADLANDS": "Красные эродированные столбы и стратифицированные песчано-терракотовые склоны; сухая флора и караванные/оазисные сооружения.",
    "THUNDERROOT_WOODLAND": "Влажный лес с нависающими уступами, секвойными древостоями, мхом и древесными/учебными поселениями.",
    "MOONLIT_CYPRESS_MARSH": "Затопленная болотная низина с ивами, лилиями, корнями и павильонами на воде.",
    "AZURE_MIST_FEN": "Тёплый туманный фен с ячеистыми торфяными низинами, мангровыми деревьями, папоротниками и тростниковыми объектами.",
    "OBSIDIAN_CROWN_RANGE": "Крутая вулканическая горная гряда на базальтово-обсидиановой палитре с лавовыми разломами и редкими горными комплексами.",
    "SKYFALL_MEADOW": "Высокогорные луга на приподнятом рельефе, с парящими островами, кристаллами, звездными куполами и ветровыми арфами.",
    "WRAITHBONE_STEPPE": "Холодная сухая степь со слоистыми грунтами, ископаемыми образованиями, погребальными курганами и снежными ориентирами.",
    "GOLDEN_ASPEN_SANCTUM": "Континентальная террасированная роща с сезонной золотой листвой, осиной/берёзой и садами-святилищами.",
    "SAPPHIRE_TIDAL_REACH": "Эродированный влажный берег с приливными отмелями, морской травой и подводными храмовыми/портовыми объектами.",
    "GLOAMFATHOM_TRENCH": "Холодный океанический жёлоб с базальтовыми уступами, гидротермальными источниками и глубоководными руинами.",
    "EMBERGLASS_VENTS": "Тёплая глубоководная зона гидротермальных источников с базальтовыми шпилями и подводными инженерными сооружениями.",
    "SUNKEN_KELP_CATHEDRAL": "Подводные террасы и нависающие уступы с густыми зарослями ламинарии и затонувшей храмовой архитектурой.",
    "LUMEN_MYCOGLEN": "Подземная грибная экосистема с грибными дисками, споровыми цветами, крупными грибами и кристаллическими залами.",
    "ROOTWOUND_HOLLOW": "Подземная смоляно-корневая сеть с висячим мхом, подземными библиотеками и катакомбами.",
}


def load_yaml(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        return yaml.safe_load(handle)


def feature_structure_targets(data: dict) -> list[str]:
    raw = data.get("structures")
    if not isinstance(raw, dict):
        return []
    value = raw.get("structures")
    if isinstance(value, str):
        return [value]
    if isinstance(value, list):
        result: list[str] = []
        for item in value:
            if isinstance(item, str):
                result.append(item)
            elif isinstance(item, dict):
                result.extend(str(k) for k in item)
        return result
    if isinstance(value, dict):
        return [str(k) for k in value]
    return []


def palette_ids(data: dict) -> list[str]:
    result: list[str] = []
    values = data.get("palette", [])
    if not isinstance(values, list):
        return result
    for item in values:
        if isinstance(item, str) and not item.strip().startswith("<<"):
            # Palette references have an ID followed by ':'; BLOCK: values are literal blocks.
            key = item.split(":", 1)[0].strip()
            if key and not key.startswith("BLOCK"):
                result.append(key)
    return result


def main() -> None:
    yaml_files = sorted(ROOT.rglob("*.yml")) + sorted(ROOT.rglob("*.yaml"))
    parsed: dict[Path, object] = {path: load_yaml(path) for path in yaml_files}

    feature_configs = {
        str(data["id"]): (path, data)
        for path, data in parsed.items()
        if isinstance(data, dict) and data.get("type") == "FEATURE" and "features" in path.parts
        and data.get("id") is not None
    }
    biome_configs = {
        str(data["id"]): (path, data)
        for path, data in parsed.items()
        if isinstance(data, dict) and data.get("type") == "BIOME" and "biomes" in path.parts
        and "abstract" not in path.parts and data.get("id") is not None
    }

    feature_used_by: dict[str, set[str]] = defaultdict(set)
    biome_features: dict[str, dict[str, list[str]]] = {}
    for biome_id, (_, data) in biome_configs.items():
        stages = data.get("features", {}) or {}
        normalized: dict[str, list[str]] = {}
        if isinstance(stages, dict):
            for stage, names in stages.items():
                if isinstance(names, list):
                    normalized[str(stage)] = [str(name) for name in names]
                    for name in names:
                        feature_used_by[str(name)].add(biome_id)
        biome_features[biome_id] = normalized

    distribution_text = "\n".join(
        path.read_text(encoding="utf-8") for path in (ROOT / "biome-distribution").rglob("*.yml")
    )
    colors = load_yaml(ROOT / "biomes" / "colors.yml") or {}

    biome_inventory = []
    for biome_id, (path, data) in sorted(biome_configs.items()):
        biome_inventory.append({
            "id": biome_id,
            "category": "rare_fantasy" if biome_id in FANTASY_RARE_IDS else "regular_or_other",
            "status": "configured_unverified",
            "source": path.relative_to(ROOT).as_posix(),
            "vanilla_mapping": data.get("vanilla"),
            "extends": data.get("extends", []),
            "tags": data.get("tags", []),
            "palette_refs": palette_ids(data),
            "feature_stages": biome_features.get(biome_id, {}),
            "color_registered": biome_id in colors,
            "distribution_registered": biome_id in distribution_text,
            "iteration8_addition": biome_id in NEW_BIOME_NOTES,
            "design_note": NEW_BIOME_NOTES.get(biome_id),
            "climate": {
                "temperature": (data.get("attributes") or {}).get("terra:biome/temperature"),
                "downfall": (data.get("attributes") or {}).get("terra:biome/downfall"),
                "has_precipitation": (data.get("attributes") or {}).get("terra:biome/has_precipitation"),
                "fog_color": (data.get("attributes") or {}).get("minecraft:visual/fog_color"),
                "water_color": (data.get("attributes") or {}).get("terra:biome/water_color"),
                "sky_color": (data.get("attributes") or {}).get("minecraft:visual/sky_color"),
                "grass_color": (data.get("attributes") or {}).get("terra:biome/grass_color"),
                "foliage_color": (data.get("attributes") or {}).get("terra:biome/foliage_color"),
            },
        })

    structure_paths = sorted((ROOT / "structures" / "fantasy").glob("*.tesf"))
    feature_to_structures = {
        feature_id: feature_structure_targets(data)
        for feature_id, (_, data) in feature_configs.items()
    }
    structure_inventory = []
    for path in structure_paths:
        structure_id = path.stem
        linked_features = sorted(
            fid for fid, targets in feature_to_structures.items() if structure_id in targets
        )
        linked_biomes = sorted({
            biome_id
            for feature_id in linked_features
            for biome_id in feature_used_by.get(feature_id, set())
        })
        source = path.read_text(encoding="utf-8")
        linked_feature_profiles = []
        for feature_id in linked_features:
            feature_entry = feature_configs.get(feature_id)
            if feature_entry:
                feature_data = feature_entry[1]
                linked_feature_profiles.append({
                    "id": feature_id,
                    # Preserve the actual configured placement strategy; do not infer a spawn rate.
                    "distributor": feature_data.get("distributor"),
                    "locator": feature_data.get("locator"),
                    "structure_distribution": (feature_data.get("structures") or {}).get("distribution")
                    if isinstance(feature_data.get("structures"), dict) else None,
                })
        structure_inventory.append({
            "id": structure_id,
            "source": path.relative_to(ROOT).as_posix(),
            "bytes": path.stat().st_size,
            "block_calls": len(re.findall(r"\bblock\s*\(", source)),
            "getBlock_calls": len(re.findall(r"\bgetBlock\s*\(", source)),
            "check_calls": len(re.findall(r"\bcheck\s*\(", source)),
            "nested_structure_calls": len(re.findall(r"\bstructure\s*\(", source)),
            "conditional_count": len(re.findall(r"\bif\s*\(", source)),
            "loop_count": len(re.findall(r"\bfor\s*\(", source)),
            "linked_features": linked_features,
            "linked_feature_profiles": linked_feature_profiles,
            "biomes_using_linked_features": linked_biomes,
            "status": "configured_unverified",
        })

    payload = {
        "schema_version": 1,
        "generated_from": "Fantasy-R16 Terra configs",
        "acceptance_policy": "No item is accepted by inventory alone; runtime and visual validation are required.",
        "counts": {
            "configured_non_abstract_biomes": len(biome_inventory),
            "registered_rare_fantasy_biomes": sum(x["category"] == "rare_fantasy" for x in biome_inventory),
            "configured_fantasy_terrascript_assets": len(structure_inventory),
            "fully_accepted_biomes": 0,
            "fully_accepted_structures": 0,
        },
        "biomes": biome_inventory,
        "fantasy_structures": structure_inventory,
    }
    output = ROOT / "catalog" / "r16_catalog.json"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(payload["counts"], ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
