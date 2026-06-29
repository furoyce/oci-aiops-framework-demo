# Runbook

## Local dry run

```bash
cd oci-aiops-framework-demo
make test
make simulate
```

Expected outcome:

- Detection classification: `compute_saturation`
- Plan: `scale_compute_pool`
- Evaluation: human approval required
- Execution: `awaiting_approval`
- RCA-style incident report is generated

## Database diagnostic dry run

```bash
make simulate-db
```

Expected outcome:

- Detection classification: `database_response_time`
- Plan: `collect_database_diagnostics`
- Evaluation: auto-approved read-only diagnostics
- Execution: `dry_run`
- Verification: simulated resolution evidence

## Package OCI Function

```bash
make function-package
cd functions/aiops-agent
fn build
```

## Deploy Terraform control plane

```bash
cd infra/terraform
terraform init
terraform apply \
  -var region=us-ashburn-1 \
  -var compartment_id=ocid1.compartment.oc1..example
```

To enable the function resource and event rule, also provide:

```bash
terraform apply \
  -var region=us-ashburn-1 \
  -var compartment_id=ocid1.compartment.oc1..example \
  -var 'subnet_ids=["ocid1.subnet.oc1..example"]' \
  -var function_image='iad.ocir.io/example/oci-aiops/aiops-agent:0.0.1'
```

## Production hardening checklist

- Add IAM policies with least privilege for each OCI API call.
- Store all secrets in OCI Vault.
- Emit APM spans around every agent phase.
- Persist all plans, evaluations, approvals, and execution evidence.
- Require approval for all production mutating actions until the runbook has a proven track record.
- Add rollback plans for every executor action.

