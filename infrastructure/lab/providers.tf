provider "aws" {
  region = var.aws_region

  default_tags {
    tags = {
      Project     = "AWS-Enterprise-Intelligent-CSPM"
      Environment = "lab"
      ManagedBy   = "Terraform"
    }
  }
}
