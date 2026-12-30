"""Tests verifying Antigravity rules, skills, custom agents, hooks, and trigger evals."""

import json
from pathlib import Path
import subprocess

from archi_ai.rulepacks import load_json
from archi_ai.skill_checks import check_customizations

ROOT = Path(__file__).resolve().parents[1]


def test_all_customizations_valid() -> None:
    res = check_customizations(ROOT)
    assert res["errors"] == [], f"Customization errors: {res['errors']}"
    assert res["status"] == "PASS"
    assert res["stats"]["skills"] == 5
    assert res["stats"]["rules"] == 5
    assert res["stats"]["agents"] == 6
    assert res["stats"]["hooks"] == 4


def test_skill_trigger_evals_cover_all_five_skills() -> None:
    data = load_json(ROOT / "evaluations" / "skill_trigger_evals.json")
    expected = {
        "arch-brief-program",
        "architectural-site-analysis",
        "floorplan-zoning-solver",
        "floorplan-code-validator",
        "cad-dxf-export",
    }
    assert set(data["skills"].keys()) == expected
    for name, block in data["skills"].items():
        assert len(block["should_trigger"]) >= 2, name
        assert len(block["should_not_trigger"]) >= 2, name


def test_stop_hook_prevents_infinite_loop(tmp_path: Path) -> None:
    flag = tmp_path / "scratch" / ".archi_pending_plan_fail.json"
    flag.parent.mkdir(parents=True)
    flag.write_text(json.dumps({"plan": "x.plan.json", "summary": "FAIL=1"}), encoding="utf-8")

    payload = {
        "conversationId": "c1",
        "artifactDirectoryPath": str(tmp_path),
        "terminationReason": "NO_TOOL_CALL",
        "continuationActive": True,
    }
    proc = subprocess.run(
        ["python3", str(ROOT / ".agents" / "hooks" / "stop_validation_gate.py")],
        input=json.dumps(payload),
        capture_output=True,
        text=True,
    )
    assert proc.returncode == 0
    out = json.loads(proc.stdout)
    assert out["decision"] == "allow"
