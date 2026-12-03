# Enterprise reference architecture

## Account boundaries
- Management account: Organizations governance only.
- Security account: Security Hub delegated administrator, GuardDuty administration and central orchestration.
- Log archive account: organization CloudTrail and immutable/versioned audit storage.
- Analytics account: S3 curated data, Glue, Athena and QuickSight.
- Workload accounts: DEV/UAT/PROD workloads and narrowly scoped target-account remediation roles.

## Finding lifecycle
Security Hub ASFF -> EventBridge -> SQS/DLQ -> normalizer -> deterministic risk and exception policy -> Step Functions approval -> remediation proposal/executor -> verification -> encrypted S3 audit lake -> Glue/Athena/QuickSight.

Use idempotency keys derived from finding ID, resource ID, action and policy version. Configure SQS partial batch responses, redrive policies, DLQ alarms and replay runbooks. Use Step Functions for long-running approval. Verify final AWS resource state; never infer success from an API request alone.

## AI boundary
AI may summarize findings and draft approved runbooks. Deterministic code validates proposals. AI must not approve or execute infrastructure mutations.
