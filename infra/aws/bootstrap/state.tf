resource "aws_s3_bucket" "state" {
  bucket = "tallyhub-tfstate-heckerle"

  # Losing this bucket would orphan everything Terraform manages.
  lifecycle {
    prevent_destroy = true
  }
}

resource "aws_s3_bucket_versioning" "state" {
  bucket = aws_s3_bucket.state.id

  versioning_configuration {
    status = "Enabled"
  }
}
