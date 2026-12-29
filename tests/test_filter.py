from datetime import date, timedelta

from helpers import get_user_id, insert_plant, insert_user


def days_ago(days):
    return (date.today() - timedelta(days=days)).isoformat()


def add_overdue_and_fresh_plants(app):
    user_id = get_user_id(app, "user@example.com")
    insert_plant(app, user_id, "Overdue Fern", 7, "2020-01-01")
    insert_plant(app, user_id, "Fresh Cactus", 30, days_ago(0))


def test_dashboard_without_filter_shows_all_plants(logged_in_client, app):
    add_overdue_and_fresh_plants(app)

    response = logged_in_client.get("/dashboard")

    assert b"Overdue Fern" in response.data
    assert b"Fresh Cactus" in response.data


def test_filter_shows_only_plants_that_need_watering(logged_in_client, app):
    add_overdue_and_fresh_plants(app)

    response = logged_in_client.get("/dashboard?filter=needs-watering")

    assert b"Overdue Fern" in response.data
    assert b"Fresh Cactus" not in response.data


def test_filter_includes_a_plant_due_today(logged_in_client, app):
    user_id = get_user_id(app, "user@example.com")
    insert_plant(app, user_id, "Due Today", 7, days_ago(7))

    response = logged_in_client.get("/dashboard?filter=needs-watering")

    assert b"Due Today" in response.data


def test_filter_excludes_a_plant_due_tomorrow(logged_in_client, app):
    user_id = get_user_id(app, "user@example.com")
    insert_plant(app, user_id, "Due Tomorrow", 7, days_ago(6))

    response = logged_in_client.get("/dashboard?filter=needs-watering")

    assert b"Due Tomorrow" not in response.data


def test_filter_shows_a_message_when_no_plant_needs_watering(logged_in_client, app):
    user_id = get_user_id(app, "user@example.com")
    insert_plant(app, user_id, "Fresh Cactus", 30, days_ago(0))

    response = logged_in_client.get("/dashboard?filter=needs-watering")

    assert response.status_code == 200
    assert b"No plant needs watering today" in response.data
    assert b"Fresh Cactus" not in response.data


def test_filter_shows_only_the_users_own_plants(logged_in_client, app):
    own_id = get_user_id(app, "user@example.com")
    other_id = insert_user(app, "other@example.com")
    insert_plant(app, own_id, "Own Fern", 7, "2020-01-01")
    insert_plant(app, other_id, "Secret Cactus", 7, "2020-01-01")

    response = logged_in_client.get("/dashboard?filter=needs-watering")

    assert b"Own Fern" in response.data
    assert b"Secret Cactus" not in response.data


def test_dashboard_offers_the_filter_link(logged_in_client):
    response = logged_in_client.get("/dashboard")

    assert b"filter=needs-watering" in response.data
    assert b"Show all plants" not in response.data


def test_filtered_dashboard_offers_a_link_to_show_all(logged_in_client):
    response = logged_in_client.get("/dashboard?filter=needs-watering")

    assert b"Show all plants" in response.data


def test_unknown_filter_value_shows_all_plants(logged_in_client, app):
    add_overdue_and_fresh_plants(app)

    response = logged_in_client.get("/dashboard?filter=something-else")

    assert b"Overdue Fern" in response.data
    assert b"Fresh Cactus" in response.data