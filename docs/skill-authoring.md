# Skill & Rule Authoring Methodology

ARCHI_AI follows the **Agent Skills open standard** (`agentskills.io`), **Google Antigravity** customization specs, and evaluation-driven engineering discipline:

1. **Skills & Rules ≠ Fine-tuning:** They implement procedural context engineering paired with deterministic Python tools — editable, auditable, and versionable when building codes evolve.
2. **Evidence from Research (Carefully Interpreted):**
   - *FloorplanQA* (arXiv:2507.07644) showed LLMs struggle with geometric unions, paths, and spatial clearances; during dataset preparation, a deterministic validity filter rejected roughly one-third of candidate indoor layouts. This highlights why programmatic geometry checks are essential (it is not a universal failure rate claim for all models).
   - *Design-MLLM* (arXiv:2603.13312) motivates separating **hard feasibility checks** from **soft preferences** (research evidence, not a building-code certification system).
   - *Co-Layout* (arXiv:2511.12474) motivates combining LLM intent extraction with integer constraint solving (`OR-Tools CP-SAT`).
3. **Progressive Disclosure (3 Tiers):**
   - Frontmatter (`name` matching folder, concise third-person `description` ≤ 1024 chars).
   - `SKILL.md` body < 500 lines focused on core workflow + gotchas.
   - `references/` linked **one level deep** directly from `SKILL.md`.
4. **Evaluation-Driven Iteration:**
   - Maintain `evals/evals.json` inside each skill and `evaluations/evals.json` + `benchmarks/villa-001/` at repo level.
   - Test trigger precision using positive + near-miss queries in `evaluations/skill_trigger_evals.json`.
   - Run `uv run python scripts/check_customizations.py` after editing any rule, skill, agent, or hook.
