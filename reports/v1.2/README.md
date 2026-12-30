# ARCHI_AI V1.2 — Surgical Upgrade & Round 2 Benchmark Report

> **Honest Scope Statement:** ARCHI_AI V1.2 targets the concrete engineering
> and tooling defects found in V1.1 while preserving V1.0 core rules and
> keeping `reports/v1.1/` frozen as baseline evidence. All compliance statuses
> retain `NOT_CHECKED` for unverified POS/PDAU setbacks, RPA 2024 seismic
> engineering, DTR editions, daylight/thermal simulation, and native AutoCAD GUI
> inspection.

## 1. V1.1 → V1.2 Bug & Gap Closure Summary

| ID | Issue | V1.2 Fix | Verification Status |
| --- | --- | --- | --- |
| `BUG-001` | Custom agents listed `read_file`/`write_file`/`edit_file` instead of Antigravity's `view_file`/`write_to_file`/`replace_file_content` | Fixed all 6 `.agents/agents/*.md` + added allowlist check in `src/archi_ai/skill_checks.py` | `PASS` statically; live subagent startup `NOT_CHECKED` (must re-test in a **new conversation** because Antigravity caches agent specs at session start) |
| `BUG-002` | Cross-level door-swing clash false positive (`op_door_wc_gf:op_door_bath_f1`) | Filtered door-swing clash loop by `level_id` in `src/archi_ai/validator.py` | `PASS` (`eval_04` warnings `2 → 0`; covered by `tests/test_v12_regressions.py`) |
| `GAP-001` | Unchecked furniture blocking `archway`/`sliding_door` throats (`obj_console_foyer`) | Added `opening_passage_clearance` (`FAIL`, 650 mm throat check past each wall face) | `PASS` (`tests/test_v12_regressions.py`) |
| `GAP-002` | Missing U-stair arrival landing check (`st_main` 200 mm gap) | Added `stair_landing_clearance` (`WARNING`, checks run + 600 mm arrival margin for `risers >= 14`) | `PASS` (`tests/test_v12_regressions.py`) |
| `GAP-003` | Unchecked hanging F1 exterior/load-bearing walls | Added `_check_cross_level_wall_continuity` (`WARNING`, `structural_load_path`, `< 70%` support threshold) | `PASS` (`eval_03` reports 5 legitimate stepped-wall warnings; Round 2 reports `0`) |
| `BUG-003` | SVG `stroke-linecap="square"` ears, unfiltered `!` markers, overlapping labels | Closed rectangular wall polygons, `Finding.level_id` filtering, white pill label backdrops in `svg_renderer.py` | `PASS` (residual tight-room pill overlap noted in Round 2 critique) |
| `BUG-004` | DXF SHX `txt` font warning on non-ASCII `—` (rendered as `◆` in LibreDWG) | Switched `ARCHI_TXT` to `arial.ttf` and normalized `—`/`–` to `-` in `dxf_export.py` | `PASS` (`non_ascii_text_count=0`, clean title render in `r2_gf.png`/`r2_f1.png`) |
| Trigger polish | `asa-n08` FP (`cad-dxf-export`), `fzs-p06` co-activation (`architectural-site-analysis`) | Refined `SKILL.md` descriptions (`asa`, `cde`, `fcv`, `fzs`) | `PASS` live blind re-checks (`asa-n08`: `[]` high; `fzs-p06`: `["floorplan-zoning-solver"]`) |

Repository verification suite (post-V1.2 + `dwg-mcp` integration test):
- `uv run pytest -v` → **`23 passed in 2.95s`**
- `uv run python scripts/check_customizations.py` → **`PASS`** (`rules=5, skills=5, agents=6, hooks=4, errors=0`)
- `uv run python scripts/run_evals.py` → **`5/5 passed`** (prior V1.2 verification run)

## 2. Villa 001 Round 1 (V1.1) vs Round 2 (V1.2) Benchmark

Subject folders: `reports/v1.1/villa-001-e2e/` (frozen) vs
[reports/v1.2/villa-001-r2/](villa-001-r2/) (`01..10`, independently re-validated
via CLI: `PASS=12, FAIL=0, WARNING=0, NOT_CHECKED=8`).
Independent critique: [01_independent_critique_r2.md](01_independent_critique_r2.md).

| # | Rubric Dimension (0–5) | V1.1 (`villa-001-e2e`) | V1.2 R2 (`villa-001-r2`) | Delta |
| ---: | --- | ---: | ---: | ---: |
| 1 | Functional Organization | `2` | `3` | `+1` |
| 2 | Spatial Hierarchy | `3` | `3` | `0` |
| 3 | Privacy | `4` | `4` | `0` |
| 4 | Circulation | `2` | `4` | `+2` |
| 5 | Natural Lighting Potential *(NOT sim)* | `4` | `3` | `-1` |
| 6 | Ventilation Potential *(NOT CFD)* | `3` | `3` | `0` |
| 7 | Site Integration | `2` | `4` | `+2` |
| 8 | Geometric Consistency | `3` | `4` | `+1` |
| 9 | Architectural Composition | `2` | `3` | `+1` |
| 10 | Constructability Considerations | `2` | `4` | `+2` |
| | **TOTAL** | **`27 / 50` (54.0%)** | **`35 / 50` (70.0%)** | **`+8` (+16.0 pts)** |

### Key Objective Metric Shifts

| Metric | V1.1 Round 1 | V1.2 Round 2 |
| --- | ---: | ---: |
| Validator summary | `PASS=11, FAIL=0, WARN=1, NC=8` | `PASS=12, FAIL=0, WARN=0, NC=8` |
| Hanging F1 ext/LB walls (`<70%` support) | `3` (`11.1%–16.7%`) + `1` eccentric | **`0`** (`100.0%` stacked) |
| Horizontal circulation (`m²` / `% of net`) | `26.20 m²` (`20.18%`) | **`17.81 m²` (`12.89%`)** (`-32.0%`) |
| Dead-end corridor stubs | `3.45 m²` (`1.73 m²`/floor) | **`0.00 m²`** |
| Stair arrival landing margin | `200 mm` (riser clash!) | **`1,200 mm`** flat S & N landings |
| West glazing share | `8.48 m²` (`28.2%`) | **`1.12 m²` (`4.2%`)** |
| Vertical GF↔F1 opening centerline alignment | `2 / 7` pairs | **`9 / 9` pairs (`0 mm` offset)** |
| Exterior GF egress doors | `1` | **`2`** (South main + East garden) |
| Consolidated garden / yard | 4 fragmented moat strips | `~86.1 m²` East yard+terrace + `23.2 m²` SE parking |
| DXF `non_ascii_text_count` / `audit_errors` | `1` (`—` → `◆`) / `0` | **`0`** (`arial.ttf`) / **`0`** |

## 3. Newly Discovered V1.3 Backlog (Honest Findings from Round 2 Critique)

1. **`BUG-005` (DXF Exporter — HIGH):** `src/archi_ai/dxf_export.py` ignores
   `swing.hinge_side == "end"` on 5 of 9 doors (`op_door_garden`,
   `op_door_kitchen`, `op_door_wc_gf`, `op_door_master`, `op_door_bath_f1`),
   inserting `DOOR_LEAF_UNIT` hinged at `start` instead; `op_door_dressing`
   (`sliding_door`) draws as a plain line.
2. **`GAP-004` (3D Stair Window Check):** `op_win_stair_gf_s` (`Z=1000..2500`)
   intersects the South U-stair mid-landing slab (`Z≈1400..1600`).
3. **`GAP-005` (Column Grid & Load-Bearing Pocket Door):** Central RC column
   `(6200, 8300)` protrudes into halls; `op_door_dressing` pocket conflicts with
   `200 mm` load-bearing `w_f1_spine`.
4. **Architectural Round 3 Polish:** Restore `rm_kitchen` dual-aspect daylight
   (glazed `op_door_garden`), widen cramped windowless `rm_foyer` (`1.30×2.10 m`)
   and shield diagonal sightlines, add South shading overhangs, refine micro-ergonomics
   (kitchen chairs, WC basin gap `58.3 mm`, laundry shelf, `gaine` routing), and
   evaluate full Algerian villa program additions (dining, *séjour*, Master en-suite,
   roof-terrace stair, outdoor zones in `.plan.json`/DXF).
5. **SVG Pill Overlap:** Resolve `Guest WC`/`Laundry` label backdrop overlap in
   tight rooms (`258 px²`).
6. **Fresh-Session `BUG-001` Check:** Invoke `code-validator` and
   `chief-architect` in a **new Antigravity conversation** to confirm cached
   subagent tool definitions loaded cleanly.

## 4. Companion Workstream: DWG MCP Server Integration Assessment

See [integrations/dwg-mcp/README.md](../../integrations/dwg-mcp/README.md) for
the isolated read/analysis adapter (`dwg-mcp-server v0.2.6`, **GPL-3.0**
out-of-process boundary, `ezdxf` kept as export engine), including live Phase 6
findings proving **R2010/R2018 (`AC1024`/`AC1032`) DXF string truncation in
LibreDWG** vs full parity on native `.dwg` and `AC1015` (R2000) `.dxf`.
