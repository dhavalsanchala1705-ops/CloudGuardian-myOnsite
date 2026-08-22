import pytest
from unittest.mock import patch
from app.core.remediation.simulation import simulate_remediation
from app.core.remediation.production import production_remediation
from app.models.violation import Violation
from app.models.audit import AuditLog

@pytest.fixture
def violation_data():
    return Violation(
        id=1,
        provider='aws',
        resource_type='security_group',
        resource_name='test-sg',
        rule_name='Open SSH Access',
        severity='high',
        status='detected',
        triggered_by='manual'
    )

@pytest.fixture
def audit_log_data():
    return AuditLog(
        id=1,
        timestamp='2023-10-01T12:00:00Z',
        provider='aws',
        resource_type='security_group',
        resource_name='test-sg',
        rule_name='Open SSH Access',
        severity='high',
        action='remediate',
        status='success',
        triggered_by='manual',
        before_state='open',
        after_state='restricted'
    )

def test_simulate_remediation(violation_data):
    with patch('app.core.remediation.simulation.backup_terraform') as mock_backup, \
         patch('app.core.remediation.simulation.modify_terraform') as mock_modify, \
         patch('app.core.remediation.simulation.verify_compliance') as mock_verify:
        
        mock_backup.return_value = True
        mock_modify.return_value = True
        mock_verify.return_value = True
        
        result = simulate_remediation(violation_data)
        
        assert result['status'] == 'success'
        mock_backup.assert_called_once()
        mock_modify.assert_called_once()
        mock_verify.assert_called_once()

def test_production_remediation(violation_data, audit_log_data):
    with patch('app.core.remediation.production.apply_changes') as mock_apply, \
         patch('app.core.remediation.production.log_audit') as mock_log:
        
        mock_apply.return_value = True
        mock_log.return_value = audit_log_data
        
        result = production_remediation(violation_data)
        
        assert result['status'] == 'success'
        mock_apply.assert_called_once()
        mock_log.assert_called_once_with(audit_log_data)