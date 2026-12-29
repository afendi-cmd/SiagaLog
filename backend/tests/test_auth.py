"""
Tests for authentication endpoints
"""
import pytest
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register_user():
    """Test user registration"""
    response = client.post(
        "/api/auth/register",
        json={
            "name": "Test User",
            "email": "test@example.com",
            "password": "testpassword123",
            "role": "reporter"
        }
    )
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "test@example.com"
    assert data["name"] == "Test User"
    assert "password" not in data  # Password should not be in response

def test_register_duplicate_email():
    """Test registering with duplicate email"""
    # First registration
    client.post(
        "/api/auth/register",
        json={
            "name": "User One",
            "email": "duplicate@example.com",
            "password": "password123"
        }
    )
    
    # Second registration with same email should fail
    response = client.post(
        "/api/auth/register",
        json={
            "name": "User Two",
            "email": "duplicate@example.com",
            "password": "password456"
        }
    )
    assert response.status_code == 400
    assert "already registered" in response.json()["detail"].lower()

def test_login_success():
    """Test successful login"""
    # Register user first
    client.post(
        "/api/auth/register",
        json={
            "name": "Login Test",
            "email": "login@example.com",
            "password": "loginpass123"
        }
    )
    
    # Login
    response = client.post(
        "/api/auth/login",
        data={
            "username": "login@example.com",
            "password": "loginpass123"
        }
    )
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_wrong_password():
    """Test login with wrong password"""
    response = client.post(
        "/api/auth/login",
        data={
            "username": "login@example.com",
            "password": "wrongpassword"
        }
    )
    assert response.status_code == 401

def test_get_current_user():
    """Test getting current user info"""
    # Register and login
    client.post(
        "/api/auth/register",
        json={
            "name": "Current User",
            "email": "current@example.com",
            "password": "currentpass123"
        }
    )
    
    login_response = client.post(
        "/api/auth/login",
        data={
            "username": "current@example.com",
            "password": "currentpass123"
        }
    )
    token = login_response.json()["access_token"]
    
    # Get current user
    response = client.get(
        "/api/auth/me",
        headers={"Authorization": f"Bearer {token}"}
    )
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == "current@example.com"

def test_get_current_user_no_token():
    """Test accessing /me without token"""
    response = client.get("/api/auth/me")
    assert response.status_code == 401
