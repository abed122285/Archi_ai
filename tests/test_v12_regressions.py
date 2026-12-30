"""Regression tests for V1.2 fixes: BUG-001..004 and GAP-001..003."""

from pathlib import Path

import ezdxf

from archi_ai.dxf_export import export_plan_dxf
from archi_ai.models import Status
from archi_ai.rulepacks import load_json
from archi_ai.skill_checks import check_customizations
from archi_ai.svg_renderer import render_plan_svg
from archi_ai.validator import PlanValidator

ROOT = Path(__file__).resolve().parents[1]
V11_CANDIDATE = ROOT / "reports" / "v1.1" / "villa-001-e2e" / "04_villa_01_candidate.plan.json"


def test_bug001_rejects_deprecated_agent_tools(tmp_path: Path) -> None:
    (tmp_path / "AGENTS.md").write_text("# Test\n", encoding="utf-8")
    ag_dir = tmp_path / ".agents" / "agents"
    ag_dir.mkdir(parents=True)
    (ag_dir / "bad.md").write_text(
        "---\nname: bad\ndescription: test\ntools:\n  - read_file\n---\n# Bad\n",
        encoding="utf-8",
    )
    res = check_customizations(tmp_path)
    assert res["status"] == "FAIL"
    assert any("read_file" in e for e in res["errors"])


def test_bug002_and_gaps_on_real_v11_villa001() -> None:
    if not V11_CANDIDATE.exists():
        return
    report = PlanValidator(base_dir=ROOT).validate_file(V11_CANDIDATE)

    # BUG-002 fixed: no cross-level door swing clash warning between lvl_gf and lvl_f1
    cross_lvl_swings = [
        f for f in report.findings
        if f.check_name == "door_swing_clearance" and "op_door_wc_gf:op_door_bath_f1" in f.object_id
    ]
    assert cross_lvl_swings == [], f"Cross-level false positive returned: {cross_lvl_swings}"

    # GAP-001 caught: console blocking archway op_arch_foyer_hall
    arch_fails = [f for f in report.findings if f.check_name == "opening_passage_clearance" and f.severity == Status.FAIL]
    assert any("op_arch_foyer_hall" in f.object_id for f in arch_fails)

    # GAP-002 caught: tight stairwell landing margin on st_main
    landing_warns = [f for f in report.findings if f.check_name == "stair_landing_clearance"]
    assert any(f.object_id == "st_main" for f in landing_warns)

    # GAP-003 caught: hanging upper exterior walls lacking lower structural wall support
    load_warns = [f for f in report.findings if f.check_name == "structural_load_path"]
    load_ids = {f.object_id for f in load_warns}
    assert "w_f1_ext_s_east" in load_ids
    assert "w_f1_ext_n_master" in load_ids
    assert "w_f1_ext_w_bed2" in load_ids


def test_bug003_svg_no_square_caps_and_level_scoped_markers() -> None:
    if not V11_CANDIDATE.exists():
        return
    plan = load_json(V11_CANDIDATE)
    report = PlanValidator(base_dir=ROOT).validate_file(V11_CANDIDATE)
    svg_gf = render_plan_svg(plan, level_id="lvl_gf", report=report)
    assert 'stroke-linecap="square"' not in svg_gf
    # Upper-floor structural_load_path warning must NOT appear on GF SVG
    gf_markers = svg_gf.count('text-anchor="middle">!</text>')
    f1_svg = render_plan_svg(plan, level_id="lvl_f1", report=report)
    f1_markers = f1_svg.count('text-anchor="middle">!</text>')
    expected_gf = sum(
        1 for f in report.findings
        if f.level_id == "lvl_gf" and f.coordinates_mm and f.severity.value in ("FAIL", "WARNING")
    )
    expected_f1 = sum(
        1 for f in report.findings
        if f.level_id == "lvl_f1" and f.coordinates_mm and f.severity.value in ("FAIL", "WARNING")
    )
    assert gf_markers == expected_gf
    assert f1_markers == expected_f1
    # GF has the red FAIL marker (console blocking archway); F1 must have zero red FAIL markers
    assert "#D32F2F" in svg_gf
    assert "#D32F2F" not in f1_svg


def test_bug004_dxf_uses_truetype_and_ascii_title(tmp_path: Path) -> None:
    if not V11_CANDIDATE.exists():
        return
    plan = load_json(V11_CANDIDATE)
    report = PlanValidator(base_dir=ROOT).validate_file(V11_CANDIDATE)
    dxf_out = tmp_path / "v12_check.dxf"
    res = export_plan_dxf(plan, dxf_out, level_id="lvl_gf", report=report)
    assert res["audit_errors"] == 0
    doc = ezdxf.readfile(str(dxf_out))
    assert doc.styles.get("ARCHI_TXT").dxf.font.lower() == "arial.ttf"
    for txt in doc.modelspace().query("TEXT"):
        assert "\u2014" not in txt.dxf.text
