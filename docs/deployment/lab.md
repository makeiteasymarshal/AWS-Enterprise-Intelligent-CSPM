# Personal AWS lab deployment

This starter provisions two SQS queues only. SQS usage may incur charges. Set AWS Budgets and review current regional pricing. Security Hub, GuardDuty, Config, KMS, Firehose, Athena and QuickSight are not enabled by this lab.

Requirements: AWS CLI v2, Terraform >= 1.8, Python 3.12.

```powershell
$env:AWS_PROFILE="cspm-lab"
aws sts get-caller-identity
terraform -chdir=infrastructure/lab init
terraform -chdir=infrastructure/lab fmt -check
terraform -chdir=infrastructure/lab validate
terraform -chdir=infrastructure/lab plan -out=tfplan
terraform -chdir=infrastructure/lab apply tfplan
```

Verify:
```powershell
terraform -chdir=infrastructure/lab output
aws sqs list-queues --region ap-south-1
```

Cleanup:
```powershell
terraform -chdir=infrastructure/lab destroy
```
Confirm queues are deleted before removing local state.
