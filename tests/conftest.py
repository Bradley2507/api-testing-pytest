import pytest

from api_client import ApiClient


@pytest.fixture(scope="session")
def api():
    """One HTTP client shared by all tests, closed at the end of the run."""
    client = ApiClient()
    yield client
    client.close()


@pytest.fixture
def new_post():
    """Test data for creating a post."""
    return {"title": "QA automation", "body": "Testing a REST API with pytest", "userId": 1}
