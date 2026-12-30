"""Tests for optional OR-Tools CP-SAT zoning solver."""

from shapely.geometry import Polygon

from archi_ai.solver import RoomSpec, solve_rectangular_zoning


def test_solver_produces_feasible_non_overlapping_layout() -> None:
    specs = [
        RoomSpec(id="living", name="Living", zone="public", min_width_mm=3600, min_area_m2=20.0, prefer_edge="south"),
        RoomSpec(id="kitchen", name="Kitchen", zone="service", min_width_mm=3000, min_area_m2=12.0),
        RoomSpec(id="bed1", name="Bed 1", zone="private", min_width_mm=3000, min_area_m2=12.0),
        RoomSpec(id="bath", name="Bath", zone="service", min_width_mm=2000, min_area_m2=5.0),
    ]
    res = solve_rectangular_zoning(
        envelope_width_mm=12000,
        envelope_depth_mm=10000,
        room_specs=specs,
        adjacencies=[("living", "kitchen")],
        grid_mm=200,
        wall_gap_mm=200,
        time_limit_s=5.0,
    )
    assert res["status"] in ("OPTIMAL", "FEASIBLE")
    polys = [Polygon([(p[0], p[1]) for p in r["polygon_mm"]]) for r in res["rooms"]]
    for i in range(len(polys)):
        assert polys[i].bounds[0] >= 0
        assert polys[i].bounds[1] >= 0
        assert polys[i].bounds[2] <= 12000
        assert polys[i].bounds[3] <= 10000
        for j in range(i + 1, len(polys)):
            assert polys[i].intersection(polys[j]).area == 0


def test_solver_reports_infeasible_honestly() -> None:
    specs = [
        RoomSpec(id="r1", name="Room 1", zone="public", min_width_mm=5000, min_area_m2=100.0),
        RoomSpec(id="r2", name="Room 2", zone="private", min_width_mm=5000, min_area_m2=100.0),
    ]
    res = solve_rectangular_zoning(
        envelope_width_mm=10000,
        envelope_depth_mm=8000,
        room_specs=specs,
        grid_mm=200,
        wall_gap_mm=200,
    )
    assert res["status"] == "INFEASIBLE"
    assert "rooms" not in res
