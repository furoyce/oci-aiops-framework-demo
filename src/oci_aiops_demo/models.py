from __future__ import annotations

from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone
from typing import Any


JsonDict = dict[str, Any]


def utc_now() -> str:
    return datetime.now(timezone.utc).isoformat()


def _first_present(data: JsonDict, *keys: str, default: Any = "") -> Any:
    for key in keys:
        value = data.get(key)
        if value not in (None, ""):
            return value
    return default


@dataclass(frozen=True)
class AlarmPayload:
    """Normalized subset of an OCI alarm/event payload."""

    alarm_id: str
    alarm_type: str
    title: str
    severity: str
    compartment_id: str
    namespace: str
    metric_name: str
    dimensions: JsonDict = field(default_factory=dict)
    raw: JsonDict = field(default_factory=dict)

    @classmethod
    def from_dict(cls, payload: JsonDict) -> "AlarmPayload":
        metadata = payload.get("alarmMetaData") or payload.get("alarm_metadata") or {}
        dimensions = payload.get("dimensions") or metadata.get("dimensions") or {}
        query = payload.get("query") or metadata.get("query") or ""
        metric_name = _first_present(
            payload,
            "metricName",
            "metric_name",
            default=metadata.get("metricName") or metadata.get("metric_name") or "",
        )
        if not metric_name and isinstance(query, str):
            metric_name = query.split("[", 1)[0].split(".", 1)[0].strip()

        return cls(
            alarm_id=str(_first_present(payload, "id", "alarmId", "alarm_id", default=metadata.get("id", ""))),
            alarm_type=str(_first_present(payload, "type", "alarmType", "alarm_type", default="UNKNOWN")),
            title=str(_first_present(payload, "title", "displayName", "display_name", default=metadata.get("title", "OCI Alarm"))),
            severity=str(_first_present(payload, "severity", default=metadata.get("severity", "UNKNOWN"))),
            compartment_id=str(
                _first_present(
                    payload,
                    "compartmentId",
                    "compartment_id",
                    default=metadata.get("compartmentId") or metadata.get("compartment_id") or "",
                )
            ),
            namespace=str(_first_present(payload, "namespace", default=metadata.get("namespace", ""))),
            metric_name=str(metric_name),
            dimensions=dict(dimensions) if isinstance(dimensions, dict) else {},
            raw=payload,
        )

    def is_firing(self) -> bool:
        return self.alarm_type.upper() in {"OK_TO_FIRING", "FIRING", "RESET_TO_FIRING"}


@dataclass(frozen=True)
class EvidenceItem:
    source: str
    summary: str
    attributes: JsonDict = field(default_factory=dict)


@dataclass(frozen=True)
class Detection:
    classification: str
    severity: str
    confidence: float
    rationale: str
    evidence: list[EvidenceItem]


@dataclass(frozen=True)
class RemediationPlan:
    action_id: str
    action_type: str
    risk_level: str
    requires_approval: bool
    summary: str
    steps: list[str]
    expected_outcome: str
    blast_radius: str


@dataclass(frozen=True)
class EvaluationDecision:
    approved: bool
    requires_human: bool
    reasons: list[str]
    policy_version: str = "demo-policy-v1"


@dataclass(frozen=True)
class ExecutionResult:
    status: str
    dry_run: bool
    actions: list[str]
    details: JsonDict = field(default_factory=dict)


@dataclass(frozen=True)
class VerificationResult:
    resolved: bool
    confidence: float
    checks: list[str]
    follow_up: list[str]


@dataclass(frozen=True)
class IncidentReport:
    incident_id: str
    created_at: str
    title: str
    summary: str
    root_cause_hypothesis: str
    remediation_summary: str
    problem_management_recommendation: str


@dataclass(frozen=True)
class WorkflowResult:
    alarm: AlarmPayload
    detection: Detection
    plan: RemediationPlan
    evaluation: EvaluationDecision
    execution: ExecutionResult
    verification: VerificationResult
    report: IncidentReport

    def to_dict(self) -> JsonDict:
        return asdict(self)

