def test_logout_redirects_to_login(logged_in_client):
    response = logged_in_client.post("/logout")

    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")


def test_dashboard_needs_login_again_after_logout(logged_in_client):
    assert logged_in_client.get("/dashboard").status_code == 200

    logged_in_client.post("/logout")

    response = logged_in_client.get("/dashboard")
    assert response.status_code == 302
    assert response.headers["Location"].endswith("/login")


def test_logout_with_get_is_not_allowed(logged_in_client):
    response = logged_in_client.get("/logout")

    assert response.status_code == 405


def test_dashboard_has_a_logout_button(logged_in_client):
    response = logged_in_client.get("/dashboard")

    assert b'action="/logout"' in response.data