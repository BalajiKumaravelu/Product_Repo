from main import app


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_home_page():
    response = client().get("/")
    assert response.status_code == 200
    assert b"Hello from Product_Repo" in response.data


def test_about_page():
    response = client().get("/about")
    assert response.status_code == 200
    assert b"practice working with Claude Code" in response.data


def test_unknown_page_returns_404():
    response = client().get("/does-not-exist")
    assert response.status_code == 404
