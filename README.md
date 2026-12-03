# AWS Enterprise Intelligent CSPM & Self-Healing Security Platform

A modular, security-first AWS Cloud Security Posture Management reference platform combining finding ingestion, risk classification, guarded remediation, audit storage and analytics.

> **Status:** Foundation / lab-ready starter. Not production-certified. Validate every module in a sandbox account before production use.

## Architecture

Security Hub / GuardDuty / AWS Config -> EventBridge -> SQS (+ DLQ) -> Normalizer Lambda -> deterministic Risk & Policy Engine -> Step Functions approval gate -> Remediation -> Verification -> encrypted S3 audit lake -> Glue / Athena / QuickSight.

Notifications use SNS/SES. CloudWatch and CloudTrail provide operational visibility and audit evidence. Cross-account remediation uses narrowly scoped target-account roles assumed by the central security account.

## Safety model
1. Findings are normalized into a stable internal schema.
2. A deterministic policy engine decides whether an action is eligible.
3. High-impact actions require explicit approval.
4. Remediation is idempotent and bounded to supported resource/action pairs.
5. Every decision/outcome is auditable.
6. AI may explain findings or suggest runbooks, but must never authorize or mutate infrastructure.
7. Destructive changes are disabled by default.

## Local quick start

Requirements: Python 3.12, Terraform 1.8+, AWS CLI v2.

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m pytest -q
terraform -chdir=infrastructure/lab fmt -check -recursive
terraform -chdir=infrastructure/lab init -backend=false
terraform -chdir=infrastructure/lab validate
```

## Lab
See docs/deployment/lab.md. The starter Terraform stack only provisions a small SQS queue and DLQ. It does not enable paid security services or deploy remediation permissions. Set AWS Budgets and review pricing first.

## Important limitations
- Remediation handler is deliberately dry-run only and performs no AWS mutations.
- Security Hub, GuardDuty, AWS Config, KMS, Firehose, Athena and QuickSight can incur charges.
- Organizations onboarding, delegated admin, production IAM policies, live integrations and QuickSight provisioning require environment-specific implementation and testing.
- Never commit credentials, secrets, Terraform state or sensitive finding payloads.

## Cleanup
Run `terraform -chdir=infrastructure/lab destroy`. Separately review retained S3 data, KMS dependencies, CloudTrail, Config recorders, Security Hub, GuardDuty and QuickSight.

See docs/architecture/enterprise.md, docs/security/iam-model.md and docs/roadmap.md.
