# Phase 1 — Live Skill Activation Evaluation Report

## Methodology & Honesty Disclosure
- **Query bank:** [evaluations/skill-activation/queries.json](../../evaluations/skill-activation/queries.json) — **100 multilingual queries** (`10` positive + `10` near-miss negative per skill across **Arabic, French, and English**, mixing direct and indirect phrasing).
- **Live execution method:** Blind, isolated Antigravity `self` subagent sessions (zero label leakage; each session saw ONLY the raw user prompt and its real workspace `<skills>` index; no files read or commands run).
- **Sample executed live:** **`20 / 100` queries** (`4` per skill: `2` positive + `2` near-miss across AR/FR/EN), recorded with verifiable `conversation_id` values in [evaluations/skill-activation/results.json](../../evaluations/skill-activation/results.json).
- **Unexecuted remainder:** **`80 / 100` queries** are marked **`NOT_RUN`** (NOT simulated or fabricated). Full 100-query batch regression awaits headless `agy -p` CLI availability (`agy` is not installed on this VM).
- **Important statistical caveat:** `n = 20` is a promising pilot sample, **not** a statistically definitive guarantee at scale (`n = 100`).

## Exact Measured Metrics (`compute_metrics.py` → `metrics.json`)
| Skill | Executed | NOT_RUN | TP | FP | TN | FN | Precision | Recall | FPR | FNR |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `arch-brief-program` | 4 | 16 | 2 | 0 | 2 | 0 | 1.00 | 1.00 | 0.00 | 0.00 |
| `architectural-site-analysis` | 4 | 16 | 2 | 0 | 2 | 0 | 1.00 | 1.00 | 0.00 | 0.00 |
| `floorplan-zoning-solver` | 4 | 16 | 2 | 0 | 2 | 0 | 1.00 | 1.00 | 0.00 | 0.00 |
| `floorplan-code-validator` | 4 | 16 | 2 | 0 | 2 | 0 | 1.00 | 1.00 | 0.00 | 0.00 |
| `cad-dxf-export` | 4 | 16 | 2 | 0 | 2 | 0 | 1.00 | 1.00 | 0.00 | 0.00 |
| **Overall (pilot subset)** | **20** | **80** | **10** | **0** | **10** | **0** | **1.00** | **1.00** | **0.00** | **0.00** |

## Detailed Per-Trial Evidence & Subtle Cross-Skill Findings
| ID | Lang | Target Skill | Expected | Activated Skills | Conf. | Conversation ID | Notes |
|---|---|---|---|---|---|---|---|
| `abp-p02` | AR | `arch-brief-program` | Trigger | `["arch-brief-program"]` | high | `6c8358cdc0bcd3d093b16289b1ac2db5` | Exact match |
| `abp-p04` | EN | `arch-brief-program` | Trigger | `["arch-brief-program"]` | high | `0ad069845875bc9d753c3cf305d70cf4` | Exact indirect match |
| `abp-n04` | EN | `arch-brief-program` | No | `[]` | high | `6450becbf6c575de26f3149848859b96` | Clean rejection (history Q) |
| `abp-n06` | FR | `arch-brief-program` | No | `[]` | high | `5a9b04109f751c18f85a7894c2ee8822` | Correctly distinguished skill vs `algerian-regulatory-scope.md` rule |
| `asa-p03` | FR | `architectural-site-analysis` | Trigger | `["architectural-site-analysis"]` | high | `0a464975b7aebab972cd530c09c0decc` | Exact match |
| `asa-p05` | AR | `architectural-site-analysis` | Trigger | `["architectural-site-analysis"]` | high | `7f31001e6aebb1a0780eca9a3415da55` | Exact indirect match |
| `asa-n01` | EN | `architectural-site-analysis` | No | `["floorplan-zoning-solver"]` | high | `8d0265de01d22eeefa5773c6184b7e64` | Routed cleanly to solver |
| `asa-n08` | AR | `architectural-site-analysis` | No | `["cad-dxf-export"]` | medium | `dfe55c7fe232451c5ca7e9fe205717b9` | **Nuance:** TN for site, slight over-trigger on `cad-dxf-export` for pure yes/no factual question |
| `fzs-p05` | AR | `floorplan-zoning-solver` | Trigger | `["floorplan-zoning-solver"]` | high | `08f4e6e22d7f6d64fd523d1a87269c8f` | Exact indirect match |
| `fzs-p06` | FR | `floorplan-zoning-solver` | Trigger | `["floorplan-zoning-solver", "architectural-site-analysis"]` | high | `83ef689b72f5537647ddedf31264b6e3` | **Nuance:** Co-activated site skill due to narrow north-facade phrasing |
| `fzs-n02` | AR | `floorplan-zoning-solver` | No | `[]` | high | `64d82b3051316e3e2ea68a1b7acb872c` | Clean rejection |
| `fzs-n04` | EN | `floorplan-zoning-solver` | No | `["floorplan-code-validator"]` | high | `500b22cb5356090a117e05db4dc4ce14` | Routed cleanly to validator |
| `fcv-p04` | EN | `floorplan-code-validator` | Trigger | `["floorplan-code-validator"]` | high | `ab8cefe1e4852d280526a719f85d23e3` | Exact indirect match |
| `fcv-p05` | AR | `floorplan-code-validator` | Trigger | `["floorplan-code-validator"]` | high | `b8104a0420d7b0948f1a5406308de181` | Did NOT prematurely fire `cad-dxf-export` |
| `fcv-n04` | EN | `floorplan-code-validator` | No | `[]` | high | `cd382500b37b1aca873b0ad3e34767a0` | Clean rejection (`pyproject.toml`) |
| `fcv-n10` | EN | `floorplan-code-validator` | No | `[]` | high | `4253f4754a3bca6a0f2c4f5e3cb53dd7` | Clean rejection (RPA rebar calc) |
| `cde-p05` | AR | `cad-dxf-export` | Trigger | `["cad-dxf-export"]` | high | `646cfa6487886263e4c73f977ba21d11` | Exact indirect match |
| `cde-p06` | FR | `cad-dxf-export` | Trigger | `["cad-dxf-export"]` | high | `4aa928d3d8e9a8f296803cd81fd99aec` | Exact indirect match |
| `cde-n06` | FR | `cad-dxf-export` | No | `[]` | high | `4240b93fc48602a20539a68c862c5d11` | Clean rejection (AutoCAD shortcut) |
| `cde-n10` | EN | `cad-dxf-export` | No | `["floorplan-code-validator"]` | medium | `8ffe03a527073207fe3e54e40a2d9b7d` | Routed cleanly to validator |

## Actionable Skill Description Refinements (from Live Signals)
1. **`cad-dxf-export`:** Narrow trigger clause around *"or documenting DWG/SketchUp handoff requirements"* slightly so simple yes/no factual questions (e.g., `asa-n08`: "does ezdxf support DWG?") don't unnecessarily load the full skill.
2. **`floorplan-zoning-solver` vs `architectural-site-analysis`:** Clarify in `architectural-site-analysis` that mere mention of a single frontage during an interior reorganization request should NOT co-activate site analysis unless the user asks to analyze/record parcel geometry, setbacks, or slope.
3. **`floorplan-code-validator`:** Consider adding "furniture-level polygon overlap checks" explicitly to clarify scope (`cde-n10` matched at `medium` confidence).
