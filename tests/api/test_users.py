import pytest
from utils.assertions import assert_status, assert_json_keys, assert_response_time


class TestGetUsers:

    @pytest.mark.smoke
    def test_get_users_returns_200(self, api):
        response = api.get("/users?page=1")
        assert_status(response, 200)

    def test_get_users_response_time(self, api):
        response = api.get("/users?page=1")
        assert_response_time(response, max_ms=2000)

    def test_get_users_has_required_keys(self, api):
        response = api.get("/users?page=1")
        assert_json_keys(response, ["page", "data", "total"])

    def test_get_single_user_returns_200(self, api):
        response = api.get("/users/2")
        assert_status(response, 200)
        assert_json_keys(response, ["data"])

    def test_get_nonexistent_user_returns_404(self, api):
        response = api.get("/users/9999")
        assert_status(response, 404)


class TestCreateUser:

    @pytest.mark.smoke
    def test_create_user_returns_201(self, api, new_user_payload):
        response = api.post("/users", json=new_user_payload)
        assert_status(response, 201)

    def test_create_user_response_has_id(self, api, new_user_payload):
        response = api.post("/users", json=new_user_payload)
        assert_json_keys(response, ["id", "name", "job", "createdAt"])

    @pytest.mark.parametrize("payload,expected_status", [
        ({"name": "Only Name"}, 201),
        ({}, 201),
    ])
    def test_create_user_edge_cases(self, api, payload, expected_status):
        response = api.post("/users", json=payload)
        assert_status(response, expected_status)


class TestDeleteUser:

    def test_delete_user_returns_204(self, api):
        response = api.delete("/users/2")
        assert_status(response, 204)