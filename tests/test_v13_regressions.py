"""Regression tests for ARCHI_AI V1.3 engineering reliability fixes (BUG-005, GAP-004, GAP-005, SVG pills)."""

from __future__ import annotations

import copy
import math
from pathlib import Path
import xml.etree.ElementTree as ET

import ezdxf

from archi_ai.dxf_export import export_plan_dxf
from archi_ai.rulepacks import load_json
from archi_ai.svg_renderer import render_plan_svg
from archi_ai.validator import PlanValidator, _opening_segment_and_swing, _wall_unit_vectors

ROOT = Path(__file__).resolve().parents[1]
R2_PLAN = ROOT / "reports" / "v1.2" / "villa-001-r2" / "04_villa_01_r2.plan.json"


def test_bug005_dxf_hinge_side_face_offset_and_sliding_door_block(tmp_path: Path) -> None:
    plan = load_json(R2_PLAN)
    report = PlanValidator(base_dir=ROOT).validate_dict(plan)

    for lvl_id in ("lvl_gf", "lvl_f1"):
        out = tmp_path / f"{lvl_id}.dxf"
        res = export_plan_dxf(plan, out, level_id=lvl_id, report=report)
        assert res["audit_errors"] == 0

        doc = ezdxf.readfile(str(out))
        msp = doc.modelspace()
        door_inserts = [e for e in msp if e.dxftype() == "INSERT" and e.dxf.name == "DOOR_LEAF_UNIT"]
        sliding_inserts = [e for e in msp if e.dxftype() == "INSERT" and e.dxf.name == "SLIDING_DOOR_UNIT"]
        arch_lines = [e for e in msp if e.dxftype() == "LINE" and e.dxf.layer == "A-DOOR"]

        lvl_walls = {w["id"]: w for w in plan["walls"] if w["level_id"] == lvl_id}
        expected_hinged = [o for o in plan["openings"] if o["level_id"] == lvl_id and o["kind"] == "door"]
        expected_sliding = [o for o in plan["openings"] if o["level_id"] == lvl_id and o["kind"] == "sliding_door"]
        expected_arch = [o for o in plan["openings"] if o["level_id"] == lvl_id and o["kind"] == "archway"]

        assert len(door_inserts) == len(expected_hinged)
        assert len(sliding_inserts) == len(expected_sliding)
        assert len(arch_lines) == len(expected_arch)
        assert all(line.dxf.linetype == "DASHED" for line in arch_lines)

        # Verify each hinged door matches exact hinge endpoint (p0 vs p1), face offset, and xscale sign
        for op in expected_hinged:
            wall = lvl_walls[op["wall_id"]]
            (_, _), (nx, ny), _ = _wall_unit_vectors(wall)
            seg, _, ss = _opening_segment_and_swing(op, wall, {})
            p0, p1 = list(seg.coords)[0], list(seg.coords)[-1]
            ht = float(wall["thickness_mm"]) / 2.0
            side = 1.0 if (ss or 1) >= 0 else -1.0
            hside = op["swing"]["hinge_side"]
            anchor = p1 if hside == "end" else p0
            expected_pt = (anchor[0] + nx * side * ht, anchor[1] + ny * side * ht)

            matched = [
                ins
                for ins in door_inserts
                if math.hypot(ins.dxf.insert.x - expected_pt[0], ins.dxf.insert.y - expected_pt[1]) < 1.0
            ]
            assert len(matched) == 1, f"Door '{op['id']}' (hinge={hside}) not inserted at {expected_pt}"
            ins = matched[0]
            if hside == "end":
                assert ins.dxf.xscale < 0, f"End-hinged door '{op['id']}' must mirror xscale < 0"
            else:
                assert ins.dxf.xscale > 0, f"Start-hinged door '{op['id']}' must have xscale > 0"


def test_bug005_dxf_double_door_emits_two_mirrored_leaves(tmp_path: Path) -> None:
    plan = load_json(ROOT / "examples" / "01_rectangular_plot.plan.json")
    for op in plan["openings"]:
        if op["kind"] == "door" and op.get("swing"):
            op["kind"] = "double_door"
            op["swing"]["hinge_side"] = "double"
            op["width_mm"] = 1400
            target_id = op["id"]
            break
    else:
        raise AssertionError("No door opening found in eval_01")

    out = tmp_path / "double.dxf"
    res = export_plan_dxf(plan, out)
    assert res["audit_errors"] == 0
    doc = ezdxf.readfile(str(out))
    door_inserts = [e for e in doc.modelspace() if e.dxftype() == "INSERT" and e.dxf.name == "DOOR_LEAF_UNIT"]
    expected_doors = sum(1 for o in plan["openings"] if o["kind"] == "door")
    # One double_door adds 2 leaves instead of 1
    assert len(door_inserts) == expected_doors + 2, f"Expected dual leaves for {target_id}"
    assert any(ins.dxf.xscale == 700.0 for ins in door_inserts)
    assert any(ins.dxf.xscale == -700.0 for ins in door_inserts)


def test_gap004_stair_mid_landing_window_clash_warning() -> None:
    plan = load_json(R2_PLAN)
    report = PlanValidator(base_dir=ROOT).validate_dict(plan)
    hits = [f for f in report.findings if f.check_name == "stair_window_clash"]
    hit_ids = {f.object_id for f in hits}
    assert "st_main:op_win_stair_gf_s" in hit_ids
    assert all(f.severity.value == "WARNING" for f in hits)
    assert "st_main:op_win_stair_f1_s" not in hit_ids

    # Raising sill above Z=1600 clears the warning
    fixed = copy.deepcopy(plan)
    for op in fixed["openings"]:
        if op["id"] == "op_win_stair_gf_s":
            op["sill_height_mm"] = 1650
            op["height_mm"] = 900
    rep_fixed = PlanValidator(base_dir=ROOT).validate_dict(fixed)
    assert not any(f.check_name == "stair_window_clash" for f in rep_fixed.findings)


def test_gap005_pocket_door_in_structural_wall_and_short_run() -> None:
    plan = load_json(R2_PLAN)
    report = PlanValidator(base_dir=ROOT).validate_dict(plan)
    hits = [f for f in report.findings if f.check_name == "structural_pocket_door"]
    assert any(f.object_id == "op_door_dressing:w_f1_spine" and f.severity.value == "WARNING" for f in hits)

    # Also test partition sliding door with insufficient retraction run on both sides
    mod = copy.deepcopy(plan)
    for w in mod["walls"]:
        if w["id"] == "w_f1_spine":
            w["wall_type"] = "partition"
            w["thickness_mm"] = 100
    # Add a short partition wall scenario via existing partition wall test
    for op in mod["openings"]:
        if op["id"] == "op_door_dressing":
            op["offset_from_start_mm"] = 300
            # Find total length of wall -> make a short sliding test on w_gf_wet_s instead
            op["wall_id"] = "w_gf_wet_s"
            op["level_id"] = "lvl_gf"
            op["width_mm"] = 1800
            op["offset_from_start_mm"] = 800
    rep2 = PlanValidator(base_dir=ROOT).validate_dict(mod)
    assert any(f.check_name == "structural_pocket_door" and "retraction run" in f.expected for f in rep2.findings)


def test_svg_tight_room_label_pills_do_not_overlap() -> None:
    plan = load_json(R2_PLAN)
    report = PlanValidator(base_dir=ROOT).validate_dict(plan)
    svg_text = render_plan_svg(plan, level_id="lvl_gf", report=report)
    root = ET.fromstring(svg_text)
    ns = {"s": "http://www.w3.org/2000/svg"}
    pills = [
        (
            float(el.attrib["x"]),
            float(el.attrib["y"]),
            float(el.attrib["x"]) + float(el.attrib["width"]),
            float(el.attrib["y"]) + float(el.attrib["height"]),
        )
        for el in root.findall(".//s:rect[@fill-opacity='0.86']", ns)
    ]
    assert len(pills) == sum(1 for r in plan["rooms"] if r["level_id"] == "lvl_gf")
    for i in range(len(pills)):
        ax0, ay0, ax1, ay1 = pills[i]
        for j in range(i + 1, len(pills)):
            bx0, by0, bx1, by1 = pills[j]
            ox = max(0.0, min(ax1, bx1) - max(ax0, bx0))
            oy = max(0.0, min(ay1, by1) - max(ay0, by0))
            assert ox * oy == 0.0, f"SVG room pills {i} and {j} overlap by {ox*oy:.1f} px²"
