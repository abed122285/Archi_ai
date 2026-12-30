#!/usr/bin/env python3
"""Deterministic CLI validator for ARCHI_AI `.plan.json` files."""

from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from archi_ai.cli import validate_main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(validate_main())
