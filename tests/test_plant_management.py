import pytest

from helpers import get_plant, get_user_id, insert_plant, insert_user


def make_plant(app, name="Fern", interval=7, last_watered="2026-12-01"):
    user_id = get_user_id(app, "user@example.com")
    return insert_plant(app, user_id, name, interval, last_watered)


def test_edit_page_shows_the_current_values(logged_in_client, app):
    plant_id = make_plant(app)

    response = logged_in_client.get(f"/plants/{plant_id}/edit")

    assert response.status_code == 200
    assert b'value="Fern"' in response.data
    assert b'value="7"' in response.data


def test_edit_updates_name_and_interval(logged_in_client, app):
    plant_id = make_plant(app)

    response = logged_in_client.post(
        f"/plants/{plant_id}/edit",
        data={"name": "Big Fern", "watering_interval_days": "10"},
    )

    plant = get_plant(app, plant_id)
    assert response.status_code == 302
    assert plant["name"] == "Big Fern"
    assert plant["watering_interval_days"] == 10


def test_edit_does_not_change_the_last_watered_date(logged_in_client, app):
    plant_id = make_plant(app, last_watered="2026-12-01")

    logged_in_client.post(
        f"/plants/{plant_id}/edit",
        data={"name": "Big Fern", "watering_interval_days": "10"},
    )

    assert get_plant(app, plant_id)["last_watered"] == "2026-12-01"


def test_edit_rejects_empty_name(logged_in_client, app):
    plant_id = make_plant(app)

    response = logged_in_client.post(
        f"/plants/{plant_id}/edit",
        data={"name": "   ", "watering_interval_days": "10"},
    )

    assert response.status_code == 200
    assert b"cannot be empty" in response.data
    assert get_plant(app, plant_id)["name"] == "Fern"


@pytest.mark.parametrize("interval", ["", "0", "-3", "abc", "2.5"])
def test_edit_rejects_invalid_interval(logged_in_client, app, interval):
    plant_id = make_plant(app)

    response = logged_in_client.post(
        f"/plants/{plant_id}/edit",
        data={"name": "Big Fern", "watering_interval_days": interval},
    )

    plant = get_plant(app, plant_id)
    assert response.status_code == 200
    assert b"positive whole number" in response.data
    assert plant["name"] == "Fern"
    assert plant["watering_interval_days"] == 7


def test_cannot_edit_another_users_plant(logged_in_client, app):
    other_id = insert_user(app, "other@example.com")
    plant_id = insert_plant(app, other_id, "Secret Cactus", 7, "2026-12-01")

    get_response = logged_in_client.get(f"/plants/{plant_id}/edit")
    post_response = logged_in_client.post(
        f"/plants/{plant_id}/edit",
        data={"name": "Hacked", "watering_interval_days": "1"},
    )

    assert get_response.status_code == 404
    assert post_response.status_code == 404
    assert get_plant(app, plant_id)["name"] == "Secret Cactus"


def test_edit_requires_login(client, app):
    owner_id = insert_user(app, "owner@example.com")
    plant_id = insert_plant(app, owner_id, "Fern", 7, "2026-12-01")

    response = client.get(f"/plants/{plant_id}/edit")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")


def test_delete_removes_the_plant(logged_in_client, app):
    plant_id = make_plant(app)

    response = logged_in_client.post(f"/plants/{plant_id}/delete")

    assert response.status_code == 302
    assert get_plant(app, plant_id) is None


def test_cannot_delete_another_users_plant(logged_in_client, app):
    other_id = insert_user(app, "other@example.com")
    plant_id = insert_plant(app, other_id, "Secret Cactus", 7, "2026-12-01")

    response = logged_in_client.post(f"/plants/{plant_id}/delete")

    assert response.status_code == 404
    assert get_plant(app, plant_id) is not None


def test_deleting_an_unknown_plant_returns_404(logged_in_client):
    response = logged_in_client.post("/plants/999/delete")

    assert response.status_code == 404


def test_delete_requires_login(client, app):
    owner_id = insert_user(app, "owner@example.com")
    plant_id = insert_plant(app, owner_id, "Fern", 7, "2026-12-01")

    response = client.post(f"/plants/{plant_id}/delete")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")
    assert get_plant(app, plant_id) is not None


def test_delete_with_get_is_not_allowed(logged_in_client, app):
    plant_id = make_plant(app)

    response = logged_in_client.get(f"/plants/{plant_id}/delete")

    assert response.status_code == 405


def test_dashboard_has_edit_and_delete_controls(logged_in_client, app):
    plant_id = make_plant(app)

    response = logged_in_client.get("/dashboard")

    assert f"/plants/{plant_id}/edit".encode() in response.data
    assert f"/plants/{plant_id}/delete".encode() in response.data