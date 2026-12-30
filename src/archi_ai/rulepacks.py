"""Source-traceable rulepack loading and applicability scoping."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from jsonschema import Draft202012Validator


def repo_root() -> Path:
    return Path(__file__).resolve().parents[2]


def data_root() -> Path:
    """Return directory containing schemas/ and rulepacks/ (repo root or bundled wheel data)."""
    repo = repo_root()
    if (repo / "schemas").is_dir() and (repo / "rulepacks").is_dir():
        return repo
    bundled = Path(__file__).resolve().parent / "_data"
    if bundled.is_dir():
        return bundled
    return repo


def load_json(path: Path) -> dict[str, Any]:
    with path.open("r", encoding="utf-8") as fh:
        return json.load(fh)


def load_rulepack(path: Path, schema_path: Path | None = None) -> tuple[dict[str, Any], list[str]]:
    """Load and validate a rulepack JSON file against rulepack.schema.json."""
    if schema_path is None:
        schema_path = data_root() / "schemas" / "rulepack.schema.json"
    schema = load_json(schema_path)
    data = load_json(path)
    validator = Draft202012Validator(schema)
    errors = [f"{'.'.join(str(p) for p in err.path) or '<root>'}: {err.message}" for err in validator.iter_errors(data)]
    return data, errors


def rule_applies(
    rule: dict[str, Any],
    project: dict[str, Any],
    applicability_confirmed: bool,
) -> tuple[bool, str]:
    """Determine whether a rule applies to the given project context.

    Strictly refuses to apply subsidized-housing (e.g. LPA) rules to private
    villas unless program_types explicitly includes the project's program_type
    or wildcards are declared for advisory reference packs.
    """
    proj_jur = str(project.get("jurisdiction", ""))
    proj_typ = str(project.get("typology", ""))
    proj_prog = str(project.get("program_type", ""))

    rule_jur = str(rule.get("jurisdiction", ""))
    if rule_jur not in ("*", "international_reference", proj_jur):
        return False, f"Jurisdiction mismatch (rule={rule_jur}, project={proj_jur})"

    btypes = rule.get("building_types", [])
    if "*" not in btypes and proj_typ not in btypes:
        return False, f"Building type out of scope (rule={btypes}, project={proj_typ})"

    ptypes = rule.get("program_types", [])
    if "*" not in ptypes and proj_prog not in ptypes:
        return False, f"Program type out of scope (rule={ptypes}, project={proj_prog})"

    if rule.get("classification") == "mandatory" and not applicability_confirmed:
        return False, "Rulepack applicability_confirmed is false for mandatory rule"

    return True, "Applicable"
