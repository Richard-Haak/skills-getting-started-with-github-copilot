import src.app as app_module


def test_get_activities_returns_all_activities(client):
    # Arrange
    expected_activity_count = len(app_module.activities)

    # Act
    response = client.get("/activities")

    # Assert
    assert response.status_code == 200
    assert response.headers["Cache-Control"] == "no-store"
    assert response.json() == app_module.activities
    assert len(response.json()) == expected_activity_count
