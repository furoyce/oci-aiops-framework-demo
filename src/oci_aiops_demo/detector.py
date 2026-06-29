from __future__ import annotations

from .models import AlarmPayload, Detection, EvidenceItem


class Detector:
    """Classifies the operational condition represented by the alarm."""

    def classify(self, alarm: AlarmPayload, evidence: list[EvidenceItem]) -> Detection:
        text = " ".join(
            [
                alarm.title,
                alarm.metric_name,
                alarm.namespace,
                " ".join(str(value) for value in alarm.dimensions.values()),
            ]
        ).lower()

        if not alarm.is_firing():
            return Detection(
                classification="non_actionable_alarm_state",
                severity="info",
                confidence=0.99,
                rationale=f"Alarm state '{alarm.alarm_type}' is not a firing transition.",
                evidence=evidence,
            )

        if "cpu" in text or "processor" in text:
            classification = "compute_saturation"
            rationale = "CPU-related alarm indicates compute saturation or runaway workload pressure."
            confidence = 0.86
        elif "memory" in text or "oom" in text:
            classification = "memory_pressure"
            rationale = "Memory-related signal indicates capacity pressure or leak behavior."
            confidence = 0.84
        elif "database" in text or "db" in text or "sql" in text:
            classification = "database_response_time"
            rationale = "Database-related signal requires SQL, session, and wait-event correlation."
            confidence = 0.82
        elif "error" in text or "latency" in text or "timeout" in text:
            classification = "application_degradation"
            rationale = "Application error or latency signal indicates degraded service behavior."
            confidence = 0.8
        elif "security" in text or "cloud guard" in text or "threat" in text:
            classification = "security_anomaly"
            rationale = "Security signal should be evaluated through Cloud Guard and log evidence."
            confidence = 0.78
        else:
            classification = "generic_operational_incident"
            rationale = "Alarm is firing but does not map to a specialized detector yet."
            confidence = 0.65

        return Detection(
            classification=classification,
            severity=alarm.severity.lower() if alarm.severity else "warning",
            confidence=confidence,
            rationale=rationale,
            evidence=evidence,
        )

