# Changelog

All notable milestones of **ARCHI_AI** are recorded here with honest status reporting.

## [V1.2] — 2026-12-30

### Fixed
- **`BUG-001` (static):** Replaced unregistered `read_file`/`write_file`/`edit_file` tool names in all 6 `.agents/agents/*.md` manifests with `view_file`/`write_to_file`/`replace_file_content`, and added an allowlist check in `src/archi_ai/skill_checks.py`. *(Live fresh-session startup remains `NOT_CHECKED`.)*
- **`BUG-002`:** Scoped door-swing-vs-door-swing clash checks by `level_id` in `src/archi_ai/validator.py`.
- **`BUG-003`:** Added `Finding.level_id` scoping, closed rectangular wall polygons (removing `stroke-linecap="square"` ears), and pill label backdrops in `src/archi_ai/svg_renderer.py`.
- **`BUG-004`:** Switched DXF `ARCHI_TXT` style to TrueType `arial.ttf` and normalized em/en-dashes to ASCII `-` in `src/archi_ai/dxf_export.py`.

### Added
- **`GAP-001`:** `opening_passage_clearance` (`FAIL`) check for `archway` and `sliding_door` 650 mm throat obstruction.
- **`GAP-002`:** `stair_landing_clearance` (`WARNING`) check for U-flight run + arrival margin inside stairwells (`risers >= 14`).
- **`GAP-003`:** Cross-level structural load-path continuity warning (`structural_load_path`) flagging upper `exterior`/`load_bearing`/`shear` walls with `< 70%` support.
- Horizontal circulation vs stairwell metrics in validation reports.
- Refined activation descriptions in `.agents/skills/{architectural-site-analysis,cad-dxf-export,floorplan-code-validator,floorplan-zoning-solver}/SKILL.md` (blind re-checks passed on `asa-n08` and `fzs-p06`).
- Regression test suite `tests/test_v12_regressions.py` and isolated DWG MCP integration tests `tests/test_dwg_mcp_integration.py` (`23/23 pytest` passing).
- **Villa 001 Round 2 benchmark** (`reports/v1.2/villa-001-r2/`): `PASS=12, FAIL=0, WARNING=0, NOT_CHECKED=8`, independent critique **`35/50` (+8 vs V1.1's `27/50`)** (`reports/v1.2/01_independent_critique_r2.md`).
- **Isolated DWG MCP integration assessment** (`integrations/dwg-mcp/`): architecture, Antigravity stdio MCP config template, compatibility report (including live discovery of R2010/R2018 DXF string truncation in LibreDWG vs full parity on `.dwg` and `AC1015` `.dxf`), security/GPL-3.0 report, installation guide, Phase 6 test results, 3 isolated intake skills, and 3 workflows.
- GitHub Actions CI workflow (`.github/workflows/ci.yml`), `CONTRIBUTING.md`, PR template, and hardened `.gitignore`.

## [V1.1] — 2026-12-29

### Added
- End-to-end architectural intelligence evaluation (`reports/v1.1/`): baseline report, 100-query multilingual skill activation suite (20/100 live blind `TP=10, FP=0, TN=10, FN=0`), Villa 001 E2E benchmark, independent critique (`27/50`), 7-class error-injection & 1-iteration repair test, and `ezdxf` structural CAD audit.

## [V1.0] — 2026-12-29

### Added
- Core repository constitution (`AGENTS.md`), 5 Antigravity rules, 5 core skills, 6 custom agents, 4 lifecycle hooks.
- Versioned JSON schemas (`plan`, `brief`, `rulepack`), 5 strictly scoped rulepacks (Algeria first + advisory ergonomics).
- Deterministic Python engine (`src/archi_ai/`), CLI scripts (`scripts/`), 5 example scenarios, `benchmarks/villa-001/`, SketchUp Ruby specification template, documentation (`docs/`), and initial unit tests (`16/16 pytest`).
