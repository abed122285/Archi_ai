# ARCHI_AI — DWG MCP Server Integration (Read & Analysis Layer)

Isolated external CAD intelligence adapter connecting **ARCHI_AI** with
[dwg-mcp-server](https://github.com/dimitrovakulenko/dwg-mcp-server) (`v0.2.6`,
commit `b037df2`, licensed **GNU GPL-3.0-or-later**).

> **Architectural Decision:** Integrate `dwg-mcp-server` strictly as an
> **out-of-process read/analysis CAD layer** (DWG/DXF → structured entities &
> preview renders). **Keep `ezdxf` (`src/archi_ai/dxf_export.py`) as ARCHI_AI's
> sole DXF export engine.** Do not vendor or copy GPL-3.0 source code into
> `Archi_ai`.

## Role in ARCHI_AI Architecture

```text
Existing CAD drawing (.dwg / .dxf, read-only copy inside authorized root)
  │
  ▼  (out-of-process stdio MCP, GPL-3.0 boundary)
dwg-mcp-server v0.2.6  [LibreDWG native reader + Rust dwg-worker]
  │   • dwg.list_roots / dwg.open_file / dwg.close_file
  │   • dwg.list_file_types / dwg.describe_type / dwg.query_objects / dwg.get_objects
  │   • dwg.list_render_views / dwg.render_view (SVG / PNG + diagnostics)
  ▼
ARCHI_AI Analysis Skills (integrations/dwg-mcp/skills/)
  │   1. dwg-inspection         — inventory, units, layers, unsupported entities
  │   2. cad-geometry-analysis  — unit conversion, layer-handle join, entity mapping
  │   3. existing-plan-audit    — candidate .plan.json staging & honest gap audit
  ▼
Deterministic Core (preserved V1.0, MIT/repo license)
  • scripts/validate_plan.py  (JSON Schema + Shapely validation)
  • scripts/render_svg.py     (validated visual check sheet)
  • scripts/export_dxf.py     (ezdxf audited DXF R2018 output)
  ▼
Human Architect / Engineer Review & AutoCAD Final Editing
```

## Status Matrix

| Capability | Status | Evidence / Notes |
| --- | --- | --- |
| Read native `.dwg` (`house_plan.dwg`, `dyn-blocks.dwg`, `blocks_and_tables_-_metric.dwg`) | `PASS` | Tested live on `v0.2.6` Linux `x86_64` bundle (`sha256` verified) |
| Read `AC1015` (R2000) `.dxf` (`test_r2000.dxf`, `render-smoke.dxf`) | `PASS` | Full layer names, full `AcDbText`, 107/107 rendered (`0` unsupported) |
| Read `AC1024`/`AC1032` (R2010/R2018) `.dxf` directly via LibreDWG | `FAIL` | String truncation to 1 char + `AcDbBlockReference`/`AcDbRotatedDimension` unrendered; see [compatibility-report.md](docs/compatibility-report.md) |
| Root confinement (`DWG_MCP_ALLOWED_ROOTS`) | `PASS` | Traversal (`../`), absolute path, `.txt`, missing file all rejected live |
| In-memory property edit (`dwg.set_entity_properties`) | `WARNING` | `INSERT` (`ins_pt`, `rotation`, `scale`) only; discarded on close (`persistedToDisk: false`) |
| Native DWG saving / full AutoCAD editing | `NOT_CHECKED` / **Unsupported** | Server never writes/overwrites `.dwg` files; use AutoCAD or an approved converter |
| Live Antigravity runtime MCP wiring | `NOT_CHECKED` | Config template provided at [mcp-config.json](configuration/mcp-config.json); not enabled globally in this repo |
| Automated unit check on config & skill frontmatter | `PASS` | Verified by `tests/test_dwg_mcp_integration.py` (see repo test run) |

## Directory Layout

- [configuration/mcp-config.json](configuration/mcp-config.json) — Antigravity stdio MCP config template (no secrets, restricted root placeholder)
- [docs/compatibility-report.md](docs/compatibility-report.md) — Entity/layer/unit mapping vs `schemas/plan.schema.json`, `ezdxf`, Shapely, and the R2010/R2018 DXF LibreDWG bug
- [docs/security-report.md](docs/security-report.md) — File confinement, untrusted CAD handling, `dwg.report_feedback` note, supply-chain checksums, and **GPL-3.0** licensing analysis
- [docs/installation.md](docs/installation.md) — Verified install steps for Linux/macOS/Windows and Antigravity registration paths
- [docs/test-results.md](docs/test-results.md) — Raw Phase 6 live test findings against copied `.dwg` and `.dxf` drawings
- `skills/` — Three isolated assessment skills (`dwg-inspection`, `cad-geometry-analysis`, `existing-plan-audit`) kept outside `.agents/skills/` so the V1.0 core 5 skills remain untouched
- `workflows/` — Step-by-step operational guides (`inspect-drawing.md`, `analyze-existing-plan.md`, `compare-plan-revisions.md`)
