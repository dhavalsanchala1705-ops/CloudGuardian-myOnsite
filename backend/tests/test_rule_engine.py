import pytest
from app.core.rule_engine import RuleEngine

@pytest.fixture
def rule_engine():
    return RuleEngine()

def test_load_rules(rule_engine):
    rule_engine.load_rules('path/to/security_rules.yaml')
    assert len(rule_engine.rules) > 0

def test_detect_violation(rule_engine):
    rule_engine.load_rules('path/to/security_rules.yaml')
    resource = {
        'type': 'security_group',
        'properties': {
            'port': 22,
            'cidr': '0.0.0.0/0'
        }
    }
    violations = rule_engine.detect(resource)
    assert any(v['id'] == 'SG001' for v in violations)

def test_no_violation(rule_engine):
    rule_engine.load_rules('path/to/security_rules.yaml')
    resource = {
        'type': 'security_group',
        'properties': {
            'port': 22,
            'cidr': '10.0.0.0/16'
        }
    }
    violations = rule_engine.detect(resource)
    assert len(violations) == 0

def test_remediate_violation(rule_engine):
    rule_engine.load_rules('path/to/security_rules.yaml')
    resource = {
        'type': 'security_group',
        'properties': {
            'port': 5432,
            'cidr': '0.0.0.0/0'
        }
    }
    violations = rule_engine.detect(resource)
    assert any(v['id'] == 'DB001' for v in violations)
    
    remediation = rule_engine.remediate(resource)
    assert remediation['properties']['cidr'] == '10.0.0.0/16'  # Example of expected remediation action