# Claude Code Integration

Install ARCHI_AI's 5 open-format skills into `.claude/skills/` using Skills CLI:

```bash
# Project-local install
npx skills add abed122285/Archi_ai

# Single skill install
npx skills add abed122285/Archi_ai --skill floorplan-code-validator
```

Select **Claude Code** when prompted by the CLI.

For deterministic execution outside this repo, either install the Python package (`pip install "git+https://github.com/abed122285/Archi_ai.git"`) or register `archi-mcp` from [../mcp-server/mcp-config.json](../mcp-server/mcp-config.json) in Claude Code's MCP settings.

*(Untested live inside Claude Code in this CI environment — reported honestly as `NOT_CHECKED`.)*
