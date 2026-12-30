# OpenAI Codex Integration

Codex reads the open Agent Skills directory layout (`.agents/skills/` or global `~/.agents/skills/`):

```bash
# Project-local (reuses .agents/skills/ directly)
npx skills add abed122285/Archi_ai

# Global install across repositories
npx skills add abed122285/Archi_ai -g
```

For deterministic geometry validation, CP-SAT solving, SVG rendering, and audited DXF export, install the Python engine (`pip install "git+https://github.com/abed122285/Archi_ai.git"`) or wire [../mcp-server/mcp-config.json](../mcp-server/mcp-config.json) into your Codex MCP configuration.

*(Untested live inside OpenAI Codex in this CI environment — reported honestly as `NOT_CHECKED`.)*
