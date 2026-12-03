# Athena analytics

Store curated, partitioned Security Hub findings and remediation audit events in an encrypted S3 data lake. Register schemas with Glue Data Catalog. Use a dedicated Athena workgroup with bytes-scanned limits, query-result encryption and restricted result-bucket access.

Recommended dimensions:
- account_id, region, resource_type, severity, workflow_status
- finding_id, first_seen_at, last_seen_at, resolved_at
- remediation_status, approval_status, policy_version

Track MTTR, critical/high finding counts, reopened findings, aging buckets, remediation success rate and SLA breaches. Do not treat seeded/demo findings as live Organizations inventory.
