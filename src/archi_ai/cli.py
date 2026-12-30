"""Command-line entrypoints for ARCHI_AI."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

from .validator import PlanValidator


def validate_main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        description="Validate an ARCHI_AI .plan.json file deterministically (JSON stdout, diagnostics stderr)."
    )
    parser.add_argument("--input", "-i", required=True, help="Path to .plan.json file.")
    parser.add_argument("--output", "-o", help="Optional file path to write JSON report.")
    parser.add_argument(
        "--require-no-unchecked",
        action="store_true",
        help="Exit non-zero if any NOT_CHECKED items remain (strict compliance gate).",
    )
    args = parser.parse_args(argv)

    plan_path = Path(args.input)
    if not plan_path.exists():
        print(f"Error: input file not found: {plan_path}", file=sys.stderr)
        return 2

    try:
        report = PlanValidator().validate_file(plan_path)
    except (json.JSONDecodeError, OSError) as exc:
        print(f"Error: failed to read/parse plan JSON: {exc}", file=sys.stderr)
        return 2

    payload = json.dumps(report.to_dict(), indent=2, ensure_ascii=False)
    if args.output:
        Path(args.output).write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)

    print(
        f"[validate] {plan_path.name}: overall={report.overall_status.value} "
        f"compliance={report.compliance_status.value} "
        f"FAIL={report.summary['FAIL']} WARN={report.summary['WARNING']} "
        f"NOT_CHECKED={report.summary['NOT_CHECKED']}",
        file=sys.stderr,
    )

    if report.summary["FAIL"] > 0:
        return 1
    if args.require_no_unchecked and report.summary["NOT_CHECKED"] > 0:
        return 1
    return 0
