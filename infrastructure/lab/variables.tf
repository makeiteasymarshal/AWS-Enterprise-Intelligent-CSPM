variable "aws_region" {
  description = "AWS region for the low-cost lab."
  type        = string
  default     = "ap-south-1"
}

variable "project_name" {
  description = "Prefix used for lab resource names."
  type        = string
  default     = "enterprise-cspm-lab"
}
