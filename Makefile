SHELL := /usr/bin/env bash
.SHELLFLAGS := -eu -o pipefail -c
.DEFAULT_GOAL := help

-include .env
export

.PHONY: help
help:
	@awk 'BEGIN {FS = ":.*?## "; print "\nOCI AIOps Framework Demo\n"} /^[a-zA-Z_-]+:.*?## / {printf "  %-22s %s\n", $$1, $$2}' $(MAKEFILE_LIST)

.PHONY: doctor
doctor: ## Check local tools.
	@command -v python3 >/dev/null && echo "python3: $$(python3 --version)"
	@command -v oci >/dev/null && echo "oci: $$(oci --version 2>&1)" || echo "oci: missing, required for live OCI deployment"
	@command -v fn >/dev/null && echo "fn: $$(fn --version 2>&1)" || echo "fn: missing, required for OCI Functions deployment"
	@command -v terraform >/dev/null && terraform version | head -1 || echo "terraform: missing, required for infra deployment"

.PHONY: test
test: ## Run local unit tests.
	PYTHONPATH=src python3 -m unittest discover -s tests -v

.PHONY: simulate
simulate: ## Run local AIOps workflow against the sample compute alarm.
	PYTHONPATH=src python3 -m oci_aiops_demo.cli samples/alarms/compute_cpu_high.json

.PHONY: simulate-db
simulate-db: ## Run local AIOps workflow against the sample database alarm.
	PYTHONPATH=src python3 -m oci_aiops_demo.cli samples/alarms/database_latency.json

.PHONY: function-package
function-package: ## Copy local package into the OCI Function directory.
	rm -rf functions/aiops-agent/oci_aiops_demo
	cp -R src/oci_aiops_demo functions/aiops-agent/oci_aiops_demo
	@echo "Function package synced into functions/aiops-agent/oci_aiops_demo"

.PHONY: function-local
function-local: function-package ## Run the function locally with fn, if configured.
	cd functions/aiops-agent && fn run < ../../samples/alarms/compute_cpu_high.json

.PHONY: terraform-validate
terraform-validate: ## Validate Terraform syntax, if terraform is installed.
	cd infra/terraform && terraform init -backend=false && terraform validate

