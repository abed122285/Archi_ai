"""Schema validity tests for plan, brief, and rulepack JSON Schemas."""

from pathlib import Path
from jsonschema import Draft202012Validator

from archi_ai.rulepacks import load_json, load_rulepack

ROOT = Path(__file__).resolve().parents[1]


def test_plan_schema_is_valid_draft_2020_12() -> None:
    schema = load_json(ROOT / "schemas" / "plan.schema.json")
    Draft202012Validator.check_schema(schema)


def test_brief_schema_and_villa001_brief_valid() -> None:
    schema = load_json(ROOT / "schemas" / "brief.schema.json")
    Draft202012Validator.check_schema(schema)
    brief = load_json(ROOT / "benchmarks" / "villa-001" / "brief.json")
    assert list(Draft202012Validator(schema).iter_errors(brief)) == []


def test_all_rulepacks_valid_against_schema() -> None:
    rp_files = sorted((ROOT / "rulepacks").glob("*.json"))
    assert len(rp_files) == 5
    for rp_file in rp_files:
        _, errs = load_rulepack(rp_file, schema_path=ROOT / "schemas" / "rulepack.schema.json")
        assert errs == [], f"Schema errors in {rp_file.name}: {errs}"
