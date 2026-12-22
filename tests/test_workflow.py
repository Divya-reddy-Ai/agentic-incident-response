from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_high_severity_incident_waits_for_approval():
    response = client.post("/incidents", json={
        "title": "Checkout API elevated error rate",
        "description": "Customers report 5xx errors and timeout spikes.",
        "service": "checkout-api",
        "severity": "high",
    })
    assert response.status_code == 201
    data = response.json()
    assert data["status"] == "awaiting_approval"
    assert data["approval_required"] is True
    assert any("performance" in item.lower() for item in data["findings"])


def test_human_can_approve_plan():
    created = client.post("/incidents", json={
        "title": "Database connection pool exhausted",
        "description": "Database connections are timing out.",
        "service": "orders-api",
        "severity": "critical",
    }).json()
    response = client.post(
        f"/incidents/{created['incident_id']}/approval",
        json={"approved": True, "reviewer": "portfolio-reviewer"},
    )
    assert response.status_code == 200
    assert response.json()["status"] == "plan_ready"
    assert response.json()["reviewer"] == "portfolio-reviewer"


def test_unknown_incident_returns_404():
    response = client.get("/incidents/INC-NOT-REAL")
    assert response.status_code == 404
