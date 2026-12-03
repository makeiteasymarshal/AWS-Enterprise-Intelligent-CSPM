"""Canonical finding schema and ASFF normalization helpers."""
from __future__ import annotations

from typing import Any

SEVERITIES = {"INFORMATIONAL", "LOW", "MEDIUM", "HIGH", "CRITICAL"}


def normalize_asff(finding: dict[str, Any]) -> dict[str, Any]:
    """Normalize a Security Hub ASFF finding into a stable internal event."""
    product = finding.get("ProductFields") or {}
    resources = finding.get("Resources") or []
    first_resource = resources[0] if resources else {}
    severity = (finding.get("Severity") or {}).get("Label", "INFORMATIONAL").upper()
    if severity not in SEVERITIES:
        severity = "INFORMATIONAL"
    return {
        "schema_version": "1.0",
        "finding_id": finding.get("Id") or finding.get("GeneratorId") or "unknown",
        "title": finding.get("Title", "Untitled finding"),
        "description": finding.get("Description", ""),
        "severity": severity,
        "account_id": finding.get("AwsAccountId", ""),
        "region": finding.get("Region", ""),
        "resource_type": first_resource.get("Type", "Unknown"),
        "resource_id": first_resource.get("Id", ""),
        "product_arn": finding.get("ProductArn", ""),
        "workflow_status": (finding.get("Workflow") or {}).get("Status", "NEW"),
        "record_state": finding.get("RecordState", "ACTIVE"),
        "updated_at": finding.get("UpdatedAt", ""),
        "product_fields": product,
    }
