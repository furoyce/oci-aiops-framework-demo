# Terraform reference stack

This stack creates the OCI-side control-plane skeleton for the AIOps demo:

- OCI Streaming stream pool and stream for alarm/event payloads
- OCI Notifications topic for the human-in-the-loop channel
- OCI Monitoring sample alarm for compute CPU pressure
- Optional OCI Functions application/function and Events rule when a function image and subnet IDs are supplied

The Terraform is intentionally conservative. It does not create broad IAM policies or mutate existing resources. Use a dedicated compartment for demo work.

## Minimal flow

```bash
terraform init
terraform apply \
  -var region=us-ashburn-1 \
  -var compartment_id=ocid1.compartment.oc1..example
```

## Function-enabled flow

1. Build and push the function image with Fn from `functions/aiops-agent/`.
2. Provide the pushed OCIR image URI and subnet OCIDs:

```bash
terraform apply \
  -var region=us-ashburn-1 \
  -var compartment_id=ocid1.compartment.oc1..example \
  -var 'subnet_ids=["ocid1.subnet.oc1..example"]' \
  -var function_image='iad.ocir.io/example/oci-aiops/aiops-agent:0.0.1'
```

