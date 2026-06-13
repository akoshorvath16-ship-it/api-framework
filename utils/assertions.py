import requests


def assert_status(response: requests.Response, expected: int) -> None:
    """Státuszkód ellenőrzés részletes hibaüzenettel."""
    assert response.status_code == expected, (
        f"Várt: {expected}, kapott: {response.status_code}\n"
        f"Body: {response.text[:300]}"
    )


def assert_json_keys(response: requests.Response, keys: list) -> None:
    """Ellenőrzi, hogy a JSON response tartalmazza-e a várt kulcsokat."""
    body = response.json()
    for key in keys:
        assert key in body, f"Hiányzó kulcs: '{key}' – body: {body}"


def assert_response_time(response: requests.Response, max_ms: int = 2000) -> None:
    """Válaszidő ellenőrzés milliszekundumban."""
    elapsed = response.elapsed.total_seconds() * 1000
    assert elapsed < max_ms, (
        f"Túl lassú válasz: {elapsed:.0f}ms (max: {max_ms}ms)"
    )