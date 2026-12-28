import pytest
from werkzeug.security import check_password_hash

from app import create_app
from db import get_connection


@pytest.fixture
def app(tmp_path):
    return create_app({"DATABASE": str(tmp_path / "test.db")})


@pytest.fixture
def client(app):
    return app.test_client()


def get_user(app, email):
    connection = get_connection(app.config["DATABASE"])
    user = connection.execute(
        "SELECT * FROM users WHERE email = ?", (email,)
    ).fetchone()
    connection.close()
    return user


def test_register_page_loads(client):
    response = client.get("/register")

    assert response.status_code == 200
    assert b"Create an account" in response.data


def test_register_with_valid_data_creates_user(client, app):
    response = client.post(
        "/register", data={"email": "user@example.com", "password": "secret1"}
    )

    assert response.status_code == 302
    assert get_user(app, "user@example.com") is not None


def test_password_is_stored_hashed(client, app):
    client.post("/register", data={"email": "user@example.com", "password": "secret1"})

    user = get_user(app, "user@example.com")

    assert user["password_hash"] != "secret1"
    assert check_password_hash(user["password_hash"], "secret1")


@pytest.mark.parametrize(
    "email", ["", "not-an-email", "missing@domain", "two words@example.com"]
)
def test_register_rejects_invalid_email(client, email):
    response = client.post("/register", data={"email": email, "password": "secret1"})

    assert response.status_code == 200
    assert b"valid email" in response.data


def test_register_rejects_short_password(client, app):
    response = client.post(
        "/register", data={"email": "user@example.com", "password": "12345"}
    )

    assert response.status_code == 200
    assert b"at least 6 characters" in response.data
    assert get_user(app, "user@example.com") is None


def test_register_rejects_duplicate_email(client):
    data = {"email": "user@example.com", "password": "secret1"}
    client.post("/register", data=data)

    response = client.post("/register", data=data)

    assert response.status_code == 200
    assert b"already registered" in response.data


def register(client, email="user@example.com", password="secret1"):
    return client.post("/register", data={"email": email, "password": password})


def login(client, email="user@example.com", password="secret1"):
    return client.post("/login", data={"email": email, "password": password})


def test_registration_logs_the_user_in_and_redirects_to_dashboard(client):
    response = register(client)

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/dashboard")
    assert client.get("/dashboard").status_code == 200


def test_login_page_loads(client):
    response = client.get("/login")

    assert response.status_code == 200
    assert b"Log in" in response.data


def test_successful_login_redirects_to_dashboard(client):
    register(client)

    response = login(client)

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/dashboard")


def test_dashboard_shows_logged_in_user(client):
    register(client)
    login(client)

    response = client.get("/dashboard")

    assert response.status_code == 200
    assert b"user@example.com" in response.data


def test_login_rejects_wrong_password(client):
    register(client)

    response = login(client, password="wrong-password")

    assert response.status_code == 200
    assert b"Invalid email or password" in response.data


def test_login_rejects_unknown_email(client):
    response = login(client, email="nobody@example.com")

    assert response.status_code == 200
    assert b"Invalid email or password" in response.data


def test_dashboard_requires_login(client):
    response = client.get("/dashboard")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")


def test_failed_registration_does_not_log_the_user_in(client):
    response = client.post(
        "/register", data={"email": "not-an-email", "password": "secret1"}
    )

    assert response.status_code == 200
    assert client.get("/dashboard").status_code == 302


def test_duplicate_registration_does_not_log_the_user_in(client):
    register(client)
    client.post("/logout")

    response = register(client)

    assert response.status_code == 200
    assert b"already registered" in response.data
    assert client.get("/dashboard").status_code == 302