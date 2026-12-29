variable "region" {
  description = "AWS region for every resource."
  type        = string
  default     = "us-east-2"
}

variable "image_tag" {
  description = "Tag of the API image to run, from the tallyhub-api repository."
  type        = string
}
