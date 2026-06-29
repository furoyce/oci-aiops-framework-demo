from __future__ import annotations

from .models import Detection, RemediationPlan


class Planner:
    """Generates a candidate remediation plan for the detector output."""

    def create_plan(self, detection: Detection) -> RemediationPlan:
        if detection.classification == "compute_saturation":
            return RemediationPlan(
                action_id="plan-scale-compute-pool",
                action_type="scale_compute_pool",
                risk_level="medium",
                requires_approval=True,
                summary="Scale the affected stateless compute tier within approved limits after collecting diagnostics.",
                steps=[
                    "Collect related metrics, logs, traces, and recent change events.",
                    "Confirm the resource belongs to an approved stateless service tier.",
                    "Increase compute pool capacity or instance shape within policy limits.",
                    "Verify CPU, latency, and error rate return to normal range.",
                ],
                expected_outcome="Service latency and CPU saturation should fall below alarm threshold.",
                blast_radius="Affected application compute tier only.",
            )

        if detection.classification == "memory_pressure":
            return RemediationPlan(
                action_id="plan-restart-stateless-service",
                action_type="restart_stateless_service",
                risk_level="medium",
                requires_approval=True,
                summary="Restart or recycle the affected stateless service after diagnostics are captured.",
                steps=[
                    "Capture process memory, logs, and APM traces.",
                    "Confirm service is redundant and restart-safe.",
                    "Recycle the unhealthy instance or pod.",
                    "Verify memory pressure and error rate normalize.",
                ],
                expected_outcome="Memory usage drops and request success rate recovers.",
                blast_radius="Single service replica or compute instance.",
            )

        if detection.classification == "database_response_time":
            return RemediationPlan(
                action_id="plan-db-diagnostics",
                action_type="collect_database_diagnostics",
                risk_level="low",
                requires_approval=False,
                summary="Collect DBM and Operations Insights evidence and open a problem-management recommendation.",
                steps=[
                    "Collect top SQL, sessions, waits, and workload trend evidence.",
                    "Correlate APM database spans with DBM SQL diagnostics.",
                    "Prepare DBA-facing recommendation instead of changing database state automatically.",
                ],
                expected_outcome="A DBA-ready evidence packet is produced without risky database mutation.",
                blast_radius="Read-only diagnostic collection.",
            )

        if detection.classification == "security_anomaly":
            return RemediationPlan(
                action_id="plan-security-containment",
                action_type="security_containment_review",
                risk_level="high",
                requires_approval=True,
                summary="Prepare containment steps, require human approval, and attach Cloud Guard/log evidence.",
                steps=[
                    "Collect Cloud Guard, WAF, audit, and host evidence.",
                    "Identify affected resources and potential lateral movement.",
                    "Draft quarantine or policy update steps for approval.",
                ],
                expected_outcome="Security team receives a safe containment plan with evidence.",
                blast_radius="Potentially affected security domain; human approval required.",
            )

        return RemediationPlan(
            action_id="plan-diagnostics-only",
            action_type="collect_diagnostics",
            risk_level="low",
            requires_approval=False,
            summary="Collect additional evidence and create an incident summary for operator review.",
            steps=[
                "Collect metrics, logs, events, traces, SQL state, and topology context.",
                "Summarize likely impact and missing evidence.",
                "Open an incident record for human triage.",
            ],
            expected_outcome="Operators receive an evidence packet and recommended next action.",
            blast_radius="Read-only diagnostic collection.",
        )

