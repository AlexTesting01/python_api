import pytest

@pytest.mark.api_smoke
def test_get_all_users(api_session, base_url):
    """Simple "smoke" test: retrieving all users."""
    response = api_session.get(f"{base_url}/users")
    assert response.status_code == 200
    assert len(response.json()) > 0

@pytest.mark.api_regression
def test_get_user_by_id(api_session, base_url):
    """Regression test: getting a user by ID."""
    response = api_session.get(f"{base_url}/users/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1
    assert response.json()["name"] == "Leanne Graham"