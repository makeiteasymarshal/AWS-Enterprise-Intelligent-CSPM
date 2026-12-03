# AWS Enterprise Intelligent CSPM & Self-Healing Security Platform

A modular, security-first AWS Cloud Security Posture Management (CSPM) reference platform combining finding ingestion, risk classification, guarded remediation, audit storage, and analytics.

> **Status:** Foundation / lab-ready starter. This repository is not certified production-ready. Validate every module in a sandbox AWS account before production use. No AWS resources are created by GitHub commits.

## Architecture

`Security Hub / GuardDuty / AWS Config -> EventBridge -> SQS (+ DLQ) -> Normalizer Lambda -> Risk & Policy Engine -> Step Functions approval gate -> Remediation Lambda -> Verification -> encrypted S3 audit lake -> Glue / Athena / QuickSight`

Notifications use SNS/SES. CloudWatch and CloudTrail provide operational visibility and audit evidence. Cross-account remediation uses tightly scoped target-account roles assumed by the central security account.

## Repository map

- `infrastructure/`: Terraform entrypoints and reusable AWS modules.
- `src/`: Python Lambda handlers and shared libraries.
- `step-functions/`: workflow definitions.
- `analytics/`: Athena queries and Glue table definitions.
- `policies/`: remediation policy examples and exception configuration.
- `tests/`: unit tests.
- `.github/workflows/`: CI validation and security scanning.
- `docs/`: architecture, security, deployment and runbooks.
- `scripts/`: local checks and safe helper commands.

## Safety model

1. Findings are normalized into a stable internal schema.
2. A deterministic policy engine decides whether an action is allowed.
3. High-impact actions require an explicit approval state.
4. Remediation is idempotent and bounded to explicitly supported resource/action pairs.
5. Every decision and outcome is written to an audit record.
6. AI may explain findings or suggest runbooks, but must never authorize or execute AWS mutations.
7. Destructive changes are disabled by default in the starter configuration.

## Quick start (local)

Requirements: Python 3.12, Terraform 1.8+, AWS CLI v2, Git.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements-dev.txt
python -m pytest -q
terraform -chdir=infrastructure/lab fmt -check -recursive
terraform -chdir=infrastructure/lab init -backend=false
terraform -chdir=infrastructure/lab validate
```

Windows PowerShell:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements-dev.txt
python -m pytest -q
terraform -chdir=infrastructure/lab fmt -check -recursive
terraform -chdir=infrastructure/lab init -backend=false
terraform -chdir=infrastructure/lab validate
```

## Lab deployment

Start with `docs/deployment/lab.md`. The included Terraform lab stack only creates a small SQS queue and dead-letter queue. It does not automatically enable paid security services or deploy remediation permissions. Configure an AWS Budget before applying. Review regional pricing and Free Tier eligibility first.

## Production design

See `docs/architecture/enterprise.md` and `docs/security/iam-model.md`. Use separate AWS Organizations accounts for management, security, log archive, analytics, and workloads. Use Terraform remote state with encryption, locking, versioning and restricted access. Deploy through GitHub Actions OIDC, not long-lived AWS keys.

## Important limitations

- The initial remediation handler is intentionally **dry-run only**. It records proposed actions and does not mutate AWS resources.
- Security Hub, GuardDuty, AWS Config, KMS, Firehose, Athena and QuickSight can incur charges.
- Multi-account Organizations onboarding, delegated administrator configuration, production IAM policies, event integrations and QuickSight provisioning need environment-specific implementation and testing.
- Do not store secrets, credentials, state files, customer data or sensitive finding payloads in Git.

## Cleanup

For the lab stack run `terraform -chdir=infrastructure/lab destroy`. Review S3, KMS, CloudTrail, Config recorders, Security Hub, GuardDuty, QuickSight and any retained data separately. Terraform destroy does not automatically clean up every service-level configuration.

## License

MIT. See [LICENSE](LICENSE).
