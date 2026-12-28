from datetime import date

import pytest

from db import get_connection
from plants import calculate_status

TODAY = date(2026, 12, 28)


def get_user_id(app, email):
    connection = get_connection(app.config["DATABASE"])
    user = connection.execute(
        "SELECT id FROM users WHERE email = ?", (email,)
    ).fetchone()
    connection.close()
    return user["id"]


def insert_user(app, email):
    connection = get_connection(app.config["DATABASE"])
    cursor = connection.execute(
        "INSERT INTO users (email, password_hash) VALUES (?, ?)", (email, "hash")
    )
    connection.commit()
    user_id = cursor.lastrowid
    connection.close()
    return user_id


def insert_plant(app, user_id, name, interval, last_watered):
    connection = get_connection(app.config["DATABASE"])
    connection.execute(
        "INSERT INTO plants (user_id, name, watering_interval_days, last_watered)"
        " VALUES (?, ?, ?, ?)",
        (user_id, name, interval, last_watered),
    )
    connection.commit()
    connection.close()


@pytest.mark.parametrize(
    "last_watered, interval, expected_status, expected_next",
    [
        (date(2026, 12, 28), 7, "Healthy", date(2027, 1, 4)),
        (date(2026, 12, 22), 7, "Healthy", date(2026, 12, 29)),
        (date(2026, 12, 21), 7, "Needs Watering", date(2026, 12, 28)),
        (date(2026, 12, 1), 7, "Needs Watering", date(2026, 12, 8)),
    ],
)
def test_calculate_status(last_watered, interval, expected_status, expected_next):
    result = calculate_status(last_watered, interval, TODAY)

    assert result == (expected_status, expected_next)


def test_dashboard_shows_message_when_there_are_no_plants(logged_in_client):
    response = logged_in_client.get("/dashboard")

    assert response.status_code == 200
    assert b"no plants yet" in response.data


def test_dashboard_lists_a_new_plant_as_healthy(logged_in_client):
    logged_in_client.post(
        "/plants/add", data={"name": "Monstera", "watering_interval_days": "7"}
    )

    response = logged_in_client.get("/dashboard")

    assert b"Monstera" in response.data
    assert b"Healthy" in response.data
    assert b"Needs Watering" not in response.data


def test_dashboard_marks_an_overdue_plant(logged_in_client, app):
    user_id = get_user_id(app, "user@example.com")
    insert_plant(app, user_id, "Fern", 7, "2020-01-01")

    response = logged_in_client.get("/dashboard")

    assert b"Fern" in response.data
    assert b"Needs Watering" in response.data


def test_dashboard_shows_only_the_users_own_plants(logged_in_client, app):
    own_id = get_user_id(app, "user@example.com")
    other_id = insert_user(app, "other@example.com")
    insert_plant(app, own_id, "Own Fern", 7, "2026-12-01")
    insert_plant(app, other_id, "Secret Cactus", 7, "2026-12-01")

    response = logged_in_client.get("/dashboard")

    assert b"Own Fern" in response.data
    assert b"Secret Cactus" not in response.data


def test_dashboard_escapes_plant_names(logged_in_client):
    logged_in_client.post(
        "/plants/add",
        data={"name": "<b>Fern</b>", "watering_interval_days": "7"},
    )

    response = logged_in_client.get("/dashboard")

    assert b"&lt;b&gt;Fern&lt;/b&gt;" in response.data
    assert b"<b>Fern</b>" not in response.data