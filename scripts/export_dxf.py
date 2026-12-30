#!/usr/bin/env python3
"""Export a validated ARCHI_AI `.plan.json` level to audited millimeter DXF (ezdxf)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from archi_ai.dxf_export import export_plan_dxf  # noqa: E402
from archi_ai.rulepacks import load_json  # noqa: E402
from archi_ai.validator import PlanValidator  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Export a validated ARCHI_AI plan JSON to editable DXF (NOT native DWG) and audit it."
    )
    parser.add_argument("--input", "-i", required=True, help="Input .plan.json path.")
    parser.add_argument("--output", "-o", required=True, help="Output .dxf path.")
    parser.add_argument("--level", help="Optional level_id (defaults to lowest index level).")
    parser.add_argument(
        "--force-draft",
        action="store_true",
        help="Allow exporting a FAIL plan with a mandatory DRAFT - UNVALIDATED watermark.",
    )
    args = parser.parse_args()

    in_path = Path(args.input)
    if not in_path.exists():
        print(f"Error: input file not found: {in_path}", file=sys.stderr)
        return 2

    report = PlanValidator().validate_file(in_path)
    if report.summary["FAIL"] > 0 and not args.force_draft:
        print(
            json.dumps(
                {
                    "status": "BLOCKED",
                    "reason": "Plan has validation FAIL findings. Fix geometry or pass --force-draft.",
                    "fail_count": report.summary["FAIL"],
                },
                indent=2,
            )
        )
        print(f"[dxf] Export blocked: {report.summary['FAIL']} FAIL findings.", file=sys.stderr)
        return 1

    plan = load_json(in_path)
    result = export_plan_dxf(
        plan,
        Path(args.output),
        level_id=args.level,
        report=report,
        draft_watermark=(report.summary["FAIL"] > 0 and args.force_draft),
    )
    print(json.dumps(result, indent=2))
    print(
        f"[dxf] Exported {result['dxf_path']} | entities={result['entity_count']} | audit_errors={result['audit_errors']}",
        file=sys.stderr,
    )
    return 1 if result["audit_errors"] > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
