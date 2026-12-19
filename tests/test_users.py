import pytest
from jsonschema import validate

from tests.schemas import USER_SCHEMA


@pytest.mark.smoke
def test_get_all_users(api):
    response = api.get("/users")

    assert response.status_code == 200
    users = response.json()
    assert len(users) == 10
    for user in users:
        validate(instance=user, schema=USER_SCHEMA)


def test_user_ids_are_unique(api):
    users = api.get("/users").json()
    ids = [user["id"] for user in users]

    assert len(ids) == len(set(ids))


def test_user_emails_are_unique(api):
    users = api.get("/users").json()
    emails = [user["email"].lower() for user in users]

    assert len(emails) == len(set(emails))


def test_every_post_belongs_to_an_existing_user(api):
    """Data integrity: no post may point to a user that does not exist."""
    user_ids = {user["id"] for user in api.get("/users").json()}
    posts = api.get("/posts").json()

    orphans = [post["id"] for post in posts if post["userId"] not in user_ids]
    assert orphans == [], f"Posts with an unknown userId: {orphans}"


@pytest.mark.negative
def test_get_unknown_user_returns_404(api):
    response = api.get("/users/99999")

    assert response.status_code == 404
