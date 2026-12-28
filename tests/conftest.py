import pytest

from app import create_app


@pytest.fixture
def app(tmp_path):
    return create_app({"DATABASE": str(tmp_path / "test.db")})


@pytest.fixture
def client(app):
    return app.test_client()


@pytest.fixture
def logged_in_client(client):
    credentials = {"email": "user@example.com", "password": "secret1"}
    client.post("/register", data=credentials)
    client.post("/login", data=credentials)
    return client