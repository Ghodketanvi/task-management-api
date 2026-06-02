"""Task endpoint tests."""

from app.crud.task import get_task


class TestTasks:
    """Task endpoint tests."""

    @pytest.fixture
    def token(self, client, test_user):
        """Get authentication token."""
        response = client.post(
            "/api/v1/auth/login",
            data={
                "email": test_user.email,
                "password": "testpassword123",
            },
        )
        return response.json()["access_token"]

    def test_create_task(self, client, token, test_category):
        """Test creating a task."""
        response = client.post(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {token}"},
            json={
                "title": "New Task",
                "description": "A new task",
                "priority": "high",
                "category_id": test_category.id,
            },
        )
        assert response.status_code == 201
        assert response.json()["title"] == "New Task"

    def test_list_tasks(self, client, token, test_task):
        """Test listing tasks."""
        response = client.get(
            "/api/v1/tasks",
            headers={"Authorization": f"Bearer {token}"},
        )
        assert response.status_code == 200
        assert len(response.json()) > 0

    def test_update_task(self, client, token, test_task, db):
        """Test updating a task."""
        response = client.put(
            f"/api/v1/tasks/{test_task.id}",
            headers={"Authorization": f"Bearer {token}"},
            json={"title": "Updated Task"},
        )
        assert response.status_code == 200
        assert response.json()["title"] == "Updated Task"

    def test_delete_task(self, client, token, test_task, db):
        """Test deleting a task."""
        response = client.delete(
            f"/api/v1/tasks/{test_task.id}",
            headers={"Authorization": f"Bearer {token}"},
        )
        assert response.status_code == 204