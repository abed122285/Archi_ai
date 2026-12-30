#!/usr/bin/env python3
"""Render an ARCHI_AI `.plan.json` level to a visual SVG preview."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from archi_ai.rulepacks import load_json  # noqa: E402
from archi_ai.svg_renderer import write_plan_svg  # noqa: E402
from archi_ai.validator import PlanValidator  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Render an ARCHI_AI plan JSON to SVG preview.")
    parser.add_argument("--input", "-i", required=True, help="Input .plan.json path.")
    parser.add_argument("--output", "-o", required=True, help="Output .svg path.")
    parser.add_argument("--level", help="Optional level_id (defaults to lowest index level).")
    parser.add_argument("--skip-validate", action="store_true", help="Render without validation overlay.")
    args = parser.parse_args()

    in_path = Path(args.input)
    if not in_path.exists():
        print(f"Error: input file not found: {in_path}", file=sys.stderr)
        return 2

    plan = load_json(in_path)
    report = None if args.skip_validate else PlanValidator().validate_file(in_path)
    out_path = write_plan_svg(plan, Path(args.output), level_id=args.level, report=report)
    print(
        json.dumps(
            {
                "svg_path": str(out_path),
                "level_id": args.level or sorted(plan["levels"], key=lambda l: l["index"])[0]["id"],
                "validation_status": report.overall_status.value if report else "UNVALIDATED",
            },
            indent=2,
        )
    )
    print(f"[svg] Rendered {out_path}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
