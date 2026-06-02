"""Authentication endpoint tests."""

from app.crud.user import get_user_by_email


class TestAuth:
    """Authentication tests."""

    def test_register_user(self, client, db):
        """Test user registration."""
        response = client.post(
            "/api/v1/auth/register",
            json={
                "email": "newuser@example.com",
                "password": "securepassword123",
                "full_name": "New User",
            },
        )
        assert response.status_code == 201
        assert "access_token" in response.json()

    def test_login_success(self, client, test_user):
        """Test successful login."""
        response = client.post(
            "/api/v1/auth/login",
            data={
                "email": test_user.email,
                "password": "testpassword123",
            },
        )
        assert response.status_code == 200
        assert "access_token" in response.json()

    def test_login_invalid_password(self, client, test_user):
        """Test login with invalid password."""
        response = client.post(
            "/api/v1/auth/login",
            data={
                "email": test_user.email,
                "password": "wrongpassword",
            },
        )
        assert response.status_code == 401