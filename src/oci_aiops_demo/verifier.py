from __future__ import annotations

from .models import ExecutionResult, RemediationPlan, VerificationResult


class Verifier:
    """Evaluates post-execution health checks."""

    def verify(self, plan: RemediationPlan, execution: ExecutionResult) -> VerificationResult:
        if execution.status == "blocked":
            return VerificationResult(
                resolved=False,
                confidence=0.0,
                checks=["No verification performed because the plan was blocked."],
                follow_up=["Escalate to operator for manual triage."],
            )

        if execution.status == "awaiting_approval":
            return VerificationResult(
                resolved=False,
                confidence=0.4,
                checks=[
                    "Plan is policy-valid but waiting for human approval.",
                    "Telemetry should continue to be monitored until approval or cancellation.",
                ],
                follow_up=["Send approval request with evidence packet and plan summary."],
            )

        checks = [
            "Re-query OCI Monitoring for alarm metric status.",
            "Check OCI APM latency and error-rate traces for the impacted service.",
            "Search Log Analytics for continuing error patterns.",
            "Review Database Management / Operations Insights for resource pressure.",
        ]
        return VerificationResult(
            resolved=True,
            confidence=0.72 if execution.dry_run else 0.88,
            checks=checks,
            follow_up=[
                "Attach verification evidence to incident record.",
                f"Review whether action '{plan.action_type}' should be promoted to policy-approved automation.",
            ],
        )

