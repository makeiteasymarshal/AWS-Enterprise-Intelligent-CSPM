"""SQS-triggered Security Hub finding normalizer Lambda."""
from __future__ import annotations

import json
import logging
from typing import Any

from cspm.schema import normalize_asff

logger = logging.getLogger()
logger.setLevel(logging.INFO)


def lambda_handler(event: dict[str, Any], context: Any) -> dict[str, Any]:
    normalized: list[dict[str, Any]] = []
    failures: list[dict[str, str]] = []
    for record in event.get("Records", []):
        message_id = str(record.get("messageId", "unknown"))
        try:
            body = json.loads(record.get("body", "{}"))
            detail = body.get("detail", {})
            findings = detail.get("findings") if isinstance(detail, dict) else None
            items = findings if isinstance(findings, list) else [body]
            for item in items:
                if not isinstance(item, dict):
                    raise ValueError("Finding payload must be an object")
                normalized.append(normalize_asff(item))
        except (ValueError, TypeError, AttributeError, KeyError):
            logger.exception("Unable to normalize message_id=%s", message_id)
            failures.append({"itemIdentifier": message_id})
    logger.info("Normalized %d finding(s); failures=%d", len(normalized), len(failures))
    # Wire durable downstream publishing before using this handler in production.
    return {"normalized": normalized, "batchItemFailures": failures}
