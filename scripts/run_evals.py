#!/usr/bin/env python3
"""Run reproducible ARCHI_AI evaluation scenarios and report pass/fail assertions."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from archi_ai.dxf_export import export_plan_dxf  # noqa: E402
from archi_ai.rulepacks import load_json  # noqa: E402
from archi_ai.svg_renderer import write_plan_svg  # noqa: E402
from archi_ai.validator import PlanValidator  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Execute ARCHI_AI evaluation scenarios reproducibly.")
    parser.add_argument("--evals", default=str(ROOT / "evaluations" / "evals.json"), help="Path to evals.json")
    parser.add_argument("--out-dir", default=str(ROOT / "outputs" / "evals"), help="Directory for SVG/DXF artifacts")
    args = parser.parse_args()

    eval_data = load_json(Path(args.evals))
    out_dir = Path(args.out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    validator = PlanValidator(base_dir=ROOT)

    results = []
    all_passed = True

    for case in eval_data["scenarios"]:
        cid = case["id"]
        plan_path = ROOT / case["plan_file"]
        report = validator.validate_file(plan_path)
        checks_passed = []
        checks_failed = []

        exp_status = case["expected_overall_status"]
        if report.overall_status.value == exp_status:
            checks_passed.append(f"overall_status == {exp_status}")
        else:
            checks_failed.append(f"expected overall_status={exp_status}, got {report.overall_status.value}")

        fail_names = {f.check_name for f in report.findings if f.severity.value == "FAIL"}
        for req_fail in case.get("must_trigger_fail_checks", []):
            if req_fail in fail_names:
                checks_passed.append(f"triggered FAIL check '{req_fail}'")
            else:
                checks_failed.append(f"missing expected FAIL check '{req_fail}' (got {sorted(fail_names)})")

        for forbidden_fail in case.get("must_not_trigger_fail_checks", []):
            if forbidden_fail not in fail_names:
                checks_passed.append(f"no FAIL check '{forbidden_fail}'")
            else:
                checks_failed.append(f"unexpected FAIL check '{forbidden_fail}'")

        min_fail = case.get("min_fail_count")
        if min_fail is not None:
            if report.summary["FAIL"] >= min_fail:
                checks_passed.append(f"FAIL count >= {min_fail} (actual={report.summary['FAIL']})")
            else:
                checks_failed.append(f"expected FAIL count >= {min_fail}, got {report.summary['FAIL']}")

        if case.get("expect_out_of_scope_rulepack"):
            oos_id = case["expect_out_of_scope_rulepack"]
            match = next((r for r in report.rulepack_summary if r["id"] == oos_id), None)
            if match and match["skipped_out_of_scope"] > 0 and match["applied"] == 0:
                checks_passed.append(f"rulepack '{oos_id}' correctly scoped out")
            else:
                checks_failed.append(f"rulepack '{oos_id}' scoping check failed: {match}")

        # Render SVG preview for every scenario
        plan = load_json(plan_path)
        svg_path = write_plan_svg(plan, out_dir / f"{cid}.svg", report=report)
        dxf_audit = None
        if case.get("export_dxf_if_no_fail") and report.summary["FAIL"] == 0:
            dxf_res = export_plan_dxf(plan, out_dir / f"{cid}.dxf", report=report)
            dxf_audit = dxf_res["audit_errors"]
            if dxf_audit == 0:
                checks_passed.append("DXF audit errors == 0")
            else:
                checks_failed.append(f"DXF audit errors == {dxf_audit}")

        passed = len(checks_failed) == 0
        if not passed:
            all_passed = False

        results.append(
            {
                "id": cid,
                "title": case["title"],
                "passed": passed,
                "overall_status": report.overall_status.value,
                "summary": report.summary,
                "svg_path": str(svg_path.relative_to(ROOT)),
                "dxf_audit_errors": dxf_audit,
                "checks_passed": checks_passed,
                "checks_failed": checks_failed,
            }
        )

    out = {
        "suite": eval_data.get("suite_name"),
        "passed": all_passed,
        "total": len(results),
        "passed_count": sum(1 for r in results if r["passed"]),
        "results": results,
    }
    print(json.dumps(out, indent=2))
    print(f"[evals] passed={out['passed_count']}/{out['total']}", file=sys.stderr)
    return 0 if all_passed else 1


if __name__ == "__main__":
    raise SystemExit(main())
