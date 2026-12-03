resource "aws_sqs_queue" "findings_dlq" {
  name                      = "${var.project_name}-findings-dlq"
  message_retention_seconds = 1209600
  sqs_managed_sse_enabled   = true
}

resource "aws_sqs_queue" "findings" {
  name                       = "${var.project_name}-findings"
  visibility_timeout_seconds = 60
  message_retention_seconds  = 345600
  receive_wait_time_seconds  = 20
  sqs_managed_sse_enabled    = true

  redrive_policy = jsonencode({
    deadLetterTargetArn = aws_sqs_queue.findings_dlq.arn
    maxReceiveCount     = 5
  })
}

output "findings_queue_url" {
  value       = aws_sqs_queue.findings.url
  description = "SQS queue URL for lab finding events."
}

output "findings_dlq_arn" {
  value       = aws_sqs_queue.findings_dlq.arn
  description = "Dead-letter queue ARN."
}
