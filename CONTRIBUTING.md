# Contributing to ARCHI_AI

Thank you for contributing. Before opening a pull request, please follow the non-negotiable rules in [AGENTS.md](AGENTS.md):

1. **Never invent data:** Do not fabricate plot dimensions, POS/PDAU setbacks, official Algerian regulatory articles, climate records, or structural member sizes. Mark missing/unverified requirements as `NOT_CHECKED`.
2. **Canonical geometry units:** Use **integer millimeters (`mm`)** in a right-handed frame (`+X` East, `+Y` North, `+Z` Up).
3. **Separate hard rules from soft preferences:** Never weaken validator checks just to make an example pass.
4. **Honest validation statuses:** Only `PASS`, `FAIL`, `WARNING`, and `NOT_CHECKED`.
5. **Licensing boundary:** Keep `dwg-mcp-server` (GPL-3.0) strictly external/out-of-process. Do not vendor GPL-3.0 source code, binaries, or client `.dwg` files into this repository.
6. **Preservation of benchmarks:** Treat `reports/v1.1/` and prior benchmark outputs as immutable evidence; put new runs in new versioned folders.

## Local Verification

```bash
uv sync --extra dev
uv run python scripts/check_customizations.py
uv run python scripts/run_evals.py
uv run pytest -v
```
