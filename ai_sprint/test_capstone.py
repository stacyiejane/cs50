from fastapi.testclient import TestClient
from capstone_api import app

client = TestClient(app)

def test_capstone_status() -> None:
    res = client.get("/")
    assert res.status_code == 200
    assert res.json()["status"] == "online"

def test_capstone_predict() -> None:
    res = client.post("/predict", json={"french_hrs": 2.0, "python_hrs": 3.0})
    assert res.status_code == 200
    assert res.json()["predicted_score"] >= 95.0