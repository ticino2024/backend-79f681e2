"""Todo endpoint tests."""

import pytest
from httpx import AsyncClient


async def get_auth_headers(client: AsyncClient, user_data: dict) -> dict:
    """Helper to get authentication headers."""
    # Register and login
    await client.post("/api/v1/auth/register", json=user_data)
    login_response = await client.post(
        "/api/v1/auth/login",
        json={"email": user_data["email"], "password": user_data["password"]}
    )
    token = login_response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


class TestTodos:
    """Test todo endpoints."""
    
    async def test_create_todo(self, client: AsyncClient, sample_user_data, sample_todo_data):
        """Test todo creation."""
        headers = await get_auth_headers(client, sample_user_data)
        
        response = await client.post(
            "/api/v1/todos",
            json=sample_todo_data,
            headers=headers
        )
        
        assert response.status_code == 201
        data = response.json()
        assert data["title"] == sample_todo_data["title"]
        assert data["description"] == sample_todo_data["description"]
        assert "id" in data
    
    async def test_create_todo_unauthorized(self, client: AsyncClient, sample_todo_data):
        """Test todo creation without authentication."""
        response = await client.post("/api/v1/todos", json=sample_todo_data)
        assert response.status_code == 403
    
    async def test_list_todos(self, client: AsyncClient, sample_user_data, sample_todo_data):
        """Test listing todos."""
        headers = await get_auth_headers(client, sample_user_data)
        
        # Create a todo
        await client.post("/api/v1/todos", json=sample_todo_data, headers=headers)
        
        # List todos
        response = await client.get("/api/v1/todos", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "data" in data
        assert len(data["data"]) == 1
        assert data["total"] == 1
    
    async def test_get_todo(self, client: AsyncClient, sample_user_data, sample_todo_data):
        """Test getting a specific todo."""
        headers = await get_auth_headers(client, sample_user_data)
        
        # Create a todo
        create_response = await client.post(
            "/api/v1/todos",
            json=sample_todo_data,
            headers=headers
        )
        todo_id = create_response.json()["id"]
        
        # Get the todo
        response = await client.get(f"/api/v1/todos/{todo_id}", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == todo_id
        assert data["title"] == sample_todo_data["title"]
    
    async def test_update_todo(self, client: AsyncClient, sample_user_data, sample_todo_data):
        """Test updating a todo."""
        headers = await get_auth_headers(client, sample_user_data)
        
        # Create a todo
        create_response = await client.post(
            "/api/v1/todos",
            json=sample_todo_data,
            headers=headers
        )
        todo_id = create_response.json()["id"]
        
        # Update the todo
        update_data = {"title": "Updated Todo", "status": "completed"}
        response = await client.put(
            f"/api/v1/todos/{todo_id}",
            json=update_data,
            headers=headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["title"] == "Updated Todo"
        assert data["status"] == "completed"
        assert data["completed"] is True
    
    async def test_delete_todo(self, client: AsyncClient, sample_user_data, sample_todo_data):
        """Test deleting a todo."""
        headers = await get_auth_headers(client, sample_user_data)
        
        # Create a todo
        create_response = await client.post(
            "/api/v1/todos",
            json=sample_todo_data,
            headers=headers
        )
        todo_id = create_response.json()["id"]
        
        # Delete the todo
        response = await client.delete(f"/api/v1/todos/{todo_id}", headers=headers)
        
        assert response.status_code == 204
        
        # Verify todo is deleted
        get_response = await client.get(f"/api/v1/todos/{todo_id}", headers=headers)
        assert get_response.status_code == 404
