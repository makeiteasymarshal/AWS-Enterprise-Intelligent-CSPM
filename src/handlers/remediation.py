"""Guarded remediation proposal handler. Deliberately dry-run; no AWS mutations."""
from __future__ import annotations

import json
import logging
import os
from typing import Any

logger = logging.getLogger()
logger.setLevel(logging.INFO)


def lambda_handler(event: dict[str, Any], context: Any) -> dict[str, Any]:
    finding = event.get("finding") or {}
    action = event.get("action", "UNSUPPORTED")
    approval = event.get("approval_status", "PENDING")
    dry_run = os.getenv("DRY_RUN", "true").lower() != "false"
    proposal = {
        "finding_id": finding.get("finding_id", "unknown"),
        "resource_id": finding.get("resource_id", ""),
        "action": action,
        "status": "DRY_RUN_ONLY",
        "approval_status": approval,
        "dry_run": dry_run,
        "mutated": False,
    }
    if not dry_run:
        # Intentionally fail closed until an independently reviewed executor is implemented.
        raise RuntimeError("Live remediation is not implemented; DRY_RUN must remain true")
    logger.info("Remediation proposal: %s", json.dumps(proposal, sort_keys=True))
    return proposal
