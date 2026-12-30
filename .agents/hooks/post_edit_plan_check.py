#!/usr/bin/env python3
"""PostToolUse hook running quick validation diagnostics when a .plan.json file is written."""

from __future__ import annotations

import json
from pathlib import Path
import subprocess
import sys


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print(json.dumps({}))
        return 0

    args = payload.get("toolCall", {}).get("args", {})
    target = str(args.get("TargetFile", ""))
    if not target.endswith(".plan.json"):
        print(json.dumps({}))
        return 0

    plan_path = Path(target)
    if not plan_path.exists():
        print(json.dumps({}))
        return 0

    repo_root = Path(__file__).resolve().parents[2]
    validator_script = repo_root / "scripts" / "validate_plan.py"
    venv_py = repo_root / ".venv" / "bin" / "python"
    py_exe = str(venv_py) if venv_py.exists() else sys.executable

    try:
        proc = subprocess.run(
            [py_exe, str(validator_script), "--input", str(plan_path)],
            capture_output=True,
            text=True,
            timeout=10,
        )
        status_line = (proc.stderr or "").strip() or f"exit={proc.returncode}"
        print(f"[archi-post-edit-hook] {plan_path.name}: {status_line}", file=sys.stderr)
        if proc.returncode != 0:
            # Record pending validation failure for Stop hook (single reminder only)
            art_dir = payload.get("artifactDirectoryPath")
            if art_dir:
                flag = Path(art_dir) / "scratch" / ".archi_pending_plan_fail.json"
                flag.parent.mkdir(parents=True, exist_ok=True)
                flag.write_text(json.dumps({"plan": str(plan_path), "summary": status_line}), encoding="utf-8")
        else:
            art_dir = payload.get("artifactDirectoryPath")
            if art_dir:
                flag = Path(art_dir) / "scratch" / ".archi_pending_plan_fail.json"
                if flag.exists():
                    flag.unlink()
    except Exception as exc:
        print(f"[archi-post-edit-hook] skipped (fail-open): {exc}", file=sys.stderr)

    print(json.dumps({}))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
