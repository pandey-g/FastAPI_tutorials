from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_check_eligibility_true():
    payload = {
        "income": 60000,
        "age": 25,
        "employment_status": "employed"
    }
    response = client.post("/loan/eligibility", json=payload)

    assert response.status_code == 200
    assert response.json() == {"eligible": True}

def test_check_eligibility_false():
    payload = {
        "income": 40000,
        "age": 20,
        "employment_status": "employed"
    }

    response = client.post("/loan/eligibility", json=payload)

    assert response.status_code == 200
    assert response.json() == {"eligible": False}