from __future__ import annotations

import io
import json
import logging
import os
import sys
from pathlib import Path

from fdk import response


FUNCTION_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(FUNCTION_ROOT))

from oci_aiops_demo.orchestrator import AIOpsOrchestrator  # noqa: E402


logger = logging.getLogger()
logger.setLevel(logging.INFO)


def handler(ctx, data: io.BytesIO | None = None):
    try:
        body = json.loads((data or io.BytesIO(b"{}")).getvalue() or b"{}")
        dry_run = os.getenv("OCI_AI_OPS_DRY_RUN", "true").lower() not in {"0", "false", "no"}
        result = AIOpsOrchestrator(dry_run=dry_run).run(body)
        response_body = result.to_dict()
        logger.info("OCI AIOps workflow completed: %s", response_body["report"]["incident_id"])
        return response.Response(
            ctx,
            response_data=json.dumps(response_body),
            headers={"Content-Type": "application/json"},
        )
    except Exception as exc:
        logger.exception("OCI AIOps workflow failed")
        return response.Response(
            ctx,
            response_data=json.dumps({"status": "error", "message": str(exc)}),
            headers={"Content-Type": "application/json"},
            status_code=500,
        )

