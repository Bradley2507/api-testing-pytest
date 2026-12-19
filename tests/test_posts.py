import pytest
from jsonschema import validate

from tests.schemas import POST_SCHEMA


@pytest.mark.smoke
def test_get_all_posts_returns_200_and_100_posts(api):
    response = api.get("/posts")

    assert response.status_code == 200
    assert response.headers["Content-Type"].startswith("application/json")
    posts = response.json()
    assert isinstance(posts, list)
    assert len(posts) == 100


@pytest.mark.smoke
def test_response_time_is_acceptable(api):
    response = api.get("/posts/1")

    assert response.status_code == 200
    assert response.elapsed.total_seconds() < 3


def test_every_post_matches_schema(api):
    posts = api.get("/posts").json()

    for post in posts:
        validate(instance=post, schema=POST_SCHEMA)


@pytest.mark.parametrize("post_id", [1, 50, 100])
def test_get_single_post(api, post_id):
    response = api.get(f"/posts/{post_id}")

    assert response.status_code == 200
    post = response.json()
    validate(instance=post, schema=POST_SCHEMA)
    assert post["id"] == post_id


@pytest.mark.parametrize("user_id", [1, 5, 10])
def test_filter_posts_by_user(api, user_id):
    response = api.get("/posts", params={"userId": user_id})

    assert response.status_code == 200
    posts = response.json()
    assert len(posts) > 0
    assert all(post["userId"] == user_id for post in posts)


@pytest.mark.crud
def test_create_post(api, new_post):
    response = api.post("/posts", json=new_post)

    assert response.status_code == 201
    created = response.json()
    assert "id" in created
    for key, value in new_post.items():
        assert created[key] == value


@pytest.mark.crud
def test_update_post_with_put(api):
    updated = {"id": 1, "title": "Updated title", "body": "Updated body", "userId": 1}

    response = api.put("/posts/1", json=updated)

    assert response.status_code == 200
    assert response.json() == updated


@pytest.mark.crud
def test_partial_update_with_patch(api):
    response = api.patch("/posts/1", json={"title": "Only the title changes"})

    assert response.status_code == 200
    post = response.json()
    assert post["title"] == "Only the title changes"
    assert post["id"] == 1
    assert post["body"]  # the other fields are kept


@pytest.mark.crud
def test_delete_post(api):
    response = api.delete("/posts/1")

    assert response.status_code == 200
    assert response.json() == {}


@pytest.mark.negative
@pytest.mark.parametrize("post_id", [0, 101, 99999])
def test_get_unknown_post_returns_404(api, post_id):
    response = api.get(f"/posts/{post_id}")

    assert response.status_code == 404
    assert response.json() == {}


@pytest.mark.negative
def test_unknown_route_returns_404(api):
    response = api.get("/this-route-does-not-exist")

    assert response.status_code == 404
