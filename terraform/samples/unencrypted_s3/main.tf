resource "aws_s3_bucket" "unencrypted_bucket" {
  bucket = "my-unencrypted-bucket"
  acl    = "private"
  
  # Intentionally left unencrypted
  versioning {
    enabled = false
  }
  
  lifecycle {
    prevent_destroy = false
  }
}