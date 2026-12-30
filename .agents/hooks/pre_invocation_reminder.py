#!/usr/bin/env python3
"""Debounced PreInvocation hook reminding the agent of ARCHI_AI core gates once per turn."""

from __future__ import annotations

import json
from pathlib import Path
import sys


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        print(json.dumps({}))
        return 0

    if payload.get("invocationNum", 0) != 0:
        print(json.dumps({}))
        return 0

    conv_id = str(payload.get("conversationId", "default"))
    art_dir = payload.get("artifactDirectoryPath")
    state_file = (Path(art_dir) / "scratch" / ".archi_hook_state.json") if art_dir else None

    if state_file:
        try:
            state = json.loads(state_file.read_text(encoding="utf-8")) if state_file.exists() else {}
        except Exception:
            state = {}
        if state.get(conv_id) == "reminded":
            print(json.dumps({}))
            return 0
        state[conv_id] = "reminded"
        try:
            state_file.parent.mkdir(parents=True, exist_ok=True)
            state_file.write_text(json.dumps(state), encoding="utf-8")
        except Exception:
            pass

    out = {
        "injectSteps": [
            {
                "systemMessage": {
                    "systemMessage": (
                        "ARCHI_AI quality reminder: Workspace hooks may fail open. "
                        "Run `uv run python scripts/validate_plan.py --input <file>` independently "
                        "before reporting any `.plan.json` or `.dxf` as verified, keep units in "
                        "integer mm, and never mark `NOT_CHECKED` items as `PASS`."
                    )
                }
            }
        ],
        "terminationBehavior": "",
    }
    print(json.dumps(out))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
