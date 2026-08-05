from fastapi.testclient import TestClient

from src.app import app


client = TestClient(app)


def test_unregister_participant_removes_email_from_activity():
    response = client.post(
        "/activities/Chess Club/signup?email=teststudent@mergington.edu"
    )
    assert response.status_code == 200

    response = client.delete("/activities/Chess Club/unregister?email=teststudent@mergington.edu")
    assert response.status_code == 200

    activities_response = client.get("/activities")
    activities = activities_response.json()["Chess Club"]
    assert "teststudent@mergington.edu" not in activities["participants"]
