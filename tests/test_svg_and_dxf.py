"""Tests for SVG rendering, DXF export, ezdxf audit cleanliness, and export gating."""

from pathlib import Path
import subprocess
import sys
import xml.etree.ElementTree as ET

import ezdxf

from archi_ai.dxf_export import export_plan_dxf
from archi_ai.rulepacks import load_json
from archi_ai.svg_renderer import write_plan_svg
from archi_ai.validator import PlanValidator

ROOT = Path(__file__).resolve().parents[1]


def test_svg_render_well_formed_xml(tmp_path: Path) -> None:
    plan_path = ROOT / "examples" / "01_rectangular_plot.plan.json"
    plan = load_json(plan_path)
    report = PlanValidator(base_dir=ROOT).validate_file(plan_path)
    svg_out = tmp_path / "preview.svg"
    write_plan_svg(plan, svg_out, report=report)
    tree = ET.parse(svg_out)
    assert tree.getroot().tag.endswith("svg")


def test_dxf_export_and_audit_zero_errors(tmp_path: Path) -> None:
    plan_path = ROOT / "examples" / "01_rectangular_plot.plan.json"
    plan = load_json(plan_path)
    report = PlanValidator(base_dir=ROOT).validate_file(plan_path)
    dxf_out = tmp_path / "sc01.dxf"
    res = export_plan_dxf(plan, dxf_out, report=report)
    assert res["audit_errors"] == 0
    assert res["native_dwg_supported"] is False
    assert dxf_out.exists()

    doc = ezdxf.readfile(str(dxf_out))
    assert doc.header["$INSUNITS"] == 4
    auditor = doc.audit()
    assert len(auditor.errors) == 0


def test_export_cli_blocks_failing_plan_without_force_draft(tmp_path: Path) -> None:
    dxf_out = tmp_path / "blocked.dxf"
    proc = subprocess.run(
        [
            sys.executable,
            str(ROOT / "scripts" / "export_dxf.py"),
            "--input",
            str(ROOT / "examples" / "05_deliberate_errors.plan.json"),
            "--output",
            str(dxf_out),
        ],
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 1
    assert not dxf_out.exists()
    assert "BLOCKED" in proc.stdout
