# Changelog

All notable milestones of **ARCHI_AI** are recorded here with honest status reporting.

## [v1.3.0 — Skills Distribution v1.0] — 2026-12-30

### Added
- **MIT License** (`LICENSE` + `pyproject.toml` + all 5 `SKILL.md` frontmatters).
- **Standalone Python packaging:** Bundled `schemas/` and `rulepacks/` inside the wheel (`archi_ai/_data/` via Hatch `force-include`) with `data_root()` fallback in `src/archi_ai/rulepacks.py`.
- **6 console entrypoints:** `archi-validate`, `archi-render-svg`, `archi-export-dxf`, `archi-solve`, `archi-analyze-site`, and `archi-mcp`.
- **Zero-extra-dependency stdio MCP server** (`src/archi_ai/mcp_server.py`) exposing `archi.analyze_site`, `archi.solve_floorplan`, `archi.validate_plan`, `archi.render_svg`, and `archi.export_dxf` with optional `ARCHI_MCP_ALLOWED_ROOTS` confinement.
- **Open Agent Skills metadata & 3-tier execution** (`Basic` / `Advanced` / `Full MCP`) in all 5 `.agents/skills/*/SKILL.md` files (discovered cleanly by `npx skills add . --list`).
- Cross-agent docs: `docs/installation.md` and `integrations/{mcp-server,antigravity,claude-code,codex}/`.
- Distribution & MCP stdio round-trip tests in `tests/test_distribution.py` (**`31/31 pytest` passing**).

## [V1.3] — 2026-12-30

### Fixed
- **`BUG-005` (DXF Exporter):** `src/archi_ai/dxf_export.py` now honors `swing.hinge_side` (`start`, `end`, `double`), shifts hinges to the inward wall face matching `validator.py`, mirrors end-hinged leaves (`xscale = -width`), emits dual leaves for `double_door`, renders `archway` with `DASHED` linetype, and adds a dedicated `SLIDING_DOOR_UNIT` block for `sliding_door`.
- **SVG Tight-Room Labels:** `src/archi_ai/svg_renderer.py` now scales/wraps long room names in narrow rooms, applies a deterministic 2D vertical pill de-overlap pass (resolving the `Guest WC` / `Laundry / Utility` `258 px²` overlap), and offsets `STAIR (NR)` clear of the `Stairwell` room pill.

### Added
- **`GAP-004` (`stair_window_clash`):** `src/archi_ai/validator.py` flags `WARNING` when any window touching a full-storey stair shaft (`risers >= 14`) intersects the inferred mid-landing RC slab elevation band (`z_mid - 200 .. z_mid`). Caught `st_main:op_win_stair_gf_s` on Villa 001 R2 and `st_main:op_win_stair_gf_e` on Villa 001 V1.1.
- **`GAP-005` (`structural_pocket_door`):** Warns when a `sliding_door` is hosted inside a `load_bearing`/`shear`/`exterior`/`retaining` wall or lacks leaf retraction run on both sides along a partition wall.
- Regression suite `tests/test_v13_regressions.py` (`5` new tests; **`28/28 pytest` passing**) and tightened `test_bug003_svg_no_square_caps_and_level_scoped_markers` to assert exact per-level counts and severity colors.
- Upgraded `.github/workflows/ci.yml` to `actions/checkout@v7` and `astral-sh/setup-uv@v10` (native Node.js 24).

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
