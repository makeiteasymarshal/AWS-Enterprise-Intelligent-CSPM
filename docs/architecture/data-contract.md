# Canonical finding data contract

Schema version: 1.0. Required identity fields: finding_id, account_id, region, resource_type, resource_id, severity.

Operational fields: workflow_status, record_state, updated_at and product_arn. Never use display names as unique identifiers. Deduplicate execution using finding ID + resource ID + action + policy version. Preserve raw ASFF only in a restricted encrypted store with an approved retention period. Do not log raw sensitive finding payloads.
