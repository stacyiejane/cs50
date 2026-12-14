from fastapi.testclient import TestClient
from api_post import app

client = TestClient(app)

def test_home() -> None:
    response = client.get("/")
    assert response.status_code == 200
    assert "Bonjour Stacy" in response.json()["message"]

def test_get_logs() -> None:
    response = client.get("/logs")
    assert response.status_code == 200
    assert isinstance(response.json(), list)