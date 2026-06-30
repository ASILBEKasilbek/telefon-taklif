import pytest


@pytest.mark.django_db
class TestAuthAPI:
    def test_register(self, api_client):
        payload = {
            "username": "newuser",
            "email": "new@example.com",
            "password": "securepass123",
            "password_confirm": "securepass123",
        }
        response = api_client.post("/api/v1/auth/register/", payload, format="json")
        assert response.status_code == 201
        assert response.data["success"] is True
        assert response.data["data"]["username"] == "newuser"

    def test_login(self, api_client, user):
        response = api_client.post(
            "/api/v1/auth/login/",
            {"username": "testuser", "password": "testpass123"},
            format="json",
        )
        assert response.status_code == 200
        assert "access" in response.data
        assert "refresh" in response.data

    def test_profile(self, auth_client, user):
        response = auth_client.get("/api/v1/auth/profile/")
        assert response.status_code == 200
        assert response.data["data"]["username"] == "testuser"
