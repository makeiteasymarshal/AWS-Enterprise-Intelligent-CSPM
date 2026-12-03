# Production Terraform composition

This directory is an architecture scaffold. Do not apply until account IDs, regions, backends, KMS keys, log retention, Organization delegated administrators and IAM approvals are configured. Production modules should be added behind separate account/environment state boundaries.

Required before deployment:
- Remote state S3 bucket with versioning, encryption and restricted access.
- State locking supported by the chosen Terraform backend.
- Dedicated deployment roles and GitHub OIDC trust restricted to protected refs/environments.
- AWS Budgets, CloudTrail organization trail and alerting.
- Change approval and rollback runbooks.
