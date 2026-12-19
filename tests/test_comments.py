import pytest
from jsonschema import validate

from tests.schemas import COMMENT_SCHEMA


def test_comments_of_a_post(api):
    response = api.get("/posts/1/comments")

    assert response.status_code == 200
    comments = response.json()
    assert len(comments) == 5
    for comment in comments:
        validate(instance=comment, schema=COMMENT_SCHEMA)
        assert comment["postId"] == 1


def test_nested_route_and_query_filter_give_same_result(api):
    nested = api.get("/posts/1/comments").json()
    filtered = api.get("/comments", params={"postId": 1}).json()

    assert nested == filtered


@pytest.mark.negative
def test_filter_with_unknown_post_returns_empty_list(api):
    response = api.get("/comments", params={"postId": 99999})

    assert response.status_code == 200
    assert response.json() == []
