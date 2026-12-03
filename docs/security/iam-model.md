# IAM and security model

GitHub Actions -> GitHub OIDC -> exact repository/branch/environment trust -> deploy role. Avoid long-lived IAM user access keys.

Central workflow -> STS AssumeRole -> workload-account remediation role. Restrict trust to the central security role and enforce organization/source identity/session controls as appropriate.

- One execution role per Lambda; no shared broad roles.
- Scope actions to resources wherever the AWS service supports it.
- Avoid wildcard admin actions such as ec2:*, iam:*, s3:* and securityhub:*.
- Use permissions boundaries and SCPs as additional guardrails.
- Encrypt audit data, enable versioning, deny insecure transport, and restrict KMS key administration.
- Require approval for disruptive actions such as instance isolation and security group changes.
- Keep remediation in dry-run mode until security review, integration testing and rollback procedures are complete.
- Use SSM Session Manager instead of public SSH/RDP ingress.
