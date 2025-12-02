from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_health():
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["status"] == "ok"

def test_sms_webhook():
    r = client.post(
        "/sms/",
        data={"From": "+1000000000", "Body": "Hello"},
    )
    assert r.status_code == 200
    assert "<Response>" in r.text
