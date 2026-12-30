#!/usr/bin/env python3
"""Optional OR-Tools CP-SAT zoning solver CLI."""

from __future__ import annotations

import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from archi_ai.solver import RoomSpec, solve_rectangular_zoning  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description="Solve rectangular room placement with OR-Tools CP-SAT (integer mm).")
    parser.add_argument("--input", "-i", required=True, help="Solver input JSON specification.")
    parser.add_argument("--output", "-o", help="Optional output JSON path.")
    parser.add_argument("--time-limit", type=float, default=5.0, help="Solver time limit in seconds.")
    args = parser.parse_args()

    in_path = Path(args.input)
    if not in_path.exists():
        print(f"Error: input file not found: {in_path}", file=sys.stderr)
        return 2

    cfg = json.loads(in_path.read_text(encoding="utf-8"))
    specs = [RoomSpec(**r) for r in cfg["rooms"]]
    adjs = [tuple(pair) for pair in cfg.get("adjacencies", [])]
    res = solve_rectangular_zoning(
        envelope_width_mm=int(cfg["envelope_width_mm"]),
        envelope_depth_mm=int(cfg["envelope_depth_mm"]),
        room_specs=specs,
        adjacencies=adjs,
        grid_mm=int(cfg.get("grid_mm", 100)),
        wall_gap_mm=int(cfg.get("wall_gap_mm", 100)),
        time_limit_s=args.time_limit,
    )
    payload = json.dumps(res, indent=2)
    if args.output:
        Path(args.output).write_text(payload + "\n", encoding="utf-8")
    else:
        print(payload)
    print(f"[solver] status={res['status']}", file=sys.stderr)
    return 0 if res["status"] in ("OPTIMAL", "FEASIBLE") else 1


if __name__ == "__main__":
    raise SystemExit(main())
