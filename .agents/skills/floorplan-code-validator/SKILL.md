---
name: floorplan-code-validator
description: >-
  Runs deterministic JSON Schema, Shapely geometry, furniture polygon overlap,
  door-swing and archway passage clearance, stair landing depth, cross-level
  load-path warnings, connectivity, area calculation, and strictly scoped
  regulatory rulepack validation on `.plan.json` files. Use whenever verifying,
  debugging, or auditing a floor plan layout or furniture collision before
  rendering or DXF export.
license: MIT
compatibility: >-
  Deterministic checks require Python 3.12+, shapely, and jsonschema via the
  `archi-ai` package (`archi-validate`) or MCP `archi.validate_plan`.
metadata:
  author: abed122285
  version: "1.0.0"
  category: architecture
  project: ARCHI_AI
  tiers: "basic,advanced,full"
---

# Floor Plan Code & Geometry Validator (`floorplan-code-validator`)

## Role and Scope
Executes the independent deterministic Python validation engine (`scripts/validate_plan.py`), interprets structured findings (`PASS`, `FAIL`, `WARNING`, `NOT_CHECKED`), guides self-correction loops, and prevents unverified claims of code compliance.

## Activation Conditions
- Any `.plan.json` file is newly created or edited.
- Before rendering final SVG previews or exporting DXF drawings.
- Auditing an existing floor plan for spatial collisions, disconnected rooms, or rulepack scope errors.

## Required Input
- Path to a `.plan.json` file conforming to `schemas/plan.schema.json`.
- Referenced rulepacks inside `plan.rulepacks[]` (paths resolvable relative to plan or repo root).

## Step-by-Step Workflow (Validate -> Fix -> Re-validate)
1. Execute the authoritative validator independently (do not rely on hooks alone):
   `uv run python scripts/validate_plan.py --input path/to/plan.plan.json`
2. Parse the JSON report from `stdout` and check exit code (`0` = no `FAIL`, `1` = `FAIL` findings, `2` = IO/parse error).
3. Read [status-semantics.md](references/status-semantics.md) to distinguish `GEOMETRY_VALID_WITH_UNCHECKED` from `VERIFIED_AGAINST_ACTIVE_RULES`.
4. For every `FAIL` finding, read [error-remediation-guide.md](references/error-remediation-guide.md), inspect `object_id`, `coordinates_mm`, `expected`, `actual`, and `remediation`, patch the `.plan.json`, and re-run step 1.
5. Render an SVG verification preview with violation markers:
   `uv run python scripts/render_svg.py --input path/to/plan.plan.json --output outputs/preview.svg`
6. Summarize exact metrics (`m²`), `FAIL`/`WARNING`/`NOT_CHECKED` counts, and specialist reviews still required.

## Hard Constraints
- Never bypass or suppress `FAIL` findings to force export.
- Never convert `NOT_CHECKED` (e.g., daylight simulation, RPA 2024 seismic review, unverified POS setbacks, unverified articles) into `PASS`.
- Never apply LPA rules to private villas without explicit applicability confirmation.
- Exit code `0` without `--require-no-unchecked` means geometry/active verified rules passed — NOT full statutory building-permit compliance.

## Soft Preferences
- Resolve `WARNING` items (e.g., overlapping door swings, privacy sightline warnings) where feasible without breaking hard constraints.
- Keep room circulation ratio balanced for residential comfort.

## Common Failure Cases (Gotchas)
- Assuming Shapely geometry validity proves daylight factor, thermal performance, or seismic safety.
- Treating a missing POS setback certificate as "0 mm setback allowed".
- Ignoring `door_swing_clearance` collisions caused by placing sofas/beds against hinged door edges.
- Relying on Antigravity workspace hooks as the sole validation gate (they can fail open).

## Validation Checklist
- [ ] `scripts/validate_plan.py` executed and JSON output inspected.
- [ ] Zero `FAIL` findings remain (or remaining errors explicitly reported).
- [ ] All `NOT_CHECKED` findings honestly disclosed in summary.
- [ ] Rulepack scoping table confirms no out-of-scope rules misapplied.
- [ ] SVG check sheet generated and inspected visually.

## Expected Output Format
Structured validation report JSON (`stdout`) plus a concise human-readable audit table listing: `overall_status`, `compliance_status`, net areas (`m²`), circulation ratio (`%`), rulepack scope summary, top `FAIL`/`WARNING` items with coordinates, and all `NOT_CHECKED` specialist items.

## Relevant References
- [Error Remediation Guide](references/error-remediation-guide.md) — load when resolving validator `FAIL` findings.
- [Status Semantics](references/status-semantics.md) — load when explaining `NOT_CHECKED` vs `PASS`.

## Evaluation Scenarios
See [evals/evals.json](evals/evals.json).

## Standalone Usage Tiers
- **Basic (Skills only):** Apply the review rubric and honest `PASS`/`FAIL`/`WARNING`/`NOT_CHECKED` semantics — never claim geometric or code verification without running deterministic code.
- **Advanced (Python CLI):** Run `uvx --from git+https://github.com/abed122285/Archi_ai.git archi-validate --input plan.json` (or `uv run python scripts/validate_plan.py` inside the repo).
- **Full Integration (MCP):** Call `archi.validate_plan` via `archi-mcp`.
