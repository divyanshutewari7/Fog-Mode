
from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_complete_backend_flow():
    # 1. Check API health
    response = client.get("/api/health")
    assert response.status_code == 200, response.text

    # 2. Check database health
    response = client.get("/api/health/database")
    assert response.status_code == 200, response.text

    # 3. Create a new trip
    payload = {
        "first_train": "12301",
        "second_train": "14217",
        "interchange_station": "Moradabad",
        "transfer_minutes": 40,
        "email": "test@example.com",
    }

    response = client.post("/api/trips", json=payload)
    assert response.status_code in (200, 201), response.text

    data = response.json()

    assert "trip" in data, data

    trip = data["trip"]

    # Backend returns the ID using the "id" field.
    trip_id = (
        trip.get("id")
        or trip.get("trip_id")
        or data.get("trip_id")
    )

    assert trip_id is not None, data

    # 4. Verify trip exists in trip list
    response = client.get("/api/trips")
    assert response.status_code == 200, response.text

    trips_data = response.json()

    # Support both direct lists and wrapped responses.
    trips = (
        trips_data
        if isinstance(trips_data, list)
        else trips_data.get("trips", [])
    )

    assert any(
        item.get("id") == trip_id
        or item.get("trip_id") == trip_id
        for item in trips
    ), trips_data

    # 5. Fetch individual trip
    response = client.get(f"/api/trips/{trip_id}")
    assert response.status_code == 200, response.text

    individual_data = response.json()

    # 6. Check trip risk
    response = client.post(
        f"/api/trips/{trip_id}/check"
    )
    assert response.status_code == 200, response.text

    # 7. Check trip status
    response = client.get(
        f"/api/trips/{trip_id}/status"
    )
    assert response.status_code == 200, response.text

    # 8. Check notifications endpoint
    response = client.get("/api/notifications")
    assert response.status_code == 200, response.text

    # 9. Delete test trip
    response = client.delete(f"/api/trips/{trip_id}")
    assert response.status_code == 200, response.text

    # 10. Verify trip deletion
    response = client.get(f"/api/trips/{trip_id}")
    assert response.status_code == 404, response.text
