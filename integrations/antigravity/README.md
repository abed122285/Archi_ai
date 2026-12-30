# Google Antigravity Integration

ARCHI_AI discovers natively inside **Google Antigravity** because rules, skills, custom subagents, and lifecycle hooks already live under `.agents/`:

- **Skills (native):** `.agents/skills/` (`5` core skills)
- **Rules:** `.agents/rules/` (`5` rules) + root `AGENTS.md`
- **Custom Agents:** `.agents/agents/` (`6` specialized roles)
- **Hooks:** `.agents/hooks.json` *(advisory only — always run `archi-validate` / `scripts/validate_plan.py` directly)*

## Using ARCHI_AI Skills in Another Antigravity Project

```bash
npx skills add abed122285/Archi_ai
```

To enable the deterministic MCP tools (`archi.analyze_site`, `archi.solve_floorplan`, `archi.validate_plan`, `archi.render_svg`, `archi.export_dxf`), merge [../mcp-server/mcp-config.json](../mcp-server/mcp-config.json) into `~/.gemini/config/mcp_config.json`.
