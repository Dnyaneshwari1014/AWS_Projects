terraform {
  required_version = ">= 1.5.0"
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

variable "aws_region" {
  description = "AWS region for a future deployment; no deployment is performed by this portfolio."
  type        = string
  default     = "ap-south-1"
}

provider "aws" {
  region = var.aws_region
}

# Conceptual starter only. Add reviewed subnet, routing, compute, database,
# secrets, encryption, backups, and monitoring resources before real use.
resource "aws_vpc" "portfolio" {
  cidr_block           = "10.20.0.0/16"
  enable_dns_hostnames = true

  tags = {
    Name        = "portfolio-three-tier-vpc"
    Environment = "demonstration"
  }
}
