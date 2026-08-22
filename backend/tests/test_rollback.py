import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.core.rollback import rollback_changes

client = TestClient(app)

def test_rollback_success():
    # Arrange
    # Here we would set up a scenario where a rollback is expected to succeed
    resource_name = "test_resource"
    expected_state = "previous_state"

    # Act
    response = client.post("/rollback", json={"resource_name": resource_name})

    # Assert
    assert response.status_code == 200
    assert response.json() == {"message": "Rollback successful", "resource_name": resource_name}
    # Verify that the resource is in the expected state after rollback
    assert rollback_changes(resource_name) == expected_state

def test_rollback_failure():
    # Arrange
    resource_name = "non_existent_resource"

    # Act
    response = client.post("/rollback", json={"resource_name": resource_name})

    # Assert
    assert response.status_code == 404
    assert response.json() == {"detail": "Resource not found for rollback"}