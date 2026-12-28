from datetime import date

import pytest

from db import get_connection


def get_plants(app):
    connection = get_connection(app.config["DATABASE"])
    plants = connection.execute("SELECT * FROM plants").fetchall()
    connection.close()
    return plants


def get_user_id(app, email):
    connection = get_connection(app.config["DATABASE"])
    user = connection.execute(
        "SELECT id FROM users WHERE email = ?", (email,)
    ).fetchone()
    connection.close()
    return user["id"]


def test_add_plant_page_requires_login(client):
    response = client.get("/plants/add")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")


def test_add_plant_page_loads(logged_in_client):
    response = logged_in_client.get("/plants/add")

    assert response.status_code == 200
    assert b"Add a plant" in response.data


def test_add_plant_creates_plant_for_logged_in_user(logged_in_client, app):
    response = logged_in_client.post(
        "/plants/add", data={"name": "Monstera", "watering_interval_days": "7"}
    )

    plants = get_plants(app)
    assert response.status_code == 302
    assert len(plants) == 1
    assert plants[0]["name"] == "Monstera"
    assert plants[0]["watering_interval_days"] == 7
    assert plants[0]["last_watered"] == date.today().isoformat()
    assert plants[0]["user_id"] == get_user_id(app, "user@example.com")


def test_add_plant_rejects_empty_name(logged_in_client, app):
    response = logged_in_client.post(
        "/plants/add", data={"name": "   ", "watering_interval_days": "7"}
    )

    assert response.status_code == 200
    assert b"cannot be empty" in response.data
    assert get_plants(app) == []


@pytest.mark.parametrize("interval", ["", "0", "-3", "abc", "2.5"])
def test_add_plant_rejects_invalid_interval(logged_in_client, app, interval):
    response = logged_in_client.post(
        "/plants/add", data={"name": "Monstera", "watering_interval_days": interval}
    )

    assert response.status_code == 200
    assert b"positive whole number" in response.data
    assert get_plants(app) == []


def test_add_plant_post_requires_login(client, app):
    response = client.post(
        "/plants/add", data={"name": "Monstera", "watering_interval_days": "7"}
    )

    assert response.status_code == 302
    assert get_plants(app) == []