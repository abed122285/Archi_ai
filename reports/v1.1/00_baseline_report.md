# Phase 0 — V1.0 Baseline Protection Report

- **Date:** 2026-12-29
- **Repository:** `/home/antigravity/abed122285/Archi_ai`
- **Git state:** Branch `main`, `No commits yet` (entire V1.0 scaffold is currently untracked in working tree — preserved untouched during V1.1 evaluation; no commit or push executed).
- **Available external CAD/runtime binaries on VM:**
  - `agy` CLI: **NOT_INSTALLED**
  - AutoCAD / `accoreconsole`: **NOT_INSTALLED**
  - SVG rasterizers (`rsvg-convert`, `cairosvg`, `inkscape`): **NOT_INSTALLED**
  - Antigravity live subagents (`chief-architect`, `program-analyst`, `site-analyst`, `spatial-designer`, `code-validator`, `cad-drafter`) and all 5 workspace skills: **ACTIVE and discoverable in this session**.

## Baseline Verification Results (Raw Logs in `reports/v1.1/artifacts/`)
| Check | Command | Result | Evidence File |
|---|---|---|---|
| Unit tests | `uv run pytest -v` | **`16 passed in 2.26s`** | `artifacts/baseline_pytest.txt` |
| Customizations | `uv run python scripts/check_customizations.py` | **`PASS`** (`rules=5, skills=5, agents=6, hooks=4, errors=0`) | `artifacts/baseline_customizations.json` |
| Core eval suite | `uv run python scripts/run_evals.py` | **`5/5 passed`** (`eval_01..04`: `NOT_CHECKED`, `FAIL=0`, DXF `audit_errors=0`; `eval_05`: `FAIL=11`) | `artifacts/baseline_evals.json` |

## Uncommitted Files Preserved Untouched
`AGENTS.md`, `.agents/`, `.gitignore`, `README.md`, `benchmarks/`, `docs/`, `evaluations/`, `examples/`, `integrations/`, `pyproject.toml`, `rulepacks/`, `schemas/`, `scripts/`, `src/`, `tests/`, `uv.lock`.

## Baseline Rule
Validated V1.0 code, schemas, rulepacks, and `benchmarks/villa-001/reference_plan.plan.json` are **frozen** for the duration of V1.1 evaluation. All V1.1 test outputs live strictly under `evaluations/skill-activation/` and `reports/v1.1/`.
