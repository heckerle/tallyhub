terraform {
  # 1.15 is the first release whose S3 backend accepts `aws login` sessions.
  required_version = ">= 1.15"

  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
    random = {
      source  = "hashicorp/random"
      version = "~> 3.0"
    }
  }
}

provider "aws" {
  region = var.region

  default_tags {
    tags = {
      Project   = "tallyhub"
      ManagedBy = "terraform"
    }
  }
}
