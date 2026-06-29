from __future__ import annotations

from .models import EvaluationDecision, ExecutionResult, RemediationPlan


class Executor:
    """Executes or dry-runs the approved plan.

    Mutating OCI calls are intentionally not performed unless a future live
    executor is wired in. The demo produces the exact action log that would be
    persisted as incident evidence.
    """

    def __init__(self, dry_run: bool = True) -> None:
        self.dry_run = dry_run

    def execute(self, plan: RemediationPlan, decision: EvaluationDecision) -> ExecutionResult:
        if not decision.approved:
            return ExecutionResult(
                status="blocked",
                dry_run=self.dry_run,
                actions=["Plan blocked by evaluator."],
                details={"reasons": decision.reasons},
            )

        if decision.requires_human:
            return ExecutionResult(
                status="awaiting_approval",
                dry_run=self.dry_run,
                actions=[
                    "Prepared remediation plan for Slack/email/webhook approval.",
                    "No OCI resource mutation was performed.",
                ],
                details={"action_type": plan.action_type, "risk_level": plan.risk_level},
            )

        actions = [f"Executed demo action: {step}" for step in plan.steps]
        return ExecutionResult(
            status="dry_run" if self.dry_run else "executed",
            dry_run=self.dry_run,
            actions=actions,
            details={"action_type": plan.action_type, "blast_radius": plan.blast_radius},
        )

