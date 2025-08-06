import pytest

@pytest.mark.api_smoke
def test_get_all_posts(api_session, base_url):
    """Simple "smoke" test: retrieving all posts."""
    response = api_session.get(f"{base_url}/posts")
    assert response.status_code == 200
    assert len(response.json()) > 0

@pytest.mark.api_regression
def test_create_new_post(api_session, base_url):
    """Regression test: creating a new post."""
    payload = {
        "title": "New Post by QA",
        "body": "Content of the new post.",
        "userId": 1
    }
    response = api_session.post(f"{base_url}/posts", json=payload)
    assert response.status_code == 201
    assert response.json()["title"] == payload["title"]

def test_get_post_by_id(api_session, base_url):
    """Test to get a post by its ID."""
    response = api_session.get(f"{base_url}/posts/1")
    assert response.status_code == 200
    assert response.json()["id"] == 1