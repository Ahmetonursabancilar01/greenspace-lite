from helpers import get_all_plants, get_plant, get_user_id, insert_plant, insert_user

LONG_NOTE = "x" * 201
MAX_NOTE = "x" * 200


def make_plant(app, note=""):
    user_id = get_user_id(app, "user@example.com")
    return insert_plant(app, user_id, "Fern", 7, "2026-12-01", note=note)


def add_form(note):
    return {"name": "Monstera", "watering_interval_days": "7", "note": note}


def edit_form(note):
    return {"name": "Fern", "watering_interval_days": "7", "note": note}


def test_add_plant_stores_the_note(logged_in_client, app):
    response = logged_in_client.post(
        "/plants/add", data=add_form("Likes indirect light")
    )

    assert response.status_code == 302
    assert get_all_plants(app)[0]["note"] == "Likes indirect light"


def test_add_plant_without_a_note_stores_an_empty_note(logged_in_client, app):
    logged_in_client.post(
        "/plants/add", data={"name": "Monstera", "watering_interval_days": "7"}
    )

    assert get_all_plants(app)[0]["note"] == ""


def test_add_plant_rejects_a_note_over_200_characters(logged_in_client, app):
    response = logged_in_client.post("/plants/add", data=add_form(LONG_NOTE))

    assert response.status_code == 200
    assert b"at most 200 characters" in response.data
    assert get_all_plants(app) == []


def test_add_plant_accepts_a_note_of_exactly_200_characters(logged_in_client, app):
    response = logged_in_client.post("/plants/add", data=add_form(MAX_NOTE))

    assert response.status_code == 302
    assert get_all_plants(app)[0]["note"] == MAX_NOTE


def test_edit_changes_the_note(logged_in_client, app):
    plant_id = make_plant(app, note="Old note")

    logged_in_client.post(f"/plants/{plant_id}/edit", data=edit_form("New note"))

    assert get_plant(app, plant_id)["note"] == "New note"


def test_edit_can_remove_the_note(logged_in_client, app):
    plant_id = make_plant(app, note="Old note")

    logged_in_client.post(f"/plants/{plant_id}/edit", data=edit_form(""))

    assert get_plant(app, plant_id)["note"] == ""


def test_edit_rejects_a_note_over_200_characters(logged_in_client, app):
    plant_id = make_plant(app, note="Old note")

    response = logged_in_client.post(
        f"/plants/{plant_id}/edit", data=edit_form(LONG_NOTE)
    )

    assert response.status_code == 200
    assert b"at most 200 characters" in response.data
    assert get_plant(app, plant_id)["note"] == "Old note"


def test_edit_page_shows_the_current_note(logged_in_client, app):
    plant_id = make_plant(app, note="Likes indirect light")

    response = logged_in_client.get(f"/plants/{plant_id}/edit")

    assert b"Likes indirect light" in response.data


def test_dashboard_shows_the_note_escaped(logged_in_client, app):
    make_plant(app, note="<i>sun</i>")

    response = logged_in_client.get("/dashboard")

    assert b"&lt;i&gt;sun&lt;/i&gt;" in response.data
    assert b"<i>sun</i>" not in response.data


def test_cannot_change_another_users_note(logged_in_client, app):
    other_id = insert_user(app, "other@example.com")
    plant_id = insert_plant(
        app, other_id, "Secret Cactus", 7, "2026-12-01", note="Private"
    )

    response = logged_in_client.post(
        f"/plants/{plant_id}/edit",
        data={"name": "Hacked", "watering_interval_days": "1", "note": "Hacked note"},
    )

    assert response.status_code == 404
    assert get_plant(app, plant_id)["note"] == "Private"