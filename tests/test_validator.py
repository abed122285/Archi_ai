"""Deterministic validator tests covering valid plans, deliberate errors, and rulepack scoping."""

import copy
from pathlib import Path

from archi_ai.models import Status
from archi_ai.rulepacks import load_json
from archi_ai.validator import PlanValidator

ROOT = Path(__file__).resolve().parents[1]


def test_valid_scenarios_have_zero_fail_and_honest_not_checked() -> None:
    v = PlanValidator(base_dir=ROOT)
    for fname in (
        "01_rectangular_plot.plan.json",
        "02_narrow_plot.plan.json",
        "03_sloped_terrain.plan.json",
        "04_two_storey_villa.plan.json",
    ):
        report = v.validate_file(ROOT / "examples" / fname)
        fails = [f.to_dict() for f in report.findings if f.severity == Status.FAIL]
        assert fails == [], f"{fname} had unexpected FAIL findings: {fails}"
        assert report.overall_status == Status.NOT_CHECKED
        assert report.summary["NOT_CHECKED"] > 0


def test_deliberate_errors_caught_with_structured_fields() -> None:
    v = PlanValidator(base_dir=ROOT)
    report = v.validate_file(ROOT / "examples" / "05_deliberate_errors.plan.json")
    assert report.overall_status == Status.FAIL
    fail_checks = {f.check_name for f in report.findings if f.severity == Status.FAIL}
    expected = {
        "unique_ids",
        "polygon_validity",
        "site_containment",
        "room_overlap",
        "opening_wall_host",
        "door_swing_clearance",
        "circulation_connectivity",
        "level_consistency",
    }
    assert expected.issubset(fail_checks), f"Missing checks: {expected - fail_checks}"
    for f in report.findings:
        if f.severity == Status.FAIL:
            assert f.error_id.startswith("ERR-")
            assert f.object_id
            assert f.expected
            assert f.actual
            assert f.source_rule
            assert f.remediation


def test_lpa_rules_not_applied_to_private_villa() -> None:
    v = PlanValidator(base_dir=ROOT)
    report = v.validate_file(ROOT / "examples" / "04_two_storey_villa.plan.json")
    lpa = next(r for r in report.rulepack_summary if r["id"] == "dz-lpa-2018")
    assert lpa["applied"] == 0
    assert lpa["skipped_out_of_scope"] == 4


def test_lpa_rules_do_apply_to_confirmed_lpa_apartment() -> None:
    plan = load_json(ROOT / "examples" / "01_rectangular_plot.plan.json")
    lpa_plan = copy.deepcopy(plan)
    lpa_plan["project"]["typology"] = "apartment"
    lpa_plan["project"]["program_type"] = "subsidized_apartment_lpa"
    lpa_plan["rulepacks"] = [
        {"id": "dz-lpa-2018", "path": "rulepacks/dz-lpa-2018.json", "version": "1.0.0", "applicability_confirmed": True}
    ]
    # Shrink bathroom below 4.0 m2 to verify Art. 42 catches it
    for rm in lpa_plan["rooms"]:
        if rm["id"] == "rm_bath":
            rm["polygon_mm"] = [[7100, 7500], [8300, 7500], [8300, 9900], [7100, 9900], [7100, 7500]]  # 2.88 m2
    report = PlanValidator(base_dir=ROOT).validate_dict(lpa_plan, plan_dir=ROOT / "examples")
    lpa_fails = [f for f in report.findings if f.severity == Status.FAIL and "Art. 42" in f.source_rule]
    assert len(lpa_fails) == 1
    # Art. 49 must stay NOT_CHECKED (unverified primary PDF text)
    art49_nc = [f for f in report.findings if f.severity == Status.NOT_CHECKED and f.object_id == "LPA-ART49"]
    assert len(art49_nc) == 1


def test_float_coordinates_rejected_by_schema() -> None:
    plan = load_json(ROOT / "examples" / "01_rectangular_plot.plan.json")
    bad = copy.deepcopy(plan)
    bad["rooms"][0]["polygon_mm"][0][0] = 2100.5
    report = PlanValidator(base_dir=ROOT).validate_dict(bad)
    assert report.overall_status == Status.FAIL
    assert any(f.check_name == "schema_validity" for f in report.findings)
