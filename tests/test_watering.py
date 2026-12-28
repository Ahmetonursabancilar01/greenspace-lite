from datetime import date

from helpers import get_plant, get_user_id, insert_plant, insert_user


def test_watering_sets_last_watered_to_today(logged_in_client, app):
    user_id = get_user_id(app, "user@example.com")
    plant_id = insert_plant(app, user_id, "Fern", 7, "2020-01-01")

    response = logged_in_client.post(f"/plants/{plant_id}/water")

    assert response.status_code == 302
    assert get_plant(app, plant_id)["last_watered"] == date.today().isoformat()


def test_watered_plant_is_healthy_on_the_dashboard(logged_in_client, app):
    user_id = get_user_id(app, "user@example.com")
    plant_id = insert_plant(app, user_id, "Fern", 7, "2020-01-01")
    before = logged_in_client.get("/dashboard")
    assert b"Needs Watering" in before.data

    logged_in_client.post(f"/plants/{plant_id}/water")

    after = logged_in_client.get("/dashboard")
    assert b"Needs Watering" not in after.data
    assert b"Healthy" in after.data


def test_dashboard_has_a_water_button_for_each_plant(logged_in_client, app):
    user_id = get_user_id(app, "user@example.com")
    plant_id = insert_plant(app, user_id, "Fern", 7, "2020-01-01")

    response = logged_in_client.get("/dashboard")

    assert f"/plants/{plant_id}/water".encode() in response.data


def test_cannot_water_another_users_plant(logged_in_client, app):
    other_id = insert_user(app, "other@example.com")
    plant_id = insert_plant(app, other_id, "Secret Cactus", 7, "2020-01-01")

    response = logged_in_client.post(f"/plants/{plant_id}/water")

    assert response.status_code == 404
    assert get_plant(app, plant_id)["last_watered"] == "2020-01-01"


def test_watering_an_unknown_plant_returns_404(logged_in_client):
    response = logged_in_client.post("/plants/999/water")

    assert response.status_code == 404


def test_watering_requires_login(client, app):
    owner_id = insert_user(app, "owner@example.com")
    plant_id = insert_plant(app, owner_id, "Fern", 7, "2020-01-01")

    response = client.post(f"/plants/{plant_id}/water")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")
    assert get_plant(app, plant_id)["last_watered"] == "2020-01-01"


def test_watering_with_get_is_not_allowed(logged_in_client, app):
    user_id = get_user_id(app, "user@example.com")
    plant_id = insert_plant(app, user_id, "Fern", 7, "2020-01-01")

    response = logged_in_client.get(f"/plants/{plant_id}/water")

    assert response.status_code == 405