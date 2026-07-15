from fastapi.testclient import TestClient

from app.main import app


def get_client():
    return TestClient(app)


def test_get_deployments():

    with get_client() as client:
        response = client.get("/deployments")

        assert response.status_code == 200

        body = response.json()

        assert body["success"] is True
        assert len(body["data"]) > 0


def test_filter_deployments_by_service():

    with get_client() as client:
        response = client.get(
            "/deployments?service=billing-api"
        )

        assert response.status_code == 200

        body = response.json()

        for deployment in body["data"]:
            assert deployment["service"] == "billing-api"


def test_pagination():

    with get_client() as client:
        response = client.get(
            "/deployments?page=1&page_size=5"
        )

        assert response.status_code == 200

        body = response.json()

        assert len(body["data"]) <= 5

        assert body["metadata"]["page"] == 1
        assert body["metadata"]["page_size"] == 5


def test_get_deployment_not_found():

    with get_client() as client:
        response = client.get(
            "/deployments/invalid-id"
        )

        assert response.status_code == 404

        body = response.json()

        assert body["success"] is False