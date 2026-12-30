# ARCHI_AI

[![CI](https://github.com/abed122285/Archi_ai/actions/workflows/ci.yml/badge.svg)](https://github.com/abed122285/Archi_ai/actions/workflows/ci.yml)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-blue)
![Units: integer mm](https://img.shields.io/badge/units-integer%20mm-informational)
![Status: V1.2 Evaluated](https://img.shields.io/badge/milestone-V1.2%20evaluated-success)

Modular, verifiable residential architectural intelligence workflow built for **Google Antigravity** using Agent Skills, Rules, Custom Subagents, Lifecycle Hooks, deterministic Python geometry validation (`Shapely` + `JSON Schema`), optional `OR-Tools CP-SAT` layout solving, SVG visual previews, and audited DXF export (`ezdxf`).

> **Core principle:** *The model proposes and designs, deterministic code verifies, and a qualified architect/engineer reviews professional decisions.*

## Scope & Current Status

- **Primary focus:** Residential architecture — villas, individual houses, low-rise multi-floor residences, and sloped plots.
- **Regulatory provenance:** **Algeria first** (source-traceable, strictly scoped rulepacks; e.g., LPA 2018 *Arrêté du 30 janvier 2018* is strictly quarantined out of scope for private villas) + international ergonomic notes flagged advisory only.
- **Intermediate source of truth:** JSON (`schemas/plan.schema.json`) in **integer millimeters (`mm`)**, right-handed Cartesian (`+X` East, `+Y` North, `+Z` Up).
- **Honest validation statuses:** Only `PASS`, `FAIL`, `WARNING`, and `NOT_CHECKED`. Never convert unverified requirements into `PASS`.

| Component | Status | Notes |
| --- | --- | --- |
| Core V1.0 (5 skills, 5 rules, 6 agents, 4 hooks) | `PASS` | `check_customizations.py` passes (`errors=0`) |
| Deterministic Validator (`JSON Schema` + `Shapely`) | `PASS` | `23/23 pytest` passing; `5/5` scenario evals passing |
| Villa 001 Benchmark (Independent Critique) | `WARNING` | Improved **`27/50` (V1.1) → `35/50` (V1.2 R2)**; R3 polish items logged |
| DXF Export (`ezdxf` R2018 `AC1032`) | `PASS` / `WARNING` | `audit_errors=0`, `arial.ttf`, `non_ascii_text_count=0`; `BUG-005` hinge-side bug logged for V1.3 |
| DWG Read/Analysis Layer (`integrations/dwg-mcp/`) | `PASS` / `FAIL` | External GPL-3.0 `dwg-mcp-server v0.2.6` reads `.dwg` & `AC1015` `.dxf`; R2010/R2018 `.dxf` truncated in LibreDWG |
| Fresh-session live custom-agent startup (`BUG-001`) | `NOT_CHECKED` | Static fix verified; re-test in a new Antigravity conversation |
| Native `.dwg` saving & AutoCAD GUI inspection | `NOT_CHECKED` | `ezdxf` exports DXF only; AutoCAD not installed in CI/VM |
| SketchUp 3D integration (`integrations/sketchup/`) | `NOT_CHECKED` | Ruby API specification template only — not yet operational |
| RPA 2024 / POS-PDAU / DTR / Daylight / Thermal | `NOT_CHECKED` | Requires local certificates, specialist engineers, and simulation tools |

## Quick Start

```bash
# Install dependencies (requires Python 3.12+ and uv)
uv sync --extra dev

# 1. Verify Antigravity customizations (.agents/ rules, skills, agents, hooks)
uv run python scripts/check_customizations.py

# 2. Validate an intermediate plan JSON
uv run python scripts/validate_plan.py --input examples/01_rectangular_plot.plan.json

# 3. Render SVG preview (with validation overlay)
uv run python scripts/render_svg.py --input examples/01_rectangular_plot.plan.json --output outputs/sc01.svg

# 4. Export audited DXF (blocked on FAIL unless --force-draft is explicitly passed)
uv run python scripts/export_dxf.py --input examples/01_rectangular_plot.plan.json --output outputs/sc01.dxf

# 5. Run reproducible evaluation suite & unit tests
uv run python scripts/run_evals.py
uv run pytest -v
```

> **Note:** Workspace hooks under `.agents/hooks/` are advisory accelerators that may fail open. Always run `scripts/validate_plan.py` and `pytest` directly before trusting any output.

## Five Core Skills (`.agents/skills/`)

1. **`arch-brief-program`** — structured brief, room schedule, adjacency matrix, missing inputs.
2. **`architectural-site-analysis`** — parcel geometry, frontages, north angle, slope, POS/PDAU gaps.
3. **`floorplan-zoning-solver`** — zoning, bubble diagrams, optional OR-Tools CP-SAT solver, `.plan.json`.
4. **`floorplan-code-validator`** — deterministic checks, remediation loop, honest status reporting.
5. **`cad-dxf-export`** — audited R2018 DXF (`A-*` layers, blocks, dimensions) + companion SVG.

## Multi-Agent Roles (`.agents/agents/`)

`chief-architect` (coordinator), `program-analyst`, `site-analyst`, `spatial-designer`, `code-validator` (read-only), and `cad-drafter`.

## Optional CAD Intake Adapter (`integrations/dwg-mcp/`)

Isolated out-of-process MCP read/analysis integration for [dwg-mcp-server v0.2.6](https://github.com/dimitrovakulenko/dwg-mcp-server) (**GNU GPL-3.0-or-later** — zero GPL code is vendored in this repository). `ezdxf` remains the sole DXF export engine. See [integrations/dwg-mcp/README.md](integrations/dwg-mcp/README.md) for compatibility, security, Phase 6 live test findings, and the 3 isolated intake skills (`dwg-inspection`, `cad-geometry-analysis`, `existing-plan-audit`).

## Documentation & Reports

- **Architecture & Guides:** [Architecture](docs/architecture.md) · [Geometry Model](docs/geometry-model.md) · [Regulatory Methodology](docs/regulatory-methodology.md) · [Validation & Statuses](docs/validation.md) · [CAD Integration](docs/cad-integration.md) · [Skill Authoring](docs/skill-authoring.md)
- **Evaluation Reports:** [V1.1 Baseline & Critique](reports/v1.1/README.md) · [V1.2 Surgical Upgrade & Round 2 (`35/50`)](reports/v1.2/README.md)
- **Integrations:** [DWG MCP Assessment](integrations/dwg-mcp/README.md) · [SketchUp Spec](integrations/sketchup/README.md)
- **Governance:** [Project Constitution (`AGENTS.md`)](AGENTS.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md)

## Repository Layout

```text
Archi_ai/
├── AGENTS.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── .github/
│   ├── PULL_REQUEST_TEMPLATE.md
│   └── workflows/ci.yml
├── .agents/{rules,skills,agents,hooks,hooks.json}
├── schemas/{plan,brief,rulepack}.schema.json
├── rulepacks/*.json
├── src/archi_ai/{models,rulepacks,validator,svg_renderer,dxf_export,solver,skill_checks,cli}.py
├── scripts/{validate_plan,render_svg,export_dxf,solve_layout,check_customizations,run_evals}.py
├── examples/*.plan.json
├── benchmarks/villa-001/
├── evaluations/{evals,skill_trigger_evals}.json + skill-activation/
├── integrations/{dwg-mcp,sketchup}/
├── reports/{v1.1,v1.2}/
├── tests/
└── docs/
```

## Roadmap (Next: V1.3)

- Fix `BUG-005` in `src/archi_ai/dxf_export.py` (`swing.hinge_side == "end"` + `sliding_door` block) and add `GAP-004` (3D stair landing/window clash check).
- Re-verify `BUG-001` custom-agent startup in a fresh Antigravity conversation.
- After stabilizing V1.3, expand specialized skills: Staircase Design, Facade Design, Construction Details, and operational SketchUp export.

## Professional & Licensing Notice

ARCHI_AI generates schematic design candidates and deterministic geometry checks only; it does **not** replace licensed architectural, structural (e.g., RPA 2024), geotechnical, MEP, fire, daylight, or thermal engineering sign-off.
No repository-level `LICENSE` file has been added yet — select a license (e.g., MIT or Apache-2.0) explicitly before public third-party redistribution, keeping external GPL-3.0 tools out-of-process.
