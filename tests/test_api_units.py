from fastapi.testclient import TestClient
from app.main import app
from app.dependencies import get_deployment_service
from unittest.mock import MagicMock
from app.models.deployment import Deployment, DeploymentStatus
from datetime import datetime

def test_get_deployment_api_layer_only():
    # 1. Setup Mock
    mock_service = MagicMock()
    # Create a dummy deployment model
    mock_deployment = Deployment(
        id="mocked-id",
        service="test-service",
        status=DeploymentStatus.SUCCESS,
        duration=100,
        timestamp=datetime.now(),
        commit_sha="abc123"
    )
    mock_service.get_deployment_by_id.return_value = mock_deployment
    
    # 2. Inject
    app.dependency_overrides[get_deployment_service] = lambda: mock_service
    
    client = TestClient(app)
    
    # 3. Act
    response = client.get("/deployments/mocked-id")
    
    # 4. Assert
    assert response.status_code == 200
    assert response.json()["data"]["id"] == "mocked-id"
    
    # 5. Cleanup
    app.dependency_overrides.clear()
