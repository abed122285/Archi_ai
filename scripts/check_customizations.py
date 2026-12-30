#!/usr/bin/env python3
"""Verify Antigravity customizations (.agents/rules, skills, agents, hooks.json)."""

from __future__ import annotations

import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "src"))

from archi_ai.skill_checks import check_customizations  # noqa: E402


def main() -> int:
    result = check_customizations(ROOT)
    print(json.dumps(result, indent=2))
    print(f"[customizations] status={result['status']} stats={result['stats']} errors={len(result['errors'])}", file=sys.stderr)
    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
