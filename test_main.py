from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

def test_analyze_data():
    target_score = 80
    response = client.get(f"/analysis/{target_score}")
    data = response.json()

    assert response.status_code == 200
    assert isinstance(data, list)
    assert len(data) > 0

    assert (user["score"] >= target_score for user in data)
    