# Deterministic Validation Engine

Implemented in `src/archi_ai/validator.py` using `jsonschema` (Draft 2020-12) and `shapely`. Run independently with:

```bash
uv run python scripts/validate_plan.py --input path/to/layout.plan.json
```

Exit codes: `0` (no `FAIL` findings), `1` (`FAIL` found, or `NOT_CHECKED` present with `--require-no-unchecked`), `2` (missing file / JSON parse error).

## Validation Statuses
- `PASS`: Deterministic check passed against verified inputs.
- `FAIL`: Hard schema, geometric, topological, or verified applicable mandatory rule violation.
- `WARNING`: Soft preference clash or door-swing-vs-door-swing overlap needing architectural judgment.
- `NOT_CHECKED`: Could not be verified deterministically (missing POS setbacks, unverified primary source article, daylight/thermal simulation, RPA 2024 structural analysis). Never treated as `PASS`.

## Finding Schema
Every finding outputs JSON on `stdout` containing `error_id`, `severity`, `check_name`, `object_id`, `coordinates_mm`, `expected`, `actual`, `source_rule`, and `remediation`.

## Checks Implemented
1. Schema validity (`Draft202012Validator`)
2. Globally unique entity IDs
3. Polygon validity, closed rings, integer coords, self-intersection detection
4. Level & elevation consistency (`floor_to_floor == clear_height + slab`, ascending Z)
5. Site boundary & optional verified buildable-envelope containment
6. Room overlap per level (tolerance `1000 mm²` = `0.001 m²`)
7. Wall geometry consistency
8. Opening-to-wall host bounds, vertical bounds, and non-overlap
9. Door swing clearance against furniture and other doors
10. Furniture containment inside assigned room & pairwise overlap
11. Stair rise vs level elevation delta
12. BFS circulation connectivity from exterior entry + hard/soft adjacency rules
13. Program completeness (`program.required_rooms`)
14. Net area calculations (`m²`) & circulation ratio (`%`)
15. Strictly scoped rulepack checks (`dz-lpa-2018` skipped on `private_villa`)
16. Explicit `NOT_CHECKED` markers for daylight simulation and structural/seismic engineering

*Note on Shapely scope:* Shapely validates 2D geometry operations only; it does not certify daylight factor, thermal comfort, fire evacuation, or building-code compliance.
