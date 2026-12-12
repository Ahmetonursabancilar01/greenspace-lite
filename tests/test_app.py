from app import create_app


def test_home_page_returns_200(tmp_path):
    app = create_app({"DATABASE": str(tmp_path / "test.db")})
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"GreenSpace Lite" in response.data