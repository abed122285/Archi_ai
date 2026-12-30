<div align="center">

<img src="docs/assets/hero-banner.svg" alt="ARCHI_AI — Animated Verifiable Residential Architectural Intelligence Blueprint" width="100%" />

<br />

[![CI](https://github.com/abed122285/Archi_ai/actions/workflows/ci.yml/badge.svg?style=flat-square)](https://github.com/abed122285/Archi_ai/actions/workflows/ci.yml)
[![Release v1.3.0](https://img.shields.io/badge/release-v1.3.0-0ea5e9?style=flat-square)](https://github.com/abed122285/Archi_ai/releases/tag/v1.3.0)
![Tests: 31/31](https://img.shields.io/badge/tests-31%2F31%20pass-10b981?style=flat-square)
![License: MIT](https://img.shields.io/badge/license-MIT-64748b?style=flat-square)
![Agent Skills](https://img.shields.io/badge/Agent%20Skills-5%20portable-8b5cf6?style=flat-square)
![MCP Tools: 5](https://img.shields.io/badge/MCP-5%20tools-0284c7?style=flat-square)
![Algeria First](https://img.shields.io/badge/rulepacks-Algeria--first-f59e0b?style=flat-square)

<br />

**[Overview](#design-pillars)** · **[Architecture](#architecture)** · **[Showcase](#villa-001-benchmark-showcase)** · **[Quick Start](#quick-start)** · **[Status](#honest-status-matrix)** · **[Skills & Agents](#skills--multi-agent-roles)** · **[DWG MCP](#optional-dwg-mcp-intake-layer)** · **[Docs](#documentation)** · **[Roadmap](#roadmap)**

<br />

> **Core principle** — *The model proposes and designs, deterministic code verifies, and a qualified architect / engineer reviews professional decisions.*

</div>

---

## Design Pillars

<table>
  <tr>
    <td width="50%" valign="top">
      <h3>📐 Integer-mm Source of Truth</h3>
      Every parcel, wall, opening, room polygon, stair, and furniture object lives in a single versioned <code>.plan.json</code> (<code>schemas/plan.schema.json</code>) using <b>integer millimeters</b> in a right-handed frame (<code>+X</code> East · <code>+Y</code> North · <code>+Z</code> Up). Areas convert to <code>m²</code> only in reports.
    </td>
    <td width="50%" valign="top">
      <h3>🛡️ Deterministic Verification</h3>
      <code>Shapely</code> + <code>JSON Schema</code> enforce unique IDs, polygon validity, containment, overlaps, host-wall bounds, door swings, archway throats, stair landing &amp; 3D mid-landing window checks (<code>GAP-004</code>), pocket-door checks (<code>GAP-005</code>), and cross-level wall continuity — never trusting prompt self-review.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <h3>🧩 Portable Skills + Zero-Dep MCP</h3>
      Install all 5 open-format <b>Agent Skills</b> into Antigravity, Claude Code, Codex, or Cursor via <code>npx skills add abed122285/Archi_ai</code>, run 6 standalone CLIs via <code>uvx</code>, or wire the zero-extra-dependency <code>archi-mcp</code> stdio server (schemas &amp; rulepacks bundled inside the wheel).
    </td>
    <td width="50%" valign="top">
      <h3>🇩🇿 Scoped &amp; Honest Provenance</h3>
      <b>Algeria first</b>: every rule cites source, article, date, jurisdiction, and applicability scope. Subsidized apartment rules (<i>LPA 2018</i>) are strictly quarantined out of scope for private villas; unverified items (<b>RPA 2024</b>, <b>POS/PDAU</b>, daylight, thermal) always remain <code>NOT_CHECKED</code>.
    </td>
  </tr>
</table>

---

## Architecture

<p align="center">
  <img src="docs/assets/workflow-pipeline.svg" alt="ARCHI_AI animated design-to-CAD pipeline with dual MCP layer" width="100%" />
</p>

> Workspace hooks under `.agents/hooks/` are advisory accelerators that may fail open. Always run `archi-validate` / `scripts/validate_plan.py` and `pytest` directly before treating any output as verified.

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
  <img src="docs/assets/benchmark-scorecard.svg" alt="Villa 001 V1.1 vs V1.2 Round 2 animated benchmark scorecard" width="100%" />
</p>

<details>
  <summary><b>Inspect full V1.1 → V1.2 Round 2 objective metric delta</b></summary>
  <br />

| Metric | V1.1 (`villa-001-e2e`) | V1.2 R2 (`villa-001-r2`) |
| --- | ---: | ---: |
| Independent blind critique | `27 / 50` (54.0%) | **`35 / 50` (70.0%, `+8`)** |
| Deterministic validator (V1.2 snapshot) | `PASS=11, FAIL=0, WARN=1, NC=8` | **`PASS=12, FAIL=0, WARN=0, NC=8`** |
| Hanging F1 ext / LB walls (`< 70%`) | `3` + `1` eccentric | **`0` (`100%` stacked)** |
| Horizontal circulation | `26.20 m²` (`20.18%` of net) | **`17.81 m²` (`12.89%`, `-32%`)** |
| Dead-end corridor stubs | `3.45 m²` | **`0.00 m²`** |
| Stair arrival landing margin | `200 mm` (riser clash) | **`1,200 mm`** (S & N) |
| West glazing share | `8.48 m²` (`28.2%`) | **`1.12 m²` (`4.2%`)** |
| GF↔F1 opening centerline alignment | `2 / 7` pairs | **`9 / 9` pairs (`0 mm`)** |
| Exterior GF egress doors | `1` | **`2`** (South + East garden) |
| DXF non-ASCII text / `audit_errors` | `1` (`—`→`◆`) / `0` | **`0`** (`arial.ttf`) / **`0`** |

  *(Note: Re-running the newer V1.3 validator on the frozen `villa-001-r2` JSON intentionally flags `GAP-004` `op_win_stair_gf_s` and `GAP-005` `op_door_dressing` as `WARNING`s.)*

  Full critiques: [V1.1 Report](reports/v1.1/README.md) · [V1.2 Comparison](reports/v1.2/README.md) · [Independent Critique R2](reports/v1.2/01_independent_critique_r2.md).
</details>

---

## Quick Start

<p align="center">
  <img src="docs/assets/install-terminal.svg" alt="ARCHI_AI animated standalone CLI and Skills CLI terminal preview" width="100%" />
</p>

### Choose Your Tier

| Tier | Install | What You Get |
| --- | --- | --- |
| **Basic** | `npx skills add abed122285/Archi_ai` | 5 portable Agent Skills *(briefs, site checklists, zoning heuristics, review rules — no Python needed)* |
| **Advanced** | `uvx --from "git+https://github.com/abed122285/Archi_ai.git@v1.3.0" <cmd>` | 6 standalone CLIs (`archi-analyze-site`, `archi-solve`, `archi-validate`, `archi-render-svg`, `archi-export-dxf`, `archi-mcp`) with bundled schemas & rulepacks |
| **Full MCP** | Add [integrations/mcp-server/mcp-config.json](integrations/mcp-server/mcp-config.json) | Native stdio MCP server exposing all 5 deterministic tools to Antigravity, Claude Code, Codex, or any MCP host |

<details>
  <summary><b>Copy-paste local repository commands</b></summary>
  <br />

```bash
# Install dependencies (Python 3.12+ and uv)
uv sync --extra dev

# Verify Antigravity customizations (.agents/ rules, skills, agents, hooks)
uv run python scripts/check_customizations.py

# Validate, render SVG, and export audited DXF R2018
uv run python scripts/validate_plan.py --input examples/01_rectangular_plot.plan.json
uv run python scripts/render_svg.py --input examples/01_rectangular_plot.plan.json --output outputs/sc01.svg
uv run python scripts/export_dxf.py --input examples/01_rectangular_plot.plan.json --output outputs/sc01.dxf

# Run reproducible evals & full test suite
uv run python scripts/run_evals.py
uv run pytest -v
```
</details>

See [docs/installation.md](docs/installation.md) for full cross-agent setup instructions.

---

## Honest Status Matrix

| Component | Status | Evidence / Caveat |
| --- | :---: | --- |
| Core V1.0 (`5` skills, `5` rules, `6` agents, `4` hooks) | `PASS` | `check_customizations.py` passes (`errors=0`) |
| Standalone Packaging (`v1.3.0`, MIT, `npx skills add`) | `PASS` | Remote `npx skills add abed122285/Archi_ai --list` discovers all `5` skills · wheel runs outside repo |
| Deterministic Validator (`JSON Schema` + `Shapely`) | `PASS` | `31/31 pytest` passing · `5/5` evals · `GAP-001..005` active |
| Zero-Dep Stdio MCP Server (`archi-mcp`) | `PASS` | 5 tools verified via live JSON-RPC round-trip + `ARCHI_MCP_ALLOWED_ROOTS` confinement |
| DXF Export (`ezdxf` R2018 `AC1032`) | `PASS` | `audit_errors=0`, `arial.ttf`, `BUG-005` hinge-side + `SLIDING_DOOR_UNIT` fixed |
| SVG Preview (`render_svg.py`) | `PASS` | Closed wall polygons, level-filtered markers, zero tight-room pill overlaps |
| Villa 001 Independent Critique | `WARNING` | `27/50 → 35/50` (`reports/v1.2/`); R3 architectural polish pending |
| DWG MCP Read/Analysis Layer (`integrations/dwg-mcp/`) | `PASS` / `FAIL` | Reads `.dwg` & `AC1015` `.dxf`; R2010/R2018 `.dxf` truncated in LibreDWG |
| Fresh-session custom-agent boot (`BUG-001`) | `NOT_CHECKED` | Static fix verified; re-test in a new Antigravity conversation |
| Live Claude Code / Codex host execution | `NOT_CHECKED` | Setup cards provided; not executed live in CI |
| Native `.dwg` saving & AutoCAD GUI inspection | `NOT_CHECKED` | `ezdxf` exports DXF only; AutoCAD unavailable in CI/VM |
| SketchUp 3D exporter (`integrations/sketchup/`) | `NOT_CHECKED` | Ruby API specification template only |
| **RPA 2024** / **POS-PDAU** / **DTR** / Daylight / Thermal | `NOT_CHECKED` | Requires local certificates, specialist engineers, and simulation tools |

---

## Skills & Multi-Agent Roles

### Five Core Portable Skills (`.agents/skills/`)

| # | Skill | Responsibility | Standalone CLI / MCP |
| :---: | --- | --- | --- |
| `01` | `arch-brief-program` | Structured brief, room schedule, adjacency matrix, missing inputs | `Basic` / `archi-validate` |
| `02` | `architectural-site-analysis` | Parcel geometry, frontages, north angle, slope, POS/PDAU gaps | `archi-analyze-site` / `archi.analyze_site` |
| `03` | `floorplan-zoning-solver` | Zoning, bubble diagrams, optional OR-Tools CP-SAT, `.plan.json` | `archi-solve` / `archi.solve_floorplan` |
| `04` | `floorplan-code-validator` | Deterministic checks, remediation loop, honest status reporting | `archi-validate` / `archi.validate_plan` |
| `05` | `cad-dxf-export` | Audited R2018 DXF (`A-*` layers, blocks, dims) + SVG | `archi-export-dxf` / `archi.export_dxf` |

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
    └── assets/{hero-banner,workflow-pipeline,benchmark-scorecard,install-terminal,footer-blueprint}.svg
```
</details>

---

## Roadmap

- **`v1.3.0` — Engineering Reliability & Skills Distribution (`DONE`):** `BUG-005`, `GAP-004`/`GAP-005`, SVG pill de-overlap, CI Node.js 24, MIT `LICENSE`, wheel-bundled schemas/rulepacks, 6 CLIs, zero-dep `archi-mcp`, portable Agent Skills via `npx skills add abed122285/Archi_ai`.
- **`v1.4` — Sketch-to-Architecture (`NEXT`):** Hand sketch / PDF intake with mandatory scale calibration (unknown dimensions remain `NOT_CHECKED` until calibrated), parti-preserving alternatives, `.plan.json` → DXF, tested on a real *Atelier d'Architecture* project.
- **`v1.5` — Architectural Intelligence:** Elevations, Sections, Staircase & Construction Details, Daylight/Ventilation workflows, operational SketchUp Ruby exporter, and expanded verified Algerian regulatory rulepacks.

---

## Notice

ARCHI_AI generates schematic architectural candidates and deterministic geometry checks only; it does **not** replace licensed architectural, structural (e.g., **RPA 2024**), geotechnical, MEP, fire, daylight, or thermal engineering sign-off.
Licensed under the **[MIT License](LICENSE)** — optional external `dwg-mcp-server` remains strictly out-of-process under its upstream **GPL-3.0-or-later** license.

<br />

<p align="center">
  <img src="docs/assets/footer-blueprint.svg" alt="ARCHI_AI v1.3.0 — MIT License" width="100%" />
</p>
