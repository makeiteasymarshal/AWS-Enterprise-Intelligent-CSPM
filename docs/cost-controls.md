# Cost controls

Before enabling services, create an AWS Budget and alerts. Use Cost Anomaly Detection where available. Review regional prices and the pricing dimensions for Security Hub, GuardDuty, AWS Config, KMS requests, SQS, Firehose, S3 storage/requests, Athena bytes scanned, CloudWatch logs/metrics and QuickSight users/capacity.

Lab defaults:
- One region.
- Small synthetic/test findings.
- SQS queues only.
- No always-on compute.
- No QuickSight subscription.
- No paid security services enabled automatically.

Use Athena workgroup scan limits and S3 lifecycle policies only after retention requirements are approved. Cleanup resources and service-level configurations explicitly.
