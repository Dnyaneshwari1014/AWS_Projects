terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 5.0"
    }
  }
}

provider "aws" {
  region = "ap-south-1"
}

resource "aws_s3_bucket" "data_bucket" {
  bucket = "serverless-data-pipeline-demo-2026"

  tags = {
    Name        = "ServerlessDataPipeline"
    Environment = "Demo"
  }
}

resource "aws_sqs_queue" "processing_queue" {
  name = "serverless-data-processing-queue"
}

resource "aws_dynamodb_table" "results" {
  name         = "serverless-pipeline-results"
  billing_mode = "PAY_PER_REQUEST"
  hash_key     = "record_id"

  attribute {
    name = "record_id"
    type = "S"
  }
}
