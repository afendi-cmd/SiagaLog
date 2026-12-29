# 🧪 PRD v2.0 - TESTING GUIDE

> **Version:** 2.0  
> **Date:** 29 Desember 2026  
> **Purpose:** Complete testing strategy & examples

---

## 🎯 TESTING STRATEGY

### Testing Pyramid

```
         /\
        /  \  E2E Tests (5%)
       /____\
      /      \  Integration Tests (15%)
     /________\
    /          \  Unit Tests (80%)
   /____________\
```

**Target Coverage:** 80% overall

---

## 🔧 TEST SETUP

### Install Dependencies

```bash
pip install pytest pytest-asyncio pytest-cov httpx faker
```

### Project Structure

```
backend/
├── tests/
│   ├── __init__.py
│   ├── conftest.py          # Fixtures
│   ├── test_auth.py         # Auth tests
│   ├── test_disasters.py    # Disaster tests
│   ├── test_deliveries.py   # Delivery tests
│   ├── test_users.py        # User tests
│   ├── test_ai.py           # AI tests
│   └── test_concurrency.py  # Concurrency tests
```

### conftest.py (Shared Fixtures)

```python
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.main import app
from app.database import get_db
from app.models.base import Base

# Test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

@pytest.fixture(scope="function")
def db():
    """Create fresh database for each test"""
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()
        Base.metadata.drop_all(bind=engine)

@pytest.fixture(scope="function")
def client(db):
    """Test client with database"""
    def override_get_db():
        try:
            yield db
        finally:
            pass
    
    app.dependency_overrides[get_db] = override_get_db
    with TestClient(app) as c:
        yield c
    app.dependency_overrides.clear()

@pytest.fixture
def test_user(client):
    """Create test user"""
    response = client.post("/api/auth/register", json={
        "name": "Test User",
        "email": "test@example.com",
        "password": "TestPass123!",
        "role": "coordinator"
    })
    return response.json()

@pytest.fixture
def auth_token(client, test_user):
    """Get auth token"""
    response = client.post("/api/auth/login", data={
        "username": "test@example.com",
        "password": "TestPass123!"
    })
    return response.json()["access_token"]

@pytest.fixture
def auth_headers(auth_token):
    """Auth headers"""
    return {"Authorization": f"Bearer {auth_token}"}
```

---

## ✅ UNIT TESTS

### Test Auth Service

```python
# tests/test_auth.py
import pytest
from app.services.auth_service import get_password_hash, verify_password, create_access_token

def test_password_hashing():
    """Test password hashing and verification"""
    password = "SecurePass123!"
    hashed = get_password_hash(password)
    
    assert hashed != password
    assert verify_password(password, hashed) == True
    assert verify_password("WrongPass", hashed) == False

def test_jwt_token_creation():
    """Test JWT token creation"""
    token = create_access_token({"sub": "test@example.com"})
    
    assert token is not None
    assert isinstance(token, str)
    assert len(token) > 50  # JWT tokens are long

def test_user_registration(client):
    """Test user registration endpoint"""
    response = client.post("/api/auth/register", json={
        "name": "John Doe",
        "email": "john@example.com",
        "password": "SecurePass123!",
        "role": "reporter"
    })
    
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == "john@example.com"
    assert data["role"] == "reporter"
    assert "password" not in data  # Password should not be returned

def test_duplicate_email_registration(client, test_user):
    """Test duplicate email registration fails"""
    response = client.post("/api/auth/register", json={
        "name": "Another User",
        "email": "test@example.com",  # Same email
        "password": "AnotherPass123!",
        "role": "reporter"
    })
    
    assert response.status_code == 400
    assert "already registered" in response.json()["detail"]

def test_login_success(client, test_user):
    """Test successful login"""
    response = client.post("/api/auth/login", data={
        "username": "test@example.com",
        "password": "TestPass123!"
    })
    
    assert response.status_code == 200
    data = response.json()
    assert "access_token" in data
    assert data["token_type"] == "bearer"

def test_login_invalid_credentials(client, test_user):
    """Test login with wrong password"""
    response = client.post("/api/auth/login", data={
        "username": "test@example.com",
        "password": "WrongPassword"
    })
    
    assert response.status_code == 401
```

---

### Test Disaster Service

```python
# tests/test_disasters.py
import pytest
from datetime import datetime

def test_create_disaster(client, auth_headers):
    """Test disaster creation"""
    response = client.post("/api/disasters/", headers=auth_headers, json={
        "type": "gempa",
        "title": "Gempa Bumi Test",
        "description": "Test earthquake",
        "location": "Test City",
        "latitude": -6.9175,
        "longitude": 107.6191,
        "severity": "berat",
        "affected_people": 500,
        "casualties": 10,
        "damaged_buildings": 50,
        "occurred_at": "2024-01-10T10:00:00"
    })
    
    assert response.status_code == 201
    data = response.json()
    assert data["type"] == "gempa"
    assert data["disaster_code"].startswith("GEMPA-")
    assert data["status"] == "dilaporkan"
    assert data["priority_score"] == 0.0  # Not calculated yet

def test_list_disasters(client, auth_headers):
    """Test listing disasters with filters"""
    # Create some disasters first
    for i in range(5):
        client.post("/api/disasters/", headers=auth_headers, json={
            "type": "banjir" if i % 2 == 0 else "gempa",
            "title": f"Disaster {i}",
            "description": "Test",
            "location": "Test City",
            "latitude": -6.9175,
            "longitude": 107.6191,
            "severity": "sedang",
            "affected_people": 100,
            "occurred_at": "2024-01-10T10:00:00"
        })
    
    # List all
    response = client.get("/api/disasters/", headers=auth_headers)
    assert response.status_code == 200
    assert len(response.json()) == 5
    
    # Filter by type
    response = client.get("/api/disasters/?type=banjir", headers=auth_headers)
    data = response.json()
    assert all(d["type"] == "banjir" for d in data)

def test_calculate_priority(client, auth_headers):
    """Test priority score calculation"""
    # Create disaster
    response = client.post("/api/disasters/", headers=auth_headers, json={
        "type": "gempa",
        "title": "High Priority Disaster",
        "description": "Very severe",
        "location": "Test City",
        "latitude": -6.9175,
        "longitude": 107.6191,
        "severity": "sangat_berat",
        "affected_people": 1000,
        "casualties": 50,
        "damaged_buildings": 200,
        "occurred_at": "2024-01-10T10:00:00"
    })
    disaster_id = response.json()["id"]
    
    # Calculate priority
    response = client.post(
        f"/api/disasters/{disaster_id}/calculate-priority",
        headers=auth_headers
    )
    
    assert response.status_code == 200
    data = response.json()
    assert data["priority_score"] > 80  # Should be high priority
    assert "breakdown" in data
```

---

## 🔄 INTEGRATION TESTS

### Test Full Delivery Lifecycle

```python
# tests/test_deliveries.py
import pytest

@pytest.fixture
def sample_disaster(client, auth_headers):
    """Create sample disaster"""
    response = client.post("/api/disasters/", headers=auth_headers, json={
        "type": "gempa",
        "title": "Test Disaster",
        "description": "Test",
        "location": "Cianjur",
        "latitude": -6.9175,
        "longitude": 107.6191,
        "severity": "berat",
        "affected_people": 500,
        "occurred_at": "2024-01-10T10:00:00"
    })
    return response.json()

@pytest.fixture
def sample_warehouse(client, auth_headers):
    """Create sample warehouse"""
    response = client.post("/api/warehouses/", headers=auth_headers, json={
        "name": "Test Warehouse",
        "address": "Test Address",
        "latitude": -6.2088,
        "longitude": 106.8456,
        "capacity_m3": 500.0
    })
    return response.json()

def test_full_delivery_lifecycle(client, auth_headers, sample_warehouse, sample_disaster, test_user):
    """Test complete delivery flow: create → start → arrive → complete"""
    
    # 1. Create delivery
    response = client.post("/api/deliveries/", headers=auth_headers, json={
        "warehouse_id": sample_warehouse["id"],
        "driver_id": test_user["id"],
        "vehicle_number": "B 1234 XYZ",
        "scheduled_at": "2024-01-15T10:00:00",
        "stops": [
            {
                "disaster_id": sample_disaster["id"],
                "stop_order": 1,
                "items": [
                    {"item_name": "Beras", "qty": 100, "unit": "kg"},
                    {"item_name": "Air", "qty": 50, "unit": "galon"}
                ]
            }
        ]
    })
    
    assert response.status_code == 201
    delivery = response.json()
    delivery_id = delivery["id"]
    stop_id = delivery["stops"][0]["id"]
    assert delivery["status"] == "pending"
    
    # 2. Start delivery
    response = client.post(
        f"/api/deliveries/{delivery_id}/start",
        headers=auth_headers,
        json={"actual_latitude": -6.2088, "actual_longitude": 106.8456}
    )
    
    assert response.status_code == 200
    assert response.json()["status"] == "in_transit"
    
    # 3. Arrive at stop
    response = client.post(
        f"/api/deliveries/stops/{stop_id}/arrive",
        headers=auth_headers,
        json={"actual_latitude": -6.9175, "actual_longitude": 107.6191}
    )
    
    assert response.status_code == 200
    assert response.json()["status"] == "arrived"
    
    # 4. Complete stop
    response = client.post(
        f"/api/deliveries/stops/{stop_id}/complete",
        headers=auth_headers,
        json={
            "received_by_name": "Pak RT",
            "received_by_phone": "08123456789",
            "notes": "Diterima dengan baik"
        }
    )
    
    assert response.status_code == 200
    assert response.json()["status"] == "completed"
    
    # 5. Complete delivery
    response = client.post(
        f"/api/deliveries/{delivery_id}/complete",
        headers=auth_headers,
        json={"notes": "Selesai"}
    )
    
    assert response.status_code == 200
    assert response.json()["status"] == "delivered"
```

---

## 🔒 CONCURRENCY TESTS

### Test Race Conditions

```python
# tests/test_concurrency.py
import pytest
import threading
from concurrent.futures import ThreadPoolExecutor

def test_concurrent_delivery_creation(client, auth_headers, sample_warehouse):
    """Test that concurrent delivery creation doesn't cause issues"""
    
    results = []
    errors = []
    
    def create_delivery(index):
        try:
            response = client.post("/api/deliveries/", headers=auth_headers, json={
                "warehouse_id": sample_warehouse["id"],
                "driver_id": 1,
                "vehicle_number": f"B {index:04d} XYZ",
                "scheduled_at": "2024-01-15T10:00:00",
                "stops": [
                    {
                        "disaster_id": 1,
                        "stop_order": 1,
                        "items": [{"item_name": "Beras", "qty": 10, "unit": "kg"}]
                    }
                ]
            })
            results.append(response.json())
        except Exception as e:
            errors.append(str(e))
    
    # Create 10 deliveries concurrently
    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = [executor.submit(create_delivery, i) for i in range(10)]
        for future in futures:
            future.result()
    
    # All should succeed
    assert len(results) == 10
    assert len(errors) == 0
    
    # All should have unique codes
    codes = [r["delivery_code"] for r in results]
    assert len(codes) == len(set(codes))  # All unique

def test_idempotency_concurrent_retries(client, auth_headers):
    """Test idempotency with concurrent retries"""
    
    idempotency_key = "test-concurrent-key"
    
    results = []
    
    def create_with_same_key():
        response = client.post(
            "/api/deliveries/",
            headers={**auth_headers, "X-Idempotency-Key": idempotency_key},
            json={
                "warehouse_id": 1,
                "driver_id": 1,
                "vehicle_number": "B 1234 XYZ",
                "scheduled_at": "2024-01-15T10:00:00",
                "stops": [
                    {
                        "disaster_id": 1,
                        "stop_order": 1,
                        "items": [{"item_name": "Beras", "qty": 100, "unit": "kg"}]
                    }
                ]
            }
        )
        results.append(response.json())
    
    # 5 concurrent requests with same idempotency key
    with ThreadPoolExecutor(max_workers=5) as executor:
        futures = [executor.submit(create_with_same_key) for _ in range(5)]
        for future in futures:
            future.result()
    
    # All should return same delivery (idempotent)
    delivery_ids = [r["id"] for r in results]
    assert len(set(delivery_ids)) == 1  # Only 1 unique ID
```

---

## ⚡ PERFORMANCE TESTS

### Load Testing with Locust

```python
# tests/locustfile.py
from locust import HttpUser, task, between

class DisasterLogisticsUser(HttpUser):
    wait_time = between(1, 3)
    
    def on_start(self):
        """Login once at start"""
        response = self.client.post("/api/auth/login", data={
            "username": "test@example.com",
            "password": "TestPass123!"
        })
        self.token = response.json()["access_token"]
        self.headers = {"Authorization": f"Bearer {self.token}"}
    
    @task(3)
    def list_disasters(self):
        """List disasters (most common operation)"""
        self.client.get("/api/disasters/", headers=self.headers)
    
    @task(1)
    def create_disaster(self):
        """Create disaster"""
        self.client.post("/api/disasters/", headers=self.headers, json={
            "type": "gempa",
            "title": "Load Test Disaster",
            "description": "Test",
            "location": "Test City",
            "latitude": -6.9175,
            "longitude": 107.6191,
            "severity": "sedang",
            "affected_people": 100,
            "occurred_at": "2024-01-10T10:00:00"
        })
    
    @task(2)
    def list_deliveries(self):
        """List deliveries"""
        self.client.get("/api/deliveries/", headers=self.headers)
```

**Run Load Test:**
```bash
locust -f tests/locustfile.py --host=http://localhost:8000

# Then open: http://localhost:8089
# Test with: 100 users, spawn rate 10 users/sec, duration 5 minutes
```

**Performance Targets:**
- p50 response time: <100ms
- p95 response time: <200ms
- p99 response time: <500ms
- Error rate: <0.1%

---

## ✅ RUN TESTS

### Run All Tests
```bash
pytest
```

### Run with Coverage
```bash
pytest --cov=app --cov-report=html
# Open: htmlcov/index.html
```

### Run Specific Test File
```bash
pytest tests/test_auth.py -v
```

### Run Specific Test
```bash
pytest tests/test_auth.py::test_user_registration -v
```

### Run with Output
```bash
pytest -s  # Show print statements
```

---

## 📊 COVERAGE TARGETS

| Module | Target Coverage |
|--------|-----------------|
| Services | 90% |
| Models | 80% |
| Routers | 80% |
| Utils | 90% |
| **Overall** | **80%** |

---

**Next Document:** [10_PRD_V2_DEPLOYMENT_GUIDE.md](10_PRD_V2_DEPLOYMENT_GUIDE.md) 🚀

---

**Version:** 2.0  
**Last Updated:** 29 Desember 2026  
**Status:** ✅ READY FOR TESTING
