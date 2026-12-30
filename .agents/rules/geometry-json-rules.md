---
trigger: glob
globs: "**/*.plan.json, schemas/*.json"
description: "Schema and geometric semantics rules for ARCHI_AI intermediate plan JSON files."
---

# Geometry JSON Rules

- Conform strictly to `schemas/plan.schema.json`.
- Store all linear coordinates, lengths, thicknesses, heights, and offsets as **integers in millimeters** (no floats for geometry coordinates).
- Keep entity IDs globally unique and stable (snake_case or kebab-case, e.g. `lvl_gf`, `rm_living`, `wall_ext_n`, `door_main_01`, `furn_sofa_01`).
- Keep **rooms** (net interior usable polygons), **walls** (centerline segments + `thickness_mm`), **openings** (hosted by `wall_id` + `offset_from_start_mm`), and **objects** (furniture/fixtures) in separate collections — never flatten doors/windows into `objects`.
- Record `rulepacks` explicitly with `applicability_confirmed` set to `false` unless confirmed for the project's typology and jurisdiction.
- After editing any `*.plan.json`, run `uv run python scripts/validate_plan.py --input <file>`.
