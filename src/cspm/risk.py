"""Deterministic risk scoring and allow-listed remediation policy evaluation."""
from __future__ import annotations

from typing import Any

SEVERITY_SCORE = {"INFORMATIONAL": 0, "LOW": 10, "MEDIUM": 30, "HIGH": 60, "CRITICAL": 90}


def score_finding(finding: dict[str, Any]) -> int:
    """Return a bounded 0-100 score; this score never grants execution permission."""
    base = SEVERITY_SCORE.get(str(finding.get("severity", "INFORMATIONAL")).upper(), 0)
    resource_type = str(finding.get("resource_type", ""))
    score = base + (10 if resource_type in {"AwsIamAccessKey", "AwsEc2SecurityGroup"} else 0)
    return max(0, min(score, 100))


def evaluate_policy(finding: dict[str, Any], policy: dict[str, Any]) -> dict[str, Any]:
    """Evaluate a narrow policy. Default decision is deny/manual review."""
    allowed = set(policy.get("allowed_resource_types", []))
    resource_type = finding.get("resource_type")
    score = score_finding(finding)
    minimum = int(policy.get("minimum_score", 60))
    enabled = bool(policy.get("enabled", False))
    eligible = enabled and resource_type in allowed and score >= minimum
    return {
        "decision": "PROPOSE" if eligible else "MANUAL_REVIEW",
        "score": score,
        "requires_approval": True,
        "execute": False,
        "reason": "Allow-listed candidate; approval and runtime safeguards remain mandatory" if eligible
        else "Policy disabled, resource not allow-listed, or score below threshold",
    }
