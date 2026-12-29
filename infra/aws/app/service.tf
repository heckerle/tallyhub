data "aws_ecr_repository" "api" {
  name = "tallyhub-api"
}

resource "aws_ecs_express_gateway_service" "api" {
  service_name            = "tallyhub-api"
  execution_role_arn      = aws_iam_role.execution.arn
  infrastructure_role_arn = aws_iam_role.infrastructure.arn
  cpu                     = "256"
  memory                  = "512"
  health_check_path       = "/health"
  wait_for_steady_state   = true

  primary_container {
    image          = "${data.aws_ecr_repository.api.repository_url}:${var.image_tag}"
    container_port = 8000

    environment {
      name  = "ENVIRONMENT"
      value = "production"
    }

    secret {
      name       = "DATABASE_URL"
      value_from = aws_secretsmanager_secret.database_url.arn
    }

    secret {
      name       = "JWT_SECRET_KEY"
      value_from = aws_secretsmanager_secret.jwt.arn
    }
  }

  network_configuration = [{
    subnets         = aws_subnet.public[*].id
    security_groups = [aws_security_group.api.id]
  }]

  scaling_target = [{
    min_task_count            = 1
    max_task_count            = 1
    auto_scaling_metric       = "AVERAGE_CPU"
    auto_scaling_target_value = 60
  }]

  # Destroy order matters: ECS needs these permissions and routes to clean up after itself.
  depends_on = [
    aws_iam_role_policy.read_secrets,
    aws_iam_role_policy_attachment.execution,
    aws_iam_role_policy_attachment.infrastructure,
    aws_route_table_association.public,
    aws_secretsmanager_secret_version.database_url,
    aws_secretsmanager_secret_version.jwt,
  ]
}

output "api_url" {
  description = "Public address of the API."
  value       = aws_ecs_express_gateway_service.api.ingress_paths[0].endpoint
}