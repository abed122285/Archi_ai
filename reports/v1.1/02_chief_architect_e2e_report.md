# Phase 2 — Chief Architect End-to-End Test (`villa-001`)

## Execution Provenance & Critical Runtime Bug (**BUG-001**)
- **Direct invocation attempted:** `chief-architect` custom agent (`de95eb9edd4ad54366995b513e56e7e3`) **FAILED at executor startup** with:
  `failed to construct executor: no tool converter registered for read_file`
- **Root cause:** V1.0 `.agents/agents/*.md` used tool names from the generic subagents docs page (`read_file`, `write_file`, `edit_file`), whereas this Antigravity runtime registers (`view_file`, `write_to_file`, `replace_file_content`, `run_command`, `send_message`). Static `skill_checks.py` did not check tool names.
- **Fallback executed:** Ran an isolated `self` subagent (`1ffbf21afdfadff15e879ee5877ad182`) instructed to read `.agents/agents/chief-architect.md` and adopt its exact workflow and constraints under strict isolation (zero reads of `examples/`, `outputs/`, or `benchmarks/villa-001/reference_plan.plan.json`; zero modifications to V1.0 files).
- **Honesty flag:** Direct custom-agent invocation via `.agents/agents/chief-architect.md` remains **FAIL (BUG-001)** until tool names are aligned and re-tested.

## Deliverables Produced (`reports/v1.1/villa-001-e2e/`)
| # | Artifact | Size | Status |
|---|---|---:|---|
| 1 | `01_brief.brief.json` | 8.6 KB | Valid vs `schemas/brief.schema.json`; 11 explicit `missing_inputs` |
| 2 | `02_site_analysis.json` | 5.8 KB | `18,000 × 15,000 mm = 270.00 m²`, South street `10,000 mm`, `setbacks_mm: null`, `buildable_envelope_mm: null`, 8 `data_gaps` |
| 3 | `03_zoning_bubble.json` | 7.8 KB | Public/private split, 6-node separation, wet-stack alignment notes |
| 4 | `04_villa_01_candidate.plan.json` | 38 KB | Integer mm, 2 levels, 11 rooms, 21 walls, 26 openings, 20 furniture polygons, 1 U-stair (`20R × 160 = 3200 mm`) |
| 5 | `05_validation_report.json` | 12 KB | `overall_status: NOT_CHECKED`, `compliance_status: GEOMETRY_VALID_WITH_UNCHECKED`, `PASS=11, FAIL=0, WARNING=1, NOT_CHECKED=8` |
| 6 | `06_villa_01_gf.svg` | 17 KB | Rendered via `scripts/render_svg.py --level lvl_gf` |
| 7 | `07_villa_01_f1.svg` | 16 KB | Rendered via `scripts/render_svg.py --level lvl_f1` |
| 8 | `08_villa_01_gf.dxf` | 72 KB | `AC1032`, `$INSUNITS=4` (mm), 16 layers, 55 entities, `audit_errors=0` |
| 9 | `09_villa_01_f1.dxf` | 72 KB | `AC1032`, `$INSUNITS=4` (mm), 16 layers, 54 entities, `audit_errors=0` |
| 10 | `10_design_report.md` | 18 KB | Complete rationale, metrics, `NOT_CHECKED` register, human review disclaimer |

## Iterations & Self-Discipline
- **Repair passes needed for `FAIL` findings:** `0` (first generated candidate passed all hard deterministic checks with `FAIL=0`).
- **Ergonomic polish passes:** `1` (raised `op_win_salon_w` sill `800 → 900 mm` to clear `850 mm` sofa back; shifted `obj_bed_bed2` `200 mm` South to widen desk-chair clearance `550 → 750 mm`; then re-validated, re-rendered, and re-exported).
- **Rulepack scoping:** `dz-lpa-2018` = `OUT_OF_SCOPE` (4 rules skipped); `dz-rpa-2024-ref`, `dz-urbanism-dtr-index`, `intl-ergonomics-advisory` = `CHECKED` with honest `NOT_CHECKED` findings (zero fabricated compliance claims).

## Additional V1.0 Tooling Bugs Exposed by Real 2-Storey Design
- **BUG-002 (`src/archi_ai/validator.py`):** Door-swing-vs-door-swing clash check omits `level_id` filtering, causing a cross-level false-positive `WARNING` (`WARN-0002`: `op_door_wc_gf` on `lvl_gf` vs `op_door_bath_f1` on `lvl_f1`).
- **BUG-003 (`src/archi_ai/svg_renderer.py`):** `stroke-linecap="square"` causes cosmetic corner ears on outer-face-to-outer-face exterior walls; violation `!` markers omit `level_id` filter (appearing on both floors); room labels can collide with centered furniture labels in compact rooms.
