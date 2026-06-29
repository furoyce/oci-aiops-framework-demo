<p align="center">
  <img src="https://royce-fu.com/images/posts/notebooklm/oci-ai-ops-framework-for-cloud-operation-autonomous-resilience.png" alt="OCI AIOps Framework infographic overview" width="100%">
</p>

<h1 align="center">OCI AIOps Framework Demo</h1>

<p align="center">
  <strong>Autonomous resilience for OCI cloud operations: sense, decide, act, verify, and learn.</strong>
</p>

<p align="center">
  <a href="#business-value">Business Value</a> |
  <a href="#demo-storyline">Demo Storyline</a> |
  <a href="#quick-start">Quick Start</a> |
  <a href="#reference-architecture">Architecture</a> |
  <a href="#oci-deployment-path">Deploy on OCI</a>
</p>

<p align="center">
  <a href="https://www.oracle.com/cloud/"><img alt="OCI" src="https://img.shields.io/badge/OCI-AIOps-F80000?style=for-the-badge"></a>
  <a href="https://royce-fu.com/blog/oci-ai-ops-framework-for-cloud-operation-autonomous-resilience/"><img alt="Autonomous resilience" src="https://img.shields.io/badge/autonomous-resilience-2E7D32?style=for-the-badge"></a>
  <a href="#safety-and-governance"><img alt="Dry-run safe" src="https://img.shields.io/badge/safety-dry--run%20default-1F7A8C?style=for-the-badge"></a>
  <a href="https://github.com/adibirzu/octo-observability-demo"><img alt="OCTO observability demo" src="https://img.shields.io/badge/source-OCTO%20observability-5D6B98?style=for-the-badge"></a>
  <a href="#quick-start"><img alt="Python" src="https://img.shields.io/badge/python-3.11+-155EEF?style=for-the-badge"></a>
</p>

## Business Value

The OCI AIOps Framework Demo shows how cloud operations can move from alert handling to autonomous resilience. The business objective is not to replace operations teams. It is to compress the time between signal, understanding, action, and learning while keeping governance and human approval in the workflow.

AI Ops turns observability into a decision system:

| Business outcome | Why it matters | What this demo proves |
| --- | --- | --- |
| Lower mean time to resolution | Operators spend less time assembling context across consoles, logs, metrics, traces, and database signals. | An alarm payload is enriched into correlated evidence, classified, and converted into a remediation plan. |
| Faster incident triage | Teams need a shared incident story before they can act confidently. | The agent loop produces a timeline, impact summary, action log, and RCA-style report. |
| Safer automation | Enterprises need automation that understands risk, approval, and blast radius. | Evaluators gate remediation plans before execution and hold risky actions for human approval. |
| Reduced alert fatigue | More alerts do not create better operations unless the system can distinguish noise from action. | The detector classifies operational conditions before planning a response. |
| Better capacity decisions | CPU, memory, database waits, and application latency are business signals when correlated correctly. | The workflow connects infrastructure symptoms with application and database evidence. |
| Continuous operational learning | Incidents should improve future detection, runbooks, and policy. | The final report feeds incident management, problem management, and knowledge feedback. |

The framework positions OCI Observability and Management services as the data and workflow foundation for AI-assisted operations. Agents reason over the evidence, evaluators enforce policy, and human experts stay in control of high-risk or business-impacting change.

## Demo Storyline

This repository is a focused demo scaffold for an OCI AIOps control plane. It is based on two public anchors:

- [OCI AI Ops framework for Cloud Operation Autonomous Resilience](https://royce-fu.com/blog/oci-ai-ops-framework-for-cloud-operation-autonomous-resilience/)
- [adibirzu/octo-observability-demo](https://github.com/adibirzu/octo-observability-demo), an end-to-end OCI observability reference platform

The demo does not clone the full OCTO platform. It adds the AIOps decision layer that can sit beside an instrumented workload and act on telemetry from OCI Monitoring, Events, Streaming, APM, Log Analytics, Database Management, Operations Insights, and related systems.

```mermaid
flowchart LR
    A["OCI telemetry<br/>metrics, logs, events, traces, SQL"] --> B["OCI Monitoring<br/>alarms and events"]
    B --> C["OCI Streaming or Events<br/>event pipeline"]
    C --> D["OCI Functions<br/>AIOps agent entrypoint"]
    D --> E["Collect<br/>correlate evidence"]
    E --> F["Detect<br/>classify condition"]
    F --> G["Plan<br/>propose remediation"]
    G --> H["Evaluate<br/>policy and risk"]
    H --> I{"Approved?"}
    I -- "human approval required" --> J["Slack, email, webhook<br/>approval path"]
    I -- "approved" --> K["Execute<br/>dry-run or controlled action"]
    J --> K
    K --> L["Verify<br/>post-action telemetry"]
    L --> M["Incident and RCA<br/>problem feedback"]
    M --> E
```

The local workflow is dry-run by default. Medium-risk and high-risk plans stop at the approval gate. Read-only diagnostics can be auto-approved by the demo policy.

## What This Demo Shows

The demo follows the operating phases from the OCI AIOps architecture:

| Phase | Purpose | Demo components |
| --- | --- | --- |
| 1. Observability foundation | Collect metrics, logs, events, traces, SQL data, and resource context. | `EvidenceCollector`, sample OCI alarm payloads, simulated evidence. |
| 2. Triggering and orchestration | Route operational signals into an agent workflow. | OCI Monitoring alarm shape, OCI Events/Streaming path, Functions handler. |
| 3. Autonomous agent loop | Detect the issue, generate a plan, and evaluate the plan before action. | `Detector`, `Planner`, `Evaluator`, `Orchestrator`. |
| 4. Controlled execution and verification | Execute approved remediation and prove whether it worked. | `Executor`, `Verifier`, dry-run action log. |
| 5. Incident and problem management | Produce incident summary, RCA, and feedback for future operations. | `IncidentReporter`, RCA-style workflow output. |

## Quick Start

Run the local dry-run workflow without OCI access:

```bash
cd oci-aiops-framework-demo
make test
make simulate
make simulate-db
```

Expected results:

- The sample compute alarm is classified as `compute_saturation`, produces a `scale_compute_pool` plan, and stops at the human approval gate.
- The sample database alarm produces read-only database diagnostics and an RCA-style report.

## Reference Architecture

The intended OCI service flow is:

```text
OCI Monitoring / Events / Log Analytics / APM / DBM / OPSI signals
  -> OCI Events or OCI Streaming
  -> OCI Functions aiops-agent
  -> Collector / Detector / Planner / Evaluator / Executor / Verifier
  -> Notifications / Slack / Email / Incident record
  -> RCA and problem-management feedback
```

The architecture emphasizes four design principles:

| Principle | Design implication |
| --- | --- |
| Observability first | Agents need reliable evidence from infrastructure, application, database, security, and SQL signals before they can make useful decisions. |
| Event-driven control plane | Alarms and events should route machine-readable payloads into OCI Streaming, OCI Events, or OCI Functions, not only into human notification channels. |
| Evaluated autonomy | Every proposed action should pass through policy, risk, confidence, and blast-radius checks before execution. |
| Human-in-the-loop governance | Slack, email, webhook approval, and incident workflows are first-class control points for production operations. |

## Repository Layout

```text
oci-aiops-framework-demo/
|-- src/oci_aiops_demo/          Python agent-loop package
|-- functions/aiops-agent/       OCI Functions handler wrapper
|-- infra/terraform/             OCI reference infrastructure
|-- samples/alarms/              Sample OCI alarm payloads
|-- docs/                        Architecture and runbook notes
|-- tests/                       Local unit tests
|-- env.template                 Demo environment template
|-- Makefile                     Local workflow targets
`-- pyproject.toml
```

## Technical Implementation

The codebase models the agent loop as small, testable components:

| Component | Responsibility |
| --- | --- |
| `EvidenceCollector` | Normalizes the alarm payload and gathers related operational evidence. |
| `Detector` | Classifies the operational condition, such as compute saturation or database response-time degradation. |
| `Planner` | Generates a remediation plan with actions, expected outcome, risk, and approval requirements. |
| `Evaluator` | Checks plan confidence, policy, risk, blast radius, and whether human approval is needed. |
| `Executor` | Executes the approved plan or records the dry-run action log. |
| `Verifier` | Compares post-action telemetry with the desired state. |
| `IncidentReporter` | Produces the incident timeline, RCA summary, and problem-management recommendation. |
| `Orchestrator` | Coordinates the full workflow from alarm payload to report. |

## OCI Deployment Path

The Terraform reference stack under `infra/terraform/` creates the control-plane skeleton:

- OCI Streaming stream pool and stream
- OCI Notifications topic
- OCI Monitoring sample alarm
- Optional OCI Functions application/function and Events rule

The OCI Function directory needs a copy of the local Python package before `fn build`:

```bash
make function-package
cd functions/aiops-agent
fn build
fn deploy --app oci-aiops-framework-demo
```

The function reads an OCI alarm or event payload from stdin/request body and returns the full workflow result as JSON.

## Safety and Governance

This demo is intentionally conservative:

- `OCI_AI_OPS_DRY_RUN=true` by default.
- Mutating actions such as compute scaling, restarts, and security containment require human approval.
- Database response-time incidents collect diagnostics instead of changing database state.
- The executor records the exact action log that would be attached to an incident.
- The evaluator makes approval decisions explicit so the operator can see why a plan was allowed, blocked, or held.

This matches the framework design principle: autonomous resilience requires evaluators, policy gates, and human-in-the-loop controls.

## Integration Roadmap

1. Replace the deterministic `EvidenceCollector` with live OCI clients for Monitoring, APM, Logging Analytics, Database Management, Operations Insights, and Resource Analytics.
2. Add a persistence adapter for incident records, RCA reports, and problem-management artifacts.
3. Add a Slack, email, or webhook approval callback that can resume approved plans.
4. Add a live executor for one bounded low-risk action, such as read-only diagnostics or limited instance-pool scaling.
5. Add OpenTelemetry or OCI APM export around each phase of the agent loop.
6. Add third-party observability and security integrations through OCI Streaming or API-based ingestion for tools such as Datadog, Dynatrace, New Relic, SIEM, and SOAR platforms.

## Source Alignment

- Business and architecture narrative: [OCI AI Ops framework for Cloud Operation Autonomous Resilience](https://royce-fu.com/blog/oci-ai-ops-framework-for-cloud-operation-autonomous-resilience/)
- Observability workload reference: [adibirzu/octo-observability-demo](https://github.com/adibirzu/octo-observability-demo)
