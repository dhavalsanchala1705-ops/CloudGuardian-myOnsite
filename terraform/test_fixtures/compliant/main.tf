resource "aws_security_group" "allow_ssh" {
  name        = "allow_ssh"
  description = "Allow SSH access"

  ingress {
    from_port   = 22
    to_port     = 22
    protocol    = "tcp"
    cidr_blocks = ["10.0.0.0/16"]  # Only allow access from the internal network
  }

  egress {
    from_port   = 0
    to_port     = 0
    protocol    = "-1"  # Allow all outbound traffic
    cidr_blocks = ["0.0.0.0/0"]
  }
}

resource "aws_db_instance" "my_database" {
  identifier         = "my-database"
  engine             = "postgres"
  instance_class     = "db.t2.micro"
  allocated_storage   = 20
  username           = "admin"
  password           = "password"
  db_name            = "mydb"
  publicly_accessible = false  # Ensure the database is not publicly accessible
  vpc_security_group_ids = [aws_security_group.allow_ssh.id]
}

resource "aws_s3_bucket" "my_bucket" {
  bucket = "my-compliant-bucket"
  acl    = "private"  # Ensure the bucket is private

  versioning {
    enabled = true  # Enable versioning for data protection
  }

  server_side_encryption_configuration {
    rule {
      apply_server_side_encryption_by_default {
        sse_algorithm = "AES256"  # Enable encryption for the bucket
      }
    }
  }
}