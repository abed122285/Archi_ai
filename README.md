<div align="center">

<img src="docs/assets/hero-banner.svg" alt="ARCHI_AI — Verifiable Residential Architectural Intelligence" width="100%" />

<br />

[![CI](https://github.com/abed122285/Archi_ai/actions/workflows/ci.yml/badge.svg?style=flat-square)](https://github.com/abed122285/Archi_ai/actions/workflows/ci.yml)
![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-0ea5e9?style=flat-square&logo=python&logoColor=white)
![License: MIT](https://img.shields.io/badge/license-MIT-64748b?style=flat-square)
![Agent Skills](https://img.shields.io/badge/Agent%20Skills-npx%20skills%20add-8b5cf6?style=flat-square)
![Units: Integer mm](https://img.shields.io/badge/geometry-integer%20mm-0f172a?style=flat-square&labelColor=1e293b)
![DXF R2018](https://img.shields.io/badge/export-DXF%20R2018%20(ezdxf)-0284c7?style=flat-square)
![Algeria First](https://img.shields.io/badge/rulepacks-Algeria--first-f59e0b?style=flat-square)
![Villa 001: 35/50](https://img.shields.io/badge/Villa%20001%20R2-35%2F50%20(%2B8)-10b981?style=flat-square)

<br />

**[Overview](#design-pillars)** · **[Architecture](#architecture)** · **[Showcase](#villa-001-benchmark-showcase)** · **[Quick Start](#quick-start)** · **[Skills & Agents](#skills--multi-agent-roles)** · **[DWG MCP](#optional-dwg-mcp-intake-layer)** · **[Docs](#documentation)** · **[Roadmap](#roadmap)**

<br />

> **Core principle** — *The model proposes and designs, deterministic code verifies, and a qualified architect / engineer reviews professional decisions.*

</div>

---

## Design Pillars

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>📐 Integer-mm Source of Truth</h3>
      Every site parcel, wall, opening, room polygon, stair, and furniture object lives in a single versioned <code>.plan.json</code> (<code>schemas/plan.schema.json</code>) using <b>integer millimeters</b> in a right-handed frame (<code>+X</code> East · <code>+Y</code> North · <code>+Z</code> Up). Areas convert to <code>m²</code> only in reports.
    </td>
    <td width="50%" valign="top">
      <h3>🛡️ Deterministic Verification</h3>
      <code>Shapely</code> + <code>JSON Schema</code> enforce unique IDs, polygon validity, containment, overlaps, host-wall opening bounds, door swings, archway/sliding-door throat clearances, stair landing margins, and cross-level structural wall continuity — never trusting prompt self-review.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🇩🇿 Scoped Regulatory Provenance</h3>
      <b>Algeria first</b>: every rule cites source, article, publication date, jurisdiction, and applicability scope. Subsidized apartment rules (e.g., <i>LPA — Arrêté du 30 janvier 2018</i>) are strictly quarantined out of scope for private villas; unverified rules stay <code>NOT_CHECKED</code>.
    </td>
    <td width="50%" valign="top">
      <h3>🧭 Honest Status Discipline</h3>
      Only four statuses exist: <code>PASS</code>, <code>FAIL</code>, <code>WARNING</code>, and <code>NOT_CHECKED</code>. Passing 2D geometry never implies seismic (<b>RPA 2024</b>), geotechnical, thermal, daylight, fire, or native AutoCAD GUI compliance.
    </td>
  </tr>
</table>

---

## Architecture

<p align="center">
  <img src="docs/assets/workflow-pipeline.svg" alt="ARCHI_AI verifiable design-to-CAD pipeline" width="100%" />
</p>

> Workspace hooks under `.agents/hooks/` are advisory accelerators that may fail open. Always run `scripts/validate_plan.py` and `pytest` directly before treating any output as verified.

---

## Villa 001 Benchmark Showcase

Real geometry produced by the **V1.2 Round 2** run (`reports/v1.2/villa-001-r2/`) on an `18,000 × 15,000 mm` South-frontage residential plot — bioclimatic West-core / East-garden R+1 private villa (`PASS=12 · FAIL=0 · WARNING=0 · NOT_CHECKED=8`, `ezdxf audit_errors=0`).

<table>
  <tr>
    <th width="50%">Ground Floor (RDC) — Elev. 0 mm</th>
    <th width="50%">First Floor (R+1) — Elev. +3,200 mm</th>
  </tr>
  <tr>
    <td align="center">
      <a href="reports/v1.2/villa-001-r2/06_villa_01_r2_gf.svg">
        <img src="reports/v1.2/villa-001-r2/06_villa_01_r2_gf.svg" alt="Villa 001 Round 2 Ground Floor SVG" width="100%" />
      </a>
      <sub><a href="reports/v1.2/villa-001-r2/06_villa_01_r2_gf.svg">SVG</a> · <a href="reports/v1.2/villa-001-r2/08_villa_01_r2_gf.dxf">DXF R2018</a> · <code>69.01 m²</code> net</sub>
    </td>
    <td align="center">
      <a href="reports/v1.2/villa-001-r2/07_villa_01_r2_f1.svg">
        <img src="reports/v1.2/villa-001-r2/07_villa_01_r2_f1.svg" alt="Villa 001 Round 2 First Floor SVG" width="100%" />
      </a>
      <sub><a href="reports/v1.2/villa-001-r2/07_villa_01_r2_f1.svg">SVG</a> · <a href="reports/v1.2/villa-001-r2/09_villa_01_r2_f1.dxf">DXF R2018</a> · <code>69.19 m²</code> net</sub>
    </td>
  </tr>
</table>

<p align="center">
  <img src="docs/assets/benchmark-scorecard.svg" alt="Villa 001 V1.1 vs V1.2 Round 2 independent critique scorecard" width="100%" />
</p>

<details>
  <summary><b>Inspect full V1.1 → V1.2 Round 2 objective metric delta</b></summary>
  <br />

| Metric | V1.1 (`villa-001-e2e`) | V1.2 R2 (`villa-001-r2`) |
| --- | ---: | ---: |
| Independent blind critique | `27 / 50` (54.0%) | **`35 / 50` (70.0%, `+8`)** |
| Deterministic validator | `PASS=11, FAIL=0, WARN=1, NC=8` | **`PASS=12, FAIL=0, WARN=0, NC=8`** |
| Hanging F1 ext / LB walls (`< 70%`) | `3` + `1` eccentric | **`0` (`100%` stacked)** |
| Horizontal circulation | `26.20 m²` (`20.18%` of net) | **`17.81 m²` (`12.89%`, `-32%`)** |
| Dead-end corridor stubs | `3.45 m²` | **`0.00 m²`** |
| Stair arrival landing margin | `200 mm` (riser clash) | **`1,200 mm`** (S & N) |
| West glazing share | `8.48 m²` (`28.2%`) | **`1.12 m²` (`4.2%`)** |
| GF↔F1 opening centerline alignment | `2 / 7` pairs | **`9 / 9` pairs (`0 mm`)** |
| Exterior GF egress doors | `1` | **`2`** (South + East garden) |
| DXF non-ASCII text / `audit_errors` | `1` (`—`→`◆`) / `0` | **`0`** (`arial.ttf`) / **`0`** |

  Full critiques: [V1.1 Report](reports/v1.1/README.md) · [V1.2 Comparison](reports/v1.2/README.md) · [Independent Critique R2](reports/v1.2/01_independent_critique_r2.md).
</details>

---

## Honest Status Matrix

| Component | Status | Evidence / Caveat |
| --- | :---: | --- |
| Core V1.0 (`5` skills, `5` rules, `6` agents, `4` hooks) | `PASS` | `check_customizations.py` passes (`errors=0`) |
| Deterministic Validator (`JSON Schema` + `Shapely`) | `PASS` | `28/28 pytest` passing · `5/5` evals · `GAP-001..005` active |
| Villa 001 Independent Critique | `WARNING` | `27/50 → 35/50` (`reports/v1.2/`); R3 architectural polish pending |
| DXF Export (`ezdxf` R2018 `AC1032`) | `PASS` | `audit_errors=0`, `arial.ttf`, `BUG-005` hinge-side + `SLIDING_DOOR_UNIT` fixed |
| SVG Preview (`render_svg.py`) | `PASS` | Closed wall polygons, level-filtered markers, zero tight-room pill overlaps |
| DWG MCP Read/Analysis Layer (`integrations/dwg-mcp/`) | `PASS` / `FAIL` | Reads `.dwg` & `AC1015` `.dxf`; R2010/R2018 `.dxf` truncated in LibreDWG |
| Fresh-session custom-agent boot (`BUG-001`) | `NOT_CHECKED` | Static fix verified; re-test in a new Antigravity conversation |
| Native `.dwg` saving & AutoCAD GUI inspection | `NOT_CHECKED` | `ezdxf` exports DXF only; AutoCAD unavailable in CI/VM |
| SketchUp 3D exporter (`integrations/sketchup/`) | `NOT_CHECKED` | Ruby API specification template only |
| **RPA 2024** / **POS-PDAU** / **DTR** / Daylight / Thermal | `NOT_CHECKED` | Requires local certificates, specialist engineers, and simulation tools |

---

## Quick Start

### Install as Standalone Agent Skills (no clone required)

```bash
# Discover & install all 5 skills (Antigravity, Claude Code, Codex, Cursor)
npx skills add abed122285/Archi_ai

# Global install or single skill
npx skills add abed122285/Archi_ai -g
npx skills add abed122285/Archi_ai --skill architectural-site-analysis

# Run deterministic tools from anywhere (schemas & rulepacks bundled)
uvx --from "git+https://github.com/abed122285/Archi_ai.git" archi-validate --input plan.json
```

See [docs/installation.md](docs/installation.md) for **Basic / Advanced / Full (`archi-mcp`)** setup.

### Run Locally from Repository

Requires **Python 3.12+** and **[`uv`](https://docs.astral.sh/uv/)**.

```bash
# 1. Install pinned dependencies
uv sync --extra dev

# 2. Verify Antigravity customizations (.agents/ rules, skills, agents, hooks)
uv run python scripts/check_customizations.py

# 3. Validate an intermediate plan JSON
uv run python scripts/validate_plan.py --input examples/01_rectangular_plot.plan.json

# 4. Render SVG check sheet (with level-scoped validation markers)
uv run python scripts/render_svg.py --input examples/01_rectangular_plot.plan.json --output outputs/sc01.svg

# 5. Export audited DXF R2018 (blocked on FAIL unless --force-draft is passed)
uv run python scripts/export_dxf.py --input examples/01_rectangular_plot.plan.json --output outputs/sc01.dxf

# 6. Run reproducible evaluation suite & unit tests
uv run python scripts/run_evals.py
uv run pytest -v
```

---

## Skills & Multi-Agent Roles

### Five Core Skills (`.agents/skills/`)

| # | Skill | Responsibility |
| :---: | --- | --- |
| `01` | `arch-brief-program` | Structured brief, room schedule, adjacency matrix, missing inputs |
| `02` | `architectural-site-analysis` | Parcel geometry, street frontages, north angle, slope, POS/PDAU gaps |
| `03` | `floorplan-zoning-solver` | Zoning, bubble diagrams, optional OR-Tools CP-SAT solver, `.plan.json` |
| `04` | `floorplan-code-validator` | Deterministic geometry checks, remediation loop, honest status reporting |
| `05` | `cad-dxf-export` | Audited R2018 DXF (`A-*` layers, blocks, dimensions) + companion SVG |

### Six Custom Subagents (`.agents/agents/`)

`chief-architect` *(coordinator)* · `program-analyst` · `site-analyst` · `spatial-designer` · `code-validator` *(read-only)* · `cad-drafter`

---

## Optional DWG MCP Intake Layer

An isolated, out-of-process stdio MCP integration for **[dwg-mcp-server v0.2.6](https://github.com/dimitrovakulenko/dwg-mcp-server)** (**GNU GPL-3.0-or-later** — zero GPL code is vendored inside `Archi_ai`). **`ezdxf` remains the sole DXF export engine.**

- **Verified live on `v0.2.6` Linux `x86_64` (SHA-256 checked):** reads native `.dwg` (`house_plan.dwg`: `3,666` entities rendered, `AcDbPolyFaceMesh: 16` explicitly flagged) and `AC1015` (R2000) `.dxf` (`107` entities, `0` unsupported) with strict `DWG_MCP_ALLOWED_ROOTS` confinement.
- **Key live catch:** `AC1024`/`AC1032` (R2010/R2018) `.dxf` files trigger string truncation inside LibreDWG — read DXFs via `ezdxf` directly or pass a temporary `AC1015` copy.
- **Three isolated skills (`integrations/dwg-mcp/skills/`):** `dwg-inspection` · `cad-geometry-analysis` · `existing-plan-audit`.

Explore: [README](integrations/dwg-mcp/README.md) · [Compatibility](integrations/dwg-mcp/docs/compatibility-report.md) · [Security & GPL-3.0](integrations/dwg-mcp/docs/security-report.md) · [Test Results](integrations/dwg-mcp/docs/test-results.md) · [Installation](integrations/dwg-mcp/docs/installation.md) · [MCP Config Template](integrations/dwg-mcp/configuration/mcp-config.json)

---

## Documentation

| Category | Links |
| --- | --- |
| **Core Guides** | [Installation](docs/installation.md) · [Architecture](docs/architecture.md) · [Geometry Model](docs/geometry-model.md) · [Regulatory Methodology](docs/regulatory-methodology.md) · [Validation](docs/validation.md) · [CAD Integration](docs/cad-integration.md) · [Skill Authoring](docs/skill-authoring.md) |
| **Evaluations** | [V1.1 Baseline & Critique](reports/v1.1/README.md) · [V1.2 Upgrade & Round 2 (`35/50`)](reports/v1.2/README.md) · [Villa 001 Benchmark](benchmarks/villa-001/README.md) |
| **Integrations** | [`archi-mcp` Server](integrations/mcp-server/README.md) · [Antigravity](integrations/antigravity/README.md) · [Claude Code](integrations/claude-code/README.md) · [Codex](integrations/codex/README.md) · [DWG MCP Adapter](integrations/dwg-mcp/README.md) · [SketchUp Spec](integrations/sketchup/README.md) |
| **Governance** | [Project Constitution (`AGENTS.md`)](AGENTS.md) · [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [MIT License](LICENSE) |

<details>
  <summary><b>Browse repository layout</b></summary>

```text
Archi_ai/
├── AGENTS.md · CHANGELOG.md · CONTRIBUTING.md · LICENSE
├── .github/{PULL_REQUEST_TEMPLATE.md, workflows/ci.yml}
├── .agents/{rules,skills,agents,hooks,hooks.json}
├── schemas/{plan,brief,rulepack}.schema.json
├── rulepacks/*.json
├── src/archi_ai/{models,rulepacks,site_analysis,validator,svg_renderer,dxf_export,solver,skill_checks,cli,mcp_server}.py
├── scripts/{validate_plan,render_svg,export_dxf,solve_layout,check_customizations,run_evals}.py
├── examples/*.plan.json
├── benchmarks/villa-001/
├── evaluations/{evals,skill_trigger_evals}.json + skill-activation/
├── integrations/{mcp-server,antigravity,claude-code,codex,dwg-mcp,sketchup}/
├── reports/{v1.1,v1.2}/
├── tests/
└── docs/
    ├── installation.md
    └── assets/{hero-banner,workflow-pipeline,benchmark-scorecard,footer-blueprint}.svg
```
</details>

---

## Roadmap

- **V1.3 + Skills Distribution v1.0 (`DONE`):** Fixed `BUG-005`, added `GAP-004`/`GAP-005`, de-overlapped SVG pills, upgraded CI to Node.js 24, added MIT `LICENSE`, packaged schemas/rulepacks inside the wheel, exposed 6 CLI commands + zero-dep `archi-mcp` stdio server, standardized all 5 `SKILL.md` manifests for `npx skills add abed122285/Archi_ai`. *(Fresh-session `BUG-001` re-test and Claude Code / Codex live runtime checks remain `NOT_CHECKED`.)*
- **V1.4 — Sketch-to-Architecture (`NEXT`):** Hand sketch / PDF intake with mandatory scale calibration (unknown dimensions stay `NOT_CHECKED` until calibrated), parti-preserving alternatives, `.plan.json` → DXF, tested on a real *Atelier d'Architecture* project.
- **V1.5 — Architectural Intelligence:** Elevations, Sections, Staircase & Construction Details, Daylight/Ventilation workflows, operational SketchUp Ruby exporter, and expanded verified Algerian regulatory rulepacks.

---

## Notice

ARCHI_AI generates schematic architectural candidates and deterministic geometry checks only; it does **not** replace licensed architectural, structural (e.g., **RPA 2024**), geotechnical, MEP, fire, daylight, or thermal engineering sign-off.
Licensed under the **[MIT License](LICENSE)** — optional external `dwg-mcp-server` remains strictly out-of-process under its upstream **GPL-3.0-or-later** license.

<br />

<p align="center">
  <img src="docs/assets/footer-blueprint.svg" alt="ARCHI_AI — Designed for Verifiability" width="100%" />
</p>
