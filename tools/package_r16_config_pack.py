#!/usr/bin/env python3
"""Build a clean Terra config-pack ZIP from the R16 runtime configuration roots."""
from __future__ import annotations
import argparse, hashlib, json, zipfile
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
RUNTIME_ROOTS = (
    "biomes",
    "biome-distribution",
    "features",
    "math",
    "palettes",
    "structures",
)
ROOT_CONFIGS = ("pack.yml", "meta.yml", "customization.yml")
ALLOWED_SUFFIXES = {".yml", ".yaml", ".tesf", ".schem"}

def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--output", default="dist/Fantasy-R16-config-pack.zip")
    ap.add_argument("--pack-folder", default="Fantasy-R16")
    ap.add_argument("--source-revision", default="unknown")
    args = ap.parse_args()

    output = (ROOT / args.output).resolve()
    output.parent.mkdir(parents=True, exist_ok=True)
    pack_folder = args.pack_folder.strip("/")
    if not pack_folder or "/" in pack_folder or "\\" in pack_folder:
        raise SystemExit("--pack-folder must be a single directory name")

    missing = [name for name in ROOT_CONFIGS if not (ROOT / name).is_file()]
    missing += [name for name in RUNTIME_ROOTS if not (ROOT / name).is_dir()]
    if missing:
        raise SystemExit("Missing required Terra pack roots: " + ", ".join(missing))

    files = [ROOT / name for name in ROOT_CONFIGS]
    for folder in RUNTIME_ROOTS:
        files.extend(
            p for p in (ROOT / folder).rglob("*")
            if p.is_file() and p.suffix.lower() in ALLOWED_SUFFIXES
        )
    files = sorted(set(files), key=lambda p: p.relative_to(ROOT).as_posix())
    if not any(p.name == "default.yml" and p.parent.name == "presets" for p in files):
        raise SystemExit("Default biome distribution preset is missing")
    if not any(p.suffix.lower() == ".tesf" for p in files):
        raise SystemExit("No TerraScript structure resources were found")

    with zipfile.ZipFile(output, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        for path in files:
            rel = PurePosixPath(path.relative_to(ROOT).as_posix())
            archive.write(path, str(PurePosixPath(pack_folder) / rel))

    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    checksum_path = output.with_suffix(output.suffix + ".sha256")
    checksum_path.write_text(f"{digest}  {output.name}\n", encoding="utf-8")
    summary = {
        "archive": str(output.relative_to(ROOT)),
        "sha256": digest,
        "source_revision": args.source_revision,
        "pack_folder": pack_folder,
        "file_count": len(files),
        "by_extension": {
            suffix: sum(1 for p in files if p.suffix.lower() == suffix)
            for suffix in sorted({p.suffix.lower() for p in files})
        },
        "included_roots": list(ROOT_CONFIGS) + list(RUNTIME_ROOTS),
        "excluded_development_roots": ["docs", "reports", "tools", "catalog", "compat", ".github"],
    }
    print(json.dumps(summary, indent=2))
    print(f"SHA256 file: {checksum_path.relative_to(ROOT)}")

if __name__ == "__main__":
    main()
