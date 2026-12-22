# R16 maintenance tools

Run from the config-pack root with Python 3 and PyYAML installed:

```bash
python tools/build_r16_catalog.py
python tools/validate_r16.py
python tools/audit_terrascript_performance.py
```

Outputs are written under `catalog/` and `reports/`.

`validate_r16.py` performs static YAML/reference/TerraScript-delimiter checks. It does not invoke Terra's runtime loader or compile TerraScript. `audit_terrascript_performance.py` provides source-level counters only; it is not a profiler and must not trigger blind `getBlock()` replacements. Full acceptance still requires Terra + target PNX adapter runtime generation, visual inspection, chunk-boundary/restart checks and target-hardware profiling.

## Underground liquid optimization audits
- `audit_liquid_distance_cache.py` — verifies one-time per-voxel distance-expression caching in four underground liquid TESF scripts.
