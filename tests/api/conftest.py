import pytest
import requests

BASE_URL = "https://dummyjson.com"


@pytest.fixture(scope="session")
def base_url() -> str:
    return BASE_URL


@pytest.fixture(scope="session")
def api_session():
    session = requests.Session()
    session.headers.update({"Content-Type": "application/json"})
    yield session
    session.close()


@pytest.fixture(scope="session")
def auth_headers(api_session, base_url) -> dict:
    payload = {
        "username": "emilys",
        "password": "emilyspass",
        "expiresInMins": 30,
    }
    response = api_session.post(f"{base_url}/auth/login", json=payload)
    assert response.status_code == 200, f"Ошибка авторизации в фикстуре: {response.text}"

    token = response.json()["accessToken"]
    return {"Authorization": f"Bearer {token}"}

