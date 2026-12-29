terraform {
  backend "s3" {
    bucket       = "tallyhub-tfstate-heckerle"
    key          = "bootstrap/terraform.tfstate"
    region       = "us-east-2"
    use_lockfile = true
  }
}
