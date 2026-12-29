# Lives here rather than in app/ so images survive when the app stack is torn down.
resource "aws_ecr_repository" "api" {
  name                 = "tallyhub-api"
  image_tag_mutability = "IMMUTABLE"

  image_scanning_configuration {
    scan_on_push = true
  }
}

resource "aws_ecr_lifecycle_policy" "api" {
  repository = aws_ecr_repository.api.name

  policy = jsonencode({
    rules = [{
      rulePriority = 1
      description  = "Keep the 10 most recent images"
      selection = {
        tagStatus   = "any"
        countType   = "imageCountMoreThan"
        countNumber = 10
      }
      action = { type = "expire" }
    }]
  })
}

output "api_repository_url" {
  description = "Where to push API images."
  value       = aws_ecr_repository.api.repository_url
}
