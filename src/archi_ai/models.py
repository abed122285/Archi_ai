"""Shared validation status enums, finding records, and geometry helpers."""

from __future__ import annotations

from dataclasses import asdict, dataclass, field
from enum import StrEnum
import math
from typing import Any


class Status(StrEnum):
    PASS = "PASS"
    FAIL = "FAIL"
    WARNING = "WARNING"
    NOT_CHECKED = "NOT_CHECKED"


class ComplianceStatus(StrEnum):
    GEOMETRY_FAILED = "GEOMETRY_FAILED"
    GEOMETRY_VALID_WITH_UNCHECKED = "GEOMETRY_VALID_WITH_UNCHECKED"
    VERIFIED_AGAINST_ACTIVE_RULES = "VERIFIED_AGAINST_ACTIVE_RULES"


@dataclass
class Finding:
    error_id: str
    severity: Status
    check_name: str
    object_id: str
    coordinates_mm: list[int] | None
    expected: str
    actual: str
    source_rule: str
    remediation: str
    level_id: str | None = None

    def to_dict(self) -> dict[str, Any]:
        data = asdict(self)
        data["severity"] = self.severity.value
        return data


@dataclass
class ValidationReport:
    plan_path: str
    schema_version: str
    project_id: str | None
    overall_status: Status
    compliance_status: ComplianceStatus
    summary: dict[str, int]
    metrics: dict[str, Any]
    findings: list[Finding] = field(default_factory=list)
    rulepack_summary: list[dict[str, Any]] = field(default_factory=list)

    def to_dict(self) -> dict[str, Any]:
        return {
            "plan_path": self.plan_path,
            "schema_version": self.schema_version,
            "project_id": self.project_id,
            "overall_status": self.overall_status.value,
            "compliance_status": self.compliance_status.value,
            "summary": self.summary,
            "metrics": self.metrics,
            "rulepack_summary": self.rulepack_summary,
            "findings": [f.to_dict() for f in self.findings],
        }


def mm2_to_m2(area_mm2: float) -> float:
    """Convert square millimeters to square meters rounded to 2 decimals."""
    return round(area_mm2 / 1_000_000.0, 2)


def dist_mm(p1: list[int] | tuple[float, float], p2: list[int] | tuple[float, float]) -> float:
    return math.hypot(float(p2[0]) - float(p1[0]), float(p2[1]) - float(p1[1]))


def is_int_coord(value: Any) -> bool:
    return isinstance(value, int) and not isinstance(value, bool)
