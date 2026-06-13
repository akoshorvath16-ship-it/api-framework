import pytest
from utils.assertions import assert_status, assert_json_keys, assert_response_time


class TestGetPosts:

    @pytest.mark.smoke
    def test_get_users_list_returns_200(self, api):
        response = api.get("/users?page=2")
        assert_status(response, 200)

    def test_get_users_page2_has_data(self, api):
        response = api.get("/users?page=2")
        body = response.json()
        assert len(body["data"]) > 0, "A második oldalon nincs adat"

    def test_get_users_pagination(self, api):
        response = api.get("/users?page=2")
        body = response.json()
        assert body["page"] == 2, f"Várt oldal: 2, kapott: {body['page']}"

    def test_get_users_response_time(self, api):
        response = api.get("/users?page=2")
        assert_response_time(response, max_ms=2000)


class TestUpdateUser:

    @pytest.mark.smoke
    def test_update_user_returns_200(self, api):
        response = api.put("/users/2", json={"name": "Updated Name", "job": "SDET"})
        assert_status(response, 200)

    def test_update_user_response_has_updated_at(self, api):
        response = api.put("/users/2", json={"name": "Updated Name", "job": "SDET"})
        assert_json_keys(response, ["name", "job", "updatedAt"])

    def test_update_user_name_is_correct(self, api):
        new_name = "János Kovács"
        response = api.put("/users/2", json={"name": new_name, "job": "SDET"})
        assert response.json()["name"] == new_name


class TestRegister:

    def test_register_successful(self, api):
        response = api.post("/register", json={
            "email": "eve.holt@reqres.in",
            "password": "pistol"
        })
        assert_status(response, 200)
        assert_json_keys(response, ["id", "token"])

    def test_register_missing_password_returns_400(self, api):
        response = api.post("/register", json={
            "email": "eve.holt@reqres.in"
        })
        assert_status(response, 400)

    def test_register_invalid_email_returns_400(self, api):
        response = api.post("/register", json={
            "email": "invalid@unknown.com",
            "password": "password123"
        })
        assert_status(response, 400)