resource "aws_db_instance" "main" {
  identifier     = "tallyhub"
  engine         = "postgres"
  engine_version = "17"
  instance_class = "db.t4g.micro"

  allocated_storage = 20
  storage_type      = "gp3"
  storage_encrypted = true

  db_name  = "tallyhub"
  username = "tallyhub"
  password = random_password.database.result

  db_subnet_group_name   = aws_db_subnet_group.main.name
  vpc_security_group_ids = [aws_security_group.database.id]
  publicly_accessible    = false

  # Demo data only: skip backups and the final snapshot so teardown is fast and free.
  backup_retention_period = 0
  skip_final_snapshot     = true
}