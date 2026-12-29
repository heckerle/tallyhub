terraform {
  backend "s3" {
    bucket       = "tallyhub-tfstate-heckerle"
    key          = "app/terraform.tfstate"
    region       = "us-east-2"
    use_lockfile = true
  }
}
