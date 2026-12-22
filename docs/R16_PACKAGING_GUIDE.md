# Fantasy R16 config-pack archive

The clean runtime archive is built by `tools/package_r16_config_pack.py` and published by `.github/workflows/r16-package-config-pack.yml`.

## Included in the ZIP

The archive has one top-level folder, `Fantasy-R16/`. Inside it, `pack.yml` is at the pack root, alongside:

- `meta.yml`
- `customization.yml`
- `biomes/`
- `biome-distribution/`
- `features/`
- `math/`
- `palettes/`
- `structures/`

Only runtime configuration file types are copied: YAML, TerraScript, and Sponge schematic resources.

## Excluded from the runtime ZIP

Development-only material remains in GitHub and is not copied into the pack: `docs/`, `reports/`, `tools/`, `catalog/`, `compat/`, and `.github/`, along with project status and audit documents.

## Download

1. Open the GitHub Actions tab in this repository.
2. Open the latest successful **R16 config pack release archive** workflow.
3. Download the `Fantasy-R16-config-pack` artifact.
4. Extract the downloaded Actions artifact ZIP. It contains `Fantasy-R16-config-pack.zip` and its `.sha256` checksum.
5. Extract `Fantasy-R16-config-pack.zip`. The resulting `Fantasy-R16/` folder is the Terra config-pack directory; do not move only its inner folders or put an extra directory between the pack folder and `pack.yml`.

## Important

A successful packaging workflow verifies archive layout and required roots. It does not certify Terra/PNX runtime compatibility, actual world generation, or visual acceptance. Those remain separate runtime checks.
