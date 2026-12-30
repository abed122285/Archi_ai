# ARCHI_AI Stdio MCP Server (`archi-mcp`)

Zero-extra-dependency Python stdlib JSON-RPC 2.0 MCP server (`protocolVersion: "2024-11-05"`) exposing ARCHI_AI's deterministic architectural engine to any MCP-compatible agent.

## Exposed Tools (5)

| Tool | Read-Only | Purpose |
| --- | :---: | --- |
| `archi.analyze_site` | Yes | Parcel area, perimeter, edge orientations (mm), explicit `NOT_CHECKED` data gaps |
| `archi.solve_floorplan` | Yes | Integer-mm rectangular zoning via OR-Tools CP-SAT |
| `archi.validate_plan` | Yes | JSON Schema, Shapely, door/archway clearance, stair landing/window, load-path, scoped rulepack validation |
| `archi.render_svg` | Optional file write | Level-filtered architectural SVG preview |
| `archi.export_dxf` | File write | Audited DXF R2018 (mm) via `ezdxf` — blocks `FAIL` unless `force_draft: true` *(never native DWG)* |

## Security & Confinement

Set `ARCHI_MCP_ALLOWED_ROOTS` (semicolon-separated absolute directories) to confine every `input_path`, `plan_path`, and `output_path` read/write. Paths escaping those roots are rejected.

## Registration

Copy the entry from [mcp-config.json](mcp-config.json) into your host's MCP config (for Antigravity: `~/.gemini/config/mcp_config.json` or a plugin `mcp_config.json`), replacing the placeholder directory with your authorized project folder.
