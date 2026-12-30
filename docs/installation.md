# ARCHI_AI — Installation & Cross-Agent Distribution Guide

ARCHI_AI's five core skills follow the open **[Agent Skills](https://agentskills.io/specification)** format and live under `.agents/skills/` as a single source of truth — installable **with or without** cloning the full repository.

## 1. Quick Install via Skills CLI

```bash
# List available skills (read-only)
npx skills add abed122285/Archi_ai --list

# Install all 5 skills into the current project (choose agent interactively)
npx skills add abed122285/Archi_ai

# Install globally across projects
npx skills add abed122285/Archi_ai -g

# Install a single skill
npx skills add abed122285/Archi_ai --skill architectural-site-analysis
```

> **Discovery vs. Direct Install:** Installing directly from GitHub via `npx skills add abed122285/Archi_ai` works immediately with `.agents/skills/`. Appearing in third-party discovery catalogs (such as `skills.sh` search rankings) or publishing a ChatGPT Plugin are separate channels outside this repository.

## 2. Three Execution Tiers

| Tier | What You Install | Capabilities |
| --- | --- | --- |
| **Basic** | Skills only (`npx skills add abed122285/Archi_ai`) | Architectural methodology, briefs, site data-gap checklists, zoning heuristics, honest `NOT_CHECKED` discipline *(no Python engine required)* |
| **Advanced** | Skills + Python engine (`pip` or `uvx`) | Adds deterministic `JSON Schema` + `Shapely` validation, `OR-Tools CP-SAT` zoning, SVG rendering, and audited `ezdxf` R2018 DXF export |
| **Full Integration** | Skills + Python engine + `archi-mcp` | Exposes `archi.analyze_site`, `archi.solve_floorplan`, `archi.validate_plan`, `archi.render_svg`, and `archi.export_dxf` as native stdio MCP tools |

### Installing the Python Engine (Advanced & Full)

Requires **Python 3.12+**:

```bash
# Option A: Zero-clone CLI execution with uvx
uvx --from "git+https://github.com/abed122285/Archi_ai.git" archi-validate --input plan.json

# Option B: Persistent install via pip or uv
pip install "git+https://github.com/abed122285/Archi_ai.git"
# or: uv tool install "git+https://github.com/abed122285/Archi_ai.git"
```

Available console commands (schemas and rulepacks are bundled inside the wheel under `archi_ai/_data/`):

- `archi-analyze-site --input site.json`
- `archi-solve --input zoning.json`
- `archi-validate --input plan.json`
- `archi-render-svg --input plan.json --output preview.svg`
- `archi-export-dxf --input plan.json --output drawing.dxf`
- `archi-mcp` *(stdio MCP server)*

### Optional: Native `.dwg` / `AC1015` `.dxf` Intake

For reading client-supplied `.dwg` files, configure the **external** GPL-3.0 `dwg-mcp-server` separately — see [integrations/dwg-mcp/docs/installation.md](../integrations/dwg-mcp/docs/installation.md). `ezdxf` remains ARCHI_AI's sole DXF export engine.

## 3. Agent-Specific Setup

| Agent | Skill Path | Setup Card |
| --- | --- | --- |
| **Google Antigravity** | `.agents/skills/` (native) | [integrations/antigravity/README.md](../integrations/antigravity/README.md) |
| **Claude Code** | `.claude/skills/` | [integrations/claude-code/README.md](../integrations/claude-code/README.md) |
| **OpenAI Codex** | `.agents/skills/` or `~/.agents/skills/` | [integrations/codex/README.md](../integrations/codex/README.md) |
| **Cursor** | Installed via `npx skills add abed122285/Archi_ai` | Select Cursor in CLI prompt |

## 4. MCP Server Setup (`archi-mcp`)

See [integrations/mcp-server/README.md](../integrations/mcp-server/README.md) and [integrations/mcp-server/mcp-config.json](../integrations/mcp-server/mcp-config.json).
