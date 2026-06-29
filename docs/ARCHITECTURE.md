# Architecture

The OCI AIOps Framework demo is the autonomous operations control plane for an already-instrumented OCI workload. It assumes the application platform emits correlated telemetry similar to the OCTO observability reference platform: APM traces, structured logs, Logging Analytics searches, Monitoring metrics, Events, and SQL/database evidence.

## Logical phases

### Phase 1: Observability foundation

The demo expects operational evidence from:

- OCI Monitoring metrics and alarms
- OCI Logging and Logging Analytics
- OCI Application Performance Monitoring
- OCI Database Management
- OCI Operations Insights
- OCI Events and resource metadata

The local `EvidenceCollector` models these lookups deterministically so the workflow can be tested without OCI credentials.

### Phase 2: Detection and triggering

OCI alarms and events provide the machine-readable trigger. In a live deployment, the preferred routing pattern is:

```text
Alarm or event -> OCI Streaming or OCI Events -> OCI Functions
```

Human notification remains a parallel governance path through Notifications, Slack, email, service desk, or webhook.

### Phase 3: Agent intelligence loop

The agent loop is implemented as separate classes:

- `EvidenceCollector`: gathers related evidence.
- `Detector`: classifies the issue.
- `Planner`: proposes a remediation plan.
- `Evaluator`: applies policy and risk gates.
- `Executor`: performs or dry-runs the action.
- `Verifier`: checks post-action health.
- `Reporter`: generates the incident/RCA/problem-management output.

The `AIOpsOrchestrator` wires those phases together.

### Phase 4: Incident and problem management

Every run emits an `IncidentReport` with:

- incident ID
- classification
- root cause hypothesis
- remediation summary
- problem-management recommendation

This is where future integrations should write to a service desk, knowledge base, Slack thread, or RFNote engagement note.

## Safety boundaries

The default policy is intentionally conservative:

- Low-risk diagnostics can be auto-approved.
- Medium-risk remediation requires human approval.
- High-risk remediation requires human approval.
- Mutating actions are held unless the policy is explicitly changed.

This allows the demo to show autonomous reasoning without encouraging unsafe autonomous mutation.

