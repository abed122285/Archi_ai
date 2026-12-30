#!/usr/bin/env python3
"""Deterministically compute Precision, Recall, FPR, FNR from real recorded skill-activation trials.

Never simulates LLM predictions; entries marked status='NOT_RUN' are counted explicitly
as unexecuted and excluded from live accuracy denominators.
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path


def compute_metrics(results_path: Path) -> dict:
    data = json.loads(results_path.read_text(encoding="utf-8"))
    per_skill: dict[str, dict] = {}

    for row in data["trials"]:
        sk = row["target_skill"]
        s = per_skill.setdefault(sk, {"tp": 0, "fp": 0, "tn": 0, "fn": 0, "not_run": 0, "executed": 0})
        if row.get("status") != "EXECUTED":
            s["not_run"] += 1
            continue
        s["executed"] += 1
        activated = sk in row.get("activated_skills", [])
        expected = bool(row["should_trigger"])
        if expected and activated:
            s["tp"] += 1
        elif (not expected) and activated:
            s["fp"] += 1
        elif (not expected) and (not activated):
            s["tn"] += 1
        else:
            s["fn"] += 1

    def rates(c: dict) -> dict:
        tp, fp, tn, fn = c["tp"], c["fp"], c["tn"], c["fn"]
        prec = round(tp / (tp + fp), 4) if (tp + fp) else None
        rec = round(tp / (tp + fn), 4) if (tp + fn) else None
        fpr = round(fp / (fp + tn), 4) if (fp + tn) else None
        fnr = round(fn / (fn + tp), 4) if (fn + tp) else None
        return {**c, "precision": prec, "recall": rec, "fpr": fpr, "fnr": fnr}

    totals = {"tp": 0, "fp": 0, "tn": 0, "fn": 0, "not_run": 0, "executed": 0}
    formatted = {}
    for sk, c in sorted(per_skill.items()):
        formatted[sk] = rates(c)
        for k in totals:
            totals[k] += c[k]

    return {
        "evaluation_mode": data.get("evaluation_mode"),
        "overall": rates(totals),
        "per_skill": formatted,
    }


def main() -> int:
    parser = argparse.ArgumentParser(description="Compute skill activation metrics from live trial results.")
    parser.add_argument("--input", "-i", required=True)
    parser.add_argument("--output", "-o")
    args = parser.parse_args()
    out = compute_metrics(Path(args.input))
    txt = json.dumps(out, indent=2)
    if args.output:
        Path(args.output).write_text(txt + "\n", encoding="utf-8")
    else:
        print(txt)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
