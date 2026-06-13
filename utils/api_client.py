import requests
from typing import Optional


class APIClient:
    """HTTP wrapper – minden teszt ezen keresztül kommunikál az API-val."""

    def __init__(self, base_url: str, token: Optional[str] = None):
        self.base_url = base_url.rstrip("/")
        self.session = requests.Session()
        self.session.headers.update({"Content-Type": "application/json"})
        if token:
            self.set_auth(token)

    def set_auth(self, token: str) -> None:
        """Bearer token beállítása – login után hívd meg."""
        self.session.headers.update({"Authorization": f"Bearer {token}"})

    def get(self, path: str, **kwargs) -> requests.Response:
        return self.session.get(f"{self.base_url}{path}", **kwargs)

    def post(self, path: str, json=None, **kwargs) -> requests.Response:
        return self.session.post(f"{self.base_url}{path}", json=json, **kwargs)

    def put(self, path: str, json=None, **kwargs) -> requests.Response:
        return self.session.put(f"{self.base_url}{path}", json=json, **kwargs)

    def delete(self, path: str, **kwargs) -> requests.Response:
        return self.session.delete(f"{self.base_url}{path}", **kwargs)

    def close(self) -> None:
        self.session.close()