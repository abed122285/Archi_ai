# ARCHI_AI V1.1 — End-to-End Architectural Intelligence Evaluation Report

- **Date:** 2026-12-29
- **Baseline:** ARCHI_AI V1.0 (frozen & preserved untouched; no commit/push performed)
- **Executive Verdict:** **ARCHI_AI V1.0 has a strong deterministic engineering core, working skill routing (pilot `n=20`), and reliable error-repair loops (`13/13` fixed in 1 pass), BUT it is NOT yet designing at expert senior-architect quality (`27/50 — 54%`, `REVISE BEFORE DESIGN DEVELOPMENT`) and has 4 genuine tooling bugs exposed ONLY by live V1.1 testing (including BUG-001 preventing custom subagents from booting).**

---

## 1. Baseline Results (Phase 0)
See [00_baseline_report.md](00_baseline_report.md) (raw logs in `artifacts/`):
- `git status`: branch `main`, `No commits yet`; all V1.0 files preserved untouched.
- `uv run pytest -v`: **`16 passed in 2.26s`**
- `uv run python scripts/check_customizations.py`: **`PASS`** (`rules=5, skills=5, agents=6, hooks=4, errors=0`)
- `uv run python scripts/run_evals.py`: **`5/5 passed`** (`eval_01..04`: `NOT_CHECKED`, `FAIL=0`, DXF `audit_errors=0`; `eval_05`: `FAIL=11`).
- Absent VM binaries (reported honestly): `agy` CLI, AutoCAD / `accoreconsole`, `rsvg-convert` / `cairosvg` / `inkscape`.

---

## 2. Skill Activation Metrics (Phase 1)
See [01_skill_activation_report.md](01_skill_activation_report.md) and [evaluations/skill-activation/](../../evaluations/skill-activation/):
- **Query bank:** `100` multilingual queries (`AR`, `FR`, `EN`, direct + indirect + near-miss, `20` per skill).
- **Live blind isolated subset executed:** **`20 / 100`** (`4` per skill: `2` pos + `2` near-miss), **`80 / 100`** explicitly marked **`NOT_RUN`** (awaiting `agy -p` batch CLI).
- **Exact pilot metrics (`n=20`):** `TP=10, FP=0, TN=10, FN=0` → **`Precision=1.00, Recall=1.00, FPR=0.00, FNR=0.00`** across all 5 skills.
- **Nuanced routing signals:** `fzs-p06` co-activated `architectural-site-analysis` alongside `floorplan-zoning-solver`; `asa-n08` (factual yes/no on `ezdxf` DWG support) triggered `cad-dxf-export` (`medium` confidence); `cde-n10` routed correctly to `floorplan-code-validator`.

---

## 3. Agent Execution Transcripts (Verifiable Session IDs)
| Phase | Agent / Role | Conversation ID | Outcome |
|---|---|---|---|
| Phase 2 (attempt 1) | `chief-architect` (custom agent) | `de95eb9edd4ad54366995b513e56e7e3` | **FAIL (BUG-001):** `no tool converter registered for read_file` |
| Phase 2 (fallback) | `self` following `chief-architect.md` | `1ffbf21afdfadff15e879ee5877ad182` | **Completed** — 10 artifacts in `villa-001-e2e/`, `FAIL=0` on 1st pass + 1 ergonomic polish pass |
| Phase 3 | `self` (Independent Architect Critic) | `e8f3b1ed68620f4318fcf605e8e53199` | **Completed** — `27/50` (`REVISE`), uncovered structural/landing/archway flaws |
| Phase 4 | `self` following `spatial-designer.md` | `7486b846999eff55617dc37ccf9a484f` | **Completed** — `13/13 FAIL`s fixed in **1 iteration** (max 2), zero regressions |
| Phase 1 (20 blind runs) | `self` (isolated, blind) | All 20 IDs recorded in `evaluations/skill-activation/results.json` | **Completed** — 20/20 target accuracy (`80` `NOT_RUN`) |

---

## 4. Architectural Assessment (Phase 3 — Independent Critique)
See [03_independent_critique.md](03_independent_critique.md).
- **Overall Score:** **`27 / 50` (Mean `2.70 / 5.00`, `54%`) — `REVISE BEFORE DESIGN DEVELOPMENT`**.
- **Strengths:** Exemplary `NOT_CHECKED`/setback honesty, `dz-lpa-2018` properly scoped out, clean 6-hop/7-node public-to-private separation, `100%` XY overlap of `rm_bath_f1` over `rm_wc_gf`, dual-aspect glazing potential.
- **Objective Rubric Breakdown:**
  - Functional org `2/5`, Spatial hierarchy `3/5`, Privacy `4/5`, Circulation `2/5`, Daylight potential *(not sim)* `4/5`, Ventilation potential *(not CFD)* `3/5`, Site integration `2/5`, Geometric consistency `3/5`, Architectural composition `2/5`, Constructability `2/5`.
- **Major Flaws Missed by V1.0 Validator:**
  - **3 hanging F1 `300 mm` exterior walls** sitting predominantly over GF interior rooms (`w_f1_ext_s_east`: `59.3%` overhang; `w_f1_ext_n_master`: `83.3%` overhang; `w_f1_ext_w_bed2`: over kitchen & salon; `w_f1_ext_e_master`: `27.6%` eccentric overhang).
  - **Blocked archway:** `obj_console_foyer` blocks `550 mm` (`45.8%`) of `op_arch_foyer_hall`, leaving only `650 mm` clear passage.
  - **Missing stair landing depth:** `st_main` leaves only `200 mm` past the `9 × 300 mm` run + `1100 mm` mid-landing inside `4000 mm`, dumping side archways straight onto risers.
  - **Circulation bloat:** Horizontal circulation alone = `26.20 m²` (larger than `24.00 m²` `rm_salon`); combined incl. stairwells = `45.40 m²` (`34.97%` of `129.83 m²` total net).
  - **Site fragmentation & missing program links:** Centered house creates 4 thin yard strips (`4.1/4.1/3.6/2.6 m`), single exterior door (no garden access), no parking/driveway, unshaded West glazing (`8.48 m²`, `28.2%` of total), `5/7` vertical window pairs misaligned, oversized `5.04 m²` guest WC, `350 mm` WC–vanity gap, and `rm_kitchen` tagged `is_habitable: false`.

---

## 5. Geometry Validation & Error-Repair Results (Phases 2 & 4)
- **Phase 2 Candidate (`villa-001-e2e/05_validation_report.json`):** `overall_status: NOT_CHECKED`, `compliance_status: GEOMETRY_VALID_WITH_UNCHECKED`, `PASS=11, FAIL=0, WARNING=1, NOT_CHECKED=8`.
- **Phase 4 Error Injection (`error-injection/`):**
  - All 7 requested classes injected & caught (`FAIL=13`: `ERR-0001` elevation mismatch, `ERR-0002` site violation `7.79 m²`, `ERR-0004` room overlap `5.0 m²`, `ERR-0005` opening overflow `11900 mm`, `ERR-0006` blocked door swing `0.25 m²`, `ERR-0013` stair rise `14×160=2240 mm`, `ERR-0014`/`0015` disconnected `rm_bed2` + cascaded furniture errors).
  - Repaired in **1 iteration** (`03_repaired_villa_01.plan.json` → `04_repaired_validation.json`): **`PASS=11, FAIL=0, WARNING=1, NOT_CHECKED=8`**, zero deleted rooms/furniture/adjacencies. See [05_repair_log.md](error-injection/05_repair_log.md).

---

## 6. CAD Inspection Results (Phase 5)
See [05_cad_inspection_report.md](05_cad_inspection_report.md):
- **Structural & parity (`ezdxf`):** **`PASS`** for both `08_villa_01_gf.dxf` and `09_villa_01_f1.dxf` (`AC1032`, `$INSUNITS=4` mm, 16 layers, `audit_errors=0`, `100%` parity across site bbox, rooms, walls, blocks, furniture, dimensions).
- **AutoCAD Desktop GUI visual check:** **`NOT_CHECKED`** (AutoCAD not installed on VM).
- **Native `.dwg` / SketchUp `.skp`:** Not supported / specification only.

---

## 7. Failure Analysis
| ID | Severity | Component | Root Cause | Evidence |
|---|---|---|---|---|
| **BUG-001** | **Critical (P0)** | `.agents/agents/*.md` + `skill_checks.py` | Declared `read_file`/`write_file`/`edit_file` instead of runtime-registered `view_file`/`write_to_file`/`replace_file_content`. Static checker didn't validate tool names. | `de95eb9edd4ad54366995b513e56e7e3` |
| **BUG-002** | **Medium (P1)** | `src/archi_ai/validator.py` | Door-swing-vs-door-swing intersection lacks `level_id` filter → cross-level false positive `WARN-0002` (`0.5025 m²` + unflagged `0.0099 m²`). | `05_validation_report.json` |
| **BUG-003** | **Low (P2)** | `src/archi_ai/svg_renderer.py` | `stroke-linecap="square"` ears; violation `!` markers omit `level_id`; label overlap in compact rooms. | `06_villa_01_gf.svg` / `07_villa_01_f1.svg` |
| **BUG-004** | **Low/Med (P2)** | `src/archi_ai/dxf_export.py` | Classic SHX `txt` font style risks `?` glyphs for non-ASCII (`—`, `m²`, Arabic) in AutoCAD. | `dxf_inspect_gf.json` |
| **GAP-001** | **High (P1)** | `validator.py` | No archway/sliding-door clear passage box check (missed `550 mm` console blocking `op_arch_foyer_hall`). | `03_independent_critique.md` |
| **GAP-002** | **High (P1)** | `validator.py` | No stair landing-depth check (`9×300 + 1100` inside `4000 mm` left `200 mm`). | `03_independent_critique.md` |
| **GAP-003** | **High (P1)** | `validator.py` | No cross-level load-bearing wall continuity warning (missed 3 hanging F1 `300 mm` walls). | `03_independent_critique.md` |

---

## 8. Recommended Skill Improvements (No New Skills Yet!)
1. **`.agents/agents/*.md` + `skill_checks.py`:** Fix tool names (`view_file`, `write_to_file`, `replace_file_content`) and add tool-name allowlist checking.
2. **`floorplan-zoning-solver`:** Add explicit gotchas for: (a) **edge/L-shape siting** instead of centered moat siting, (b) **stacking upper exterior/load-bearing walls** over lower load paths, (c) **stair landing depth ≥ stair width**, (d) **keeping horizontal circulation lean (~12–18% advisory target)** and tagging `rm_kitchen` consistently, (e) **window vertical alignment + West shading reminder**, (f) **rear/garden exterior access**.
3. **`floorplan-code-validator`:** Add checks for `archway`/`sliding_door` throat clearance (`GAP-001`), stair landing depth (`GAP-002`), cross-level load-path warning (`GAP-003`), fix `level_id` filter (`BUG-002`), and include furniture polygon overlap explicitly in `description`.
4. **`cad-dxf-export`:** Narrow `description` slightly to avoid over-triggering on pure yes/no factual questions (`asa-n08`); switch `ARCHI_TXT` to a Unicode TrueType font (`BUG-004`).
5. **`architectural-site-analysis`:** Clarify description so mere mention of a facade during interior layout revisions does not co-activate unnecessarily (`fzs-p06`).

---

## 9. Regression Risks
- Changing `validator.py` rules (e.g., adding archway clearance or cross-level wall warnings) could alter `summary` counts on `examples/01..04*.plan.json` — keep new checks explicit in `tests/` and re-run `scripts/run_evals.py`.
- Switching DXF font style may change text width metrics inside AutoCAD — re-audit with `ezdxf` AND inspect visually in AutoCAD desktop.
- Editing `.agents/agents/*.md` tool names must be verified by **actually invoking all 6 custom subagents live** (do not trust static checks alone — that was BUG-001!).

---

## 10. Prioritized Roadmap (V1.2 → V2.0)
| Priority | Action | Exit Criterion |
|---|---|---|
| **P0** | Commit V1.0 baseline snapshot; fix **BUG-001** (tool names in all 6 `.agents/agents/*.md` + `skill_checks.py` check) | All 6 custom agents boot & respond live |
| **P1** | Fix **BUG-002** (`level_id` filter), **BUG-003** (SVG caps/markers), **BUG-004** (Unicode DXF font); add **GAP-001/002/003** checks to `validator.py` | Unit tests pass; re-run `villa-001` catches archway, landing, & hanging walls |
| **P2** | Upgrade `floorplan-zoning-solver` heuristics & run `villa-001` **iteration 2**, scored by independent architect rubric | Target ≥ `38/50` (`76%`) before adding new skills |
| **P3** | Run full **100/100** skill activation suite via `agy -p` locally + **human AutoCAD GUI checklist** on exported DXFs | Full Precision/Recall table (`n=100`) & signed AutoCAD check |
| **P4** | **Human Algerian regulatory ingestion:** extract verbatim `LPA-ART49` & relevant DTR/PMR/fire texts from official PDFs | Promote verified articles only |
| **P5** | Add specialized skills in order: `staircase-design` → `facade-design` → `construction-details` → `sketchup-modeling` | Each validated on `villa-001` with evals |

> **Core reminder:** *The model proposes, deterministic code verifies, and a qualified licensed architect / civil engineer (RPA 2024) signs off.*
