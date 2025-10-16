"""User endpoint tests."""

import pytest
from httpx import AsyncClient


async def get_auth_headers(client: AsyncClient, user_data: dict) -> dict:
    """Helper to get authentication headers."""
    await client.post("/api/v1/auth/register", json=user_data)
    login_response = await client.post(
        "/api/v1/auth/login",
        json={"email": user_data["email"], "password": user_data["password"]}
    )
    token = login_response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


class TestUsers:
    """Test user endpoints."""
    
    async def test_list_users_admin(self, client: AsyncClient, sample_admin_data, sample_user_data):
        """Test listing users as admin."""
        # Create admin and regular user
        admin_headers = await get_auth_headers(client, sample_admin_data)
        await client.post("/api/v1/auth/register", json=sample_user_data)
        
        # List users
        response = await client.get("/api/v1/users", headers=admin_headers)
        
        assert response.status_code == 200
        data = response.json()
        assert "data" in data
        assert len(data["data"]) >= 2
    
    async def test_list_users_non_admin(self, client: AsyncClient, sample_user_data):
        """Test listing users as non-admin (should fail)."""
        headers = await get_auth_headers(client, sample_user_data)
        
        response = await client.get("/api/v1/users", headers=headers)
        
        assert response.status_code == 403
    
    async def test_get_user(self, client: AsyncClient, sample_user_data):
        """Test getting user by ID."""
        headers = await get_auth_headers(client, sample_user_data)
        
        # Get profile to get user ID
        profile_response = await client.get("/api/v1/profile", headers=headers)
        user_id = profile_response.json()["id"]
        
        # Get user by ID
        response = await client.get(f"/api/v1/users/{user_id}", headers=headers)
        
        assert response.status_code == 200
        data = response.json()
        assert data["id"] == user_id
        assert data["email"] == sample_user_data["email"]
    
    async def test_update_user_self(self, client: AsyncClient, sample_user_data):
        """Test updating own user."""
        headers = await get_auth_headers(client, sample_user_data)
        
        # Get profile to get user ID
        profile_response = await client.get("/api/v1/profile", headers=headers)
        user_id = profile_response.json()["id"]
        
        # Update user
        update_data = {"name": "Updated Name"}
        response = await client.put(
            f"/api/v1/users/{user_id}",
            json=update_data,
            headers=headers
        )
        
        assert response.status_code == 200
        data = response.json()
        assert data["name"] == "Updated Name"
