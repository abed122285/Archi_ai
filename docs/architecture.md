# System Architecture (`ARCHI_AI`)

ARCHI_AI separates **reasoning**, **deterministic geometry verification**, and **human professional sign-off** across four Antigravity layers:

1. **`AGENTS.md` (Always-on Constitution):** Short (< 24 KB) invariants shared across every session.
2. **`.agents/rules/*.md`:** Triggered contextual rules (`always_on`, `glob`, `model_decision`, `manual`).
3. **`.agents/skills/<name>/SKILL.md`:** Five single-responsibility V1.0 skills loaded via progressive disclosure, each with `references/` one level deep and `evals/evals.json`.
4. **`.agents/agents/*.md`:** Six non-overlapping custom agents orchestrated by `chief-architect`, plus `.agents/hooks.json` lifecycle hooks.

## Three-Tier Quality Control
Workspace hooks in Google Antigravity can **fail open** on execution errors or malformed JSON. Therefore ARCHI_AI never trusts hooks alone:
1. **In-script validator gate:** `scripts/export_dxf.py` invokes `PlanValidator` directly and refuses to export `FAIL` plans unless `--force-draft` is passed.
2. **Lifecycle hooks (`.agents/hooks.json`):** `PreInvocation` reminder (debounced), `PreToolUse` DXF guard, `PostToolUse` `.plan.json` validator trigger, and loop-safe `Stop` reminder (checks `continuationActive`).
3. **Independent CLI & test suite:** `uv run python scripts/validate_plan.py`, `scripts/run_evals.py`, `scripts/check_customizations.py`, and `uv run pytest`.

## Custom Agent Tool Note
Per Google Antigravity custom subagent documentation, misspelled or unmapped tool names in YAML `tools:` can stall a subagent. All six agents strictly list documented canonical tools (`read_file`, `write_file`, `edit_file`, `run_command`, `send_message`).
