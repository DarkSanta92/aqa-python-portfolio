from models.api_models import LoginResponse


def test_successful_login(api_session, api_base_url):
    payload = {"username": "emilys", "password": "emilyspass"}
    response = api_session.post(f"{api_base_url}/auth/login", json=payload)

    assert response.status_code == 200
    data = LoginResponse(**response.json())
    assert data.username == "emilys"


def test_invalid_login_returns_400(api_session, api_base_url):
    payload = {"username": "emilys", "password": "wrong_password"}
    response = api_session.post(f"{api_base_url}/auth/login", json=payload)

    assert response.status_code == 400
    assert "message" in response.json()


def test_get_current_user_with_token(api_session, api_base_url, auth_headers):
    response = api_session.get(f"{api_base_url}/auth/me", headers=auth_headers)

    assert response.status_code == 200
    assert response.json()["username"] == "emilys"
