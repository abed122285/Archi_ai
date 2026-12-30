#!/usr/bin/env python3
"""Stop hook reminding agent once if a modified .plan.json still has FAIL findings.

Always checks continuationActive and terminationReason to prevent infinite loops.
Never relied upon as the sole quality-control gate (workspace hooks may fail open).
"""

from __future__ import annotations

import json
from pathlib import Path
import sys


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print(json.dumps({"decision": "allow"}))
        return 0

    # Strict loop guard: only trigger once on a normal turn stop
    if payload.get("continuationActive") or payload.get("terminationReason") != "NO_TOOL_CALL":
        print(json.dumps({"decision": "allow"}))
        return 0

    art_dir = payload.get("artifactDirectoryPath")
    if not art_dir:
        print(json.dumps({"decision": "allow"}))
        return 0

    flag = Path(art_dir) / "scratch" / ".archi_pending_plan_fail.json"
    if not flag.exists():
        print(json.dumps({"decision": "allow"}))
        return 0

    try:
        info = json.loads(flag.read_text(encoding="utf-8"))
        flag.unlink()
    except Exception:
        print(json.dumps({"decision": "allow"}))
        return 0

    print(
        json.dumps(
            {
                "decision": "continue",
                "reason": (
                    f"Modified floor plan '{info.get('plan')}' reported validation failures "
                    f"({info.get('summary')}). Re-run `uv run python scripts/validate_plan.py` "
                    "and disclose or resolve all FAIL findings before concluding."
                ),
            }
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
