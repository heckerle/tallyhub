variable "region" {
  description = "AWS region for every resource."
  type        = string
  default     = "us-east-2"
}

variable "alert_email" {
  description = "Address that receives budget alerts. Set it in terraform.tfvars, which is gitignored."
  type        = string
}
