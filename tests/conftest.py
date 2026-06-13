import pytest
import os
from dotenv import load_dotenv
from utils.api_client import APIClient

load_dotenv()

BASE_URL = "https://reqres.in/api"
API_KEY = os.getenv("REQRES_API_KEY")


@pytest.fixture(scope="session")
def api() -> APIClient:
    """Megosztott API client – az egész session alatt él."""
    client = APIClient(BASE_URL)
    client.session.headers.update({"x-api-key": API_KEY})
    yield client
    client.close()


@pytest.fixture(scope="session")
def authenticated_api() -> APIClient:
    """Bejelentkezett API client – auth tokent igénylő tesztekhez."""
    client = APIClient(BASE_URL)
    client.session.headers.update({"x-api-key": API_KEY})
    response = client.post("/login", json={
        "email": "eve.holt@reqres.in",
        "password": "cityslicka"
    })
    assert response.status_code == 200, "Login fixture sikertelen"
    token = response.json()["token"]
    client.set_auth(token)
    yield client
    client.close()


@pytest.fixture
def new_user_payload() -> dict:
    """Teszt user payload – minden tesztnél friss példány."""
    return {"name": "Test User", "job": "QA Engineer"}