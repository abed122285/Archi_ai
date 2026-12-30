## Summary
<!-- Briefly describe what changed and why. -->

## Verification Checklist
- [ ] `uv run python scripts/check_customizations.py` passes (`errors=0`)
- [ ] `uv run python scripts/run_evals.py` passes
- [ ] `uv run pytest -v` passes
- [ ] No invented plot dimensions, setbacks, or regulatory articles
- [ ] Unchecked requirements remain `NOT_CHECKED` (never converted to `PASS`)
- [ ] No GPL-3.0 code or third-party `.dwg` binaries committed inside the repo
- [ ] Canonical geometry stays in integer millimeters (`mm`)
