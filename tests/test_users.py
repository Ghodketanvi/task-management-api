"""User endpoint tests."""

from app.crud.user import get_user


class TestUsers:
    """User endpoint tests."""

    def test_get_current_user_profile(self, client, test_user):
        """Test getting current user profile."""
        login_response = client.post(
            "/api/v1/auth/login",
            data={
                "email": test_user.email,
                "password": "testpassword123",
            },
        )
        token = login_response.json()["access_token"]

        response = client.get(
            "/api/v1/users/me",
            headers={"Authorization": f"Bearer {token}"},
        )
        assert response.status_code == 200
        assert response.json()["email"] == test_user.email

    def test_update_user_profile(self, client, test_user, db):
        """Test updating user profile."""
        login_response = client.post(
            "/api/v1/auth/login",
            data={
                "email": test_user.email,
                "password": "testpassword123",
            },
        )
        token = login_response.json()["access_token"]

        response = client.put(
            "/api/v1/users/me",
            headers={"Authorization": f"Bearer {token}"},
            json={"full_name": "Updated Name"},
        )
        assert response.status_code == 200
        assert response.json()["full_name"] == "Updated Name"