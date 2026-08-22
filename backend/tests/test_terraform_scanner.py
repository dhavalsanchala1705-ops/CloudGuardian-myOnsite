import pytest
from unittest.mock import patch, MagicMock
from app.core.scanner.terraform_scanner import TerraformScanner

@pytest.fixture
def terraform_scanner():
    return TerraformScanner()

def test_scan_public_database(terraform_scanner):
    # Mock the method that reads the Terraform file
    terraform_scanner.read_terraform_file = MagicMock(return_value={
        'resource': {
            'aws_security_group': {
                'example': {
                    'ingress': [{
                        'from_port': 5432,
                        'to_port': 5432,
                        'protocol': 'tcp',
                        'cidr_blocks': ['0.0.0.0/0']
                    }]
                }
            }
        }
    })
    
    violations = terraform_scanner.scan('path/to/terraform/file.tf')
    assert len(violations) == 1
    assert violations[0]['rule_id'] == 'DB001'

def test_scan_open_ssh(terraform_scanner):
    terraform_scanner.read_terraform_file = MagicMock(return_value={
        'resource': {
            'aws_security_group': {
                'example': {
                    'ingress': [{
                        'from_port': 22,
                        'to_port': 22,
                        'protocol': 'tcp',
                        'cidr_blocks': ['0.0.0.0/0']
                    }]
                }
            }
        }
    })
    
    violations = terraform_scanner.scan('path/to/terraform/file.tf')
    assert len(violations) == 1
    assert violations[0]['rule_id'] == 'SG001'

def test_scan_encrypted_storage(terraform_scanner):
    terraform_scanner.read_terraform_file = MagicMock(return_value={
        'resource': {
            'aws_s3_bucket': {
                'example': {
                    'bucket': 'example-bucket',
                    'server_side_encryption_configuration': {
                        'rule': [{
                            'apply_server_side_encryption_by_default': {
                                'sse_algorithm': 'AES256'
                            }
                        }]
                    }
                }
            }
        }
    })
    
    violations = terraform_scanner.scan('path/to/terraform/file.tf')
    assert len(violations) == 0  # No violations expected

def test_scan_non_compliant(terraform_scanner):
    terraform_scanner.read_terraform_file = MagicMock(return_value={
        'resource': {
            'aws_s3_bucket': {
                'example': {
                    'bucket': 'example-bucket',
                    'server_side_encryption_configuration': {}
                }
            }
        }
    })
    
    violations = terraform_scanner.scan('path/to/terraform/file.tf')
    assert len(violations) == 1
    assert violations[0]['rule_id'] == 'S3001'