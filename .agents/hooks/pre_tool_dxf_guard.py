#!/usr/bin/env python3
"""PreToolUse guard for scripts/export_dxf.py commands.

Advisory guardrail only (workspace PreToolUse hooks fail open on error).
The primary hard block lives inside scripts/export_dxf.py itself.
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
from pathlib import Path

INPUT_FLAG_RE = re.compile(r"(?:--input|-i)\s+['\"]?([^\s'\"]+)['\"]?")


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print(json.dumps({"decision": "allow"}))
        return 0

    args = payload.get("toolCall", {}).get("args", {})
    cmd = str(args.get("CommandLine", ""))
    if "export_dxf.py" not in cmd or "--force-draft" in cmd:
        print(json.dumps({"decision": "allow"}))
        return 0

    match = INPUT_FLAG_RE.search(cmd)
    if not match:
        print(json.dumps({"decision": "allow"}))
        return 0

    cwd = Path(payload.get("cwd") or Path(__file__).resolve().parents[2])
    plan_arg = Path(match.group(1))
    plan_path = plan_arg if plan_arg.is_absolute() else (cwd / plan_arg)
    repo_root = Path(__file__).resolve().parents[2]
    validator_script = repo_root / "scripts" / "validate_plan.py"
    venv_py = repo_root / ".venv" / "bin" / "python"
    py_exe = str(venv_py) if venv_py.exists() else sys.executable

    if not plan_path.exists() or not validator_script.exists():
        print(json.dumps({"decision": "allow"}))
        return 0

    proc = subprocess.run(
        [py_exe, str(validator_script), "--input", str(plan_path)],
        capture_output=True,
        text=True,
        timeout=8,
    )
    if proc.returncode != 0:
        print(
            json.dumps(
                {
                    "decision": "deny",
                    "reason": (
                        f"ARCHI_AI DXF export guard blocked export of '{plan_path.name}' "
                        f"(validator exit {proc.returncode}). Fix FAIL findings or pass --force-draft."
                    ),
                }
            )
        )
        return 0

    print(json.dumps({"decision": "allow"}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
