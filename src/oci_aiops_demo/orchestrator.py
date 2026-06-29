from __future__ import annotations

from .collector import EvidenceCollector
from .detector import Detector
from .evaluator import Evaluator, Policy
from .executor import Executor
from .models import AlarmPayload, WorkflowResult
from .planner import Planner
from .reporter import Reporter
from .verifier import Verifier


class AIOpsOrchestrator:
    """Coordinates the OCI AIOps workflow from alarm payload to RCA report."""

    def __init__(self, *, dry_run: bool = True, policy: Policy | None = None) -> None:
        self.collector = EvidenceCollector()
        self.detector = Detector()
        self.planner = Planner()
        self.evaluator = Evaluator(policy)
        self.executor = Executor(dry_run=dry_run)
        self.verifier = Verifier()
        self.reporter = Reporter()

    def run(self, payload: dict) -> WorkflowResult:
        alarm = AlarmPayload.from_dict(payload)
        evidence = self.collector.collect(alarm)
        detection = self.detector.classify(alarm, evidence)
        plan = self.planner.create_plan(detection)
        decision = self.evaluator.evaluate(detection, plan)
        execution = self.executor.execute(plan, decision)
        verification = self.verifier.verify(plan, execution)
        report = self.reporter.create_report(alarm, detection, plan, decision, execution, verification)
        return WorkflowResult(
            alarm=alarm,
            detection=detection,
            plan=plan,
            evaluation=decision,
            execution=execution,
            verification=verification,
            report=report,
        )

