# Both passwords skip special characters: the database one is embedded in a URL.
resource "random_password" "database" {
  length  = 32
  special = false
}

resource "random_password" "jwt" {
  length  = 48
  special = false
}

# recovery_window_in_days = 0 deletes immediately. The default 30-day window would keep the
# name reserved and block recreating the stack after a teardown.
resource "aws_secretsmanager_secret" "database_url" {
  name                    = "tallyhub/database-url"
  recovery_window_in_days = 0
}

resource "aws_secretsmanager_secret_version" "database_url" {
  secret_id = aws_secretsmanager_secret.database_url.id
  secret_string = format(
    "postgresql+psycopg://%s:%s@%s/%s?sslmode=require",
    aws_db_instance.main.username,
    random_password.database.result,
    aws_db_instance.main.endpoint,
    aws_db_instance.main.db_name,
  )
}

resource "aws_secretsmanager_secret" "jwt" {
  name                    = "tallyhub/jwt-secret-key"
  recovery_window_in_days = 0
}

resource "aws_secretsmanager_secret_version" "jwt" {
  secret_id     = aws_secretsmanager_secret.jwt.id
  secret_string = random_password.jwt.result
}
