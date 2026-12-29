# 💻 PRD v2.0 - CODE EXAMPLES

> **Version:** 2.0  
> **Date:** 29 Desember 2026  
> **Purpose:** Copy-paste ready code examples

---

## 🔒 CONCURRENCY HANDLING

### Example 1: Lock Warehouse for Stock Update

```python
from sqlalchemy import select
from sqlalchemy.orm import Session
from fastapi import HTTPException

def allocate_delivery_stock(
    db: Session,
    warehouse_id: int,
    items: list,
    user_id: int
) -> dict:
    """
    Allocate stock from warehouse with row locking
    Prevents race conditions when multiple users create deliveries
    """
    
    # Lock warehouse row (blocks other transactions)
    warehouse = db.execute(
        select(Warehouse)
        .where(Warehouse.id == warehouse_id)
        .with_for_update()  # 🔒 CRITICAL: Locks row
    ).scalar_one_or_none()
    
    if not warehouse:
        raise HTTPException(404, "Warehouse not found")
    
    # Now safe to check and update stock
    for item in items:
        # Simulate stock tracking (could be JSON column or separate table)
        # In production, use proper inventory table
        
        log_stock_movement(
            db=db,
            warehouse_id=warehouse.id,
            item_name=item['item_name'],
            movement_type='out',
            quantity=item['qty'],
            unit=item['unit'],
            reference_type='delivery',
            performed_by=user_id
        )
    
    # Commit releases lock
    db.commit()
    
    return {"status": "success"}
```

---

## 🔄 IDEMPOTENCY PATTERN

### Example 2: Idempotent Delivery Creation

```python
import hashlib
import json
from fastapi import HTTPException, Header
from typing import Optional

def create_delivery_idempotent(
    db: Session,
    data: DeliveryCreate,
    user_id: int,
    idempotency_key: Optional[str] = Header(None, alias="X-Idempotency-Key")
) -> Delivery:
    """
    Create delivery with idempotency protection
    Safe to retry if network fails
    """
    
    # Idempotency key is optional but recommended
    if not idempotency_key:
        # Generate from request data if not provided
        idempotency_key = hashlib.md5(
            json.dumps(data.model_dump(), sort_keys=True).encode()
        ).hexdigest()
    
    # Calculate request hash (for duplicate detection)
    canonical_payload = json.dumps(data.model_dump(), sort_keys=True)
    request_hash = hashlib.sha256(canonical_payload.encode()).hexdigest()
    
    # Check if request already exists
    existing = db.query(Delivery).filter(
        Delivery.created_by == user_id,
        Delivery.client_request_id == idempotency_key
    ).first()
    
    if existing:
        # Request ID exists
        if existing.request_hash == request_hash:
            # Same request → return existing (IDEMPOTENT!)
            return existing
        else:
            # Same ID, different data → CONFLICT
            raise HTTPException(
                409,
                detail={
                    "message": "Idempotency key reused with different payload",
                    "existing_delivery_id": existing.id,
                    "existing_delivery_code": existing.delivery_code
                }
            )
    
    # New request → create delivery
    delivery_code = generate_delivery_code(db)
    
    delivery = Delivery(
        delivery_code=delivery_code,
        client_request_id=idempotency_key,
        request_hash=request_hash,
        warehouse_id=data.warehouse_id,
        driver_id=data.driver_id,
        vehicle_number=data.vehicle_number,
        vehicle_type=data.vehicle_type,
        scheduled_at=data.scheduled_at,
        status='pending',
        created_by=user_id,
        notes=data.notes
    )
    
    db.add(delivery)
    db.flush()  # Get ID
    
    # Create stops
    for stop_data in data.stops:
        items_json = json.dumps([item.model_dump() for item in stop_data.items])
        
        stop = DeliveryStop(
            delivery_id=delivery.id,
            disaster_id=stop_data.disaster_id,
            stop_order=stop_data.stop_order,
            items_sent=items_json,
            status='pending'
        )
        db.add(stop)
    
    db.commit()
    db.refresh(delivery)
    
    return delivery
```

---

## 🔀 STATE MACHINE VALIDATION

### Example 3: Enforce Valid Status Transitions

```python
from fastapi import HTTPException

# Define allowed transitions
DELIVERY_TRANSITIONS = {
    'pending': ['in_transit', 'cancelled'],
    'in_transit': ['delivered', 'cancelled'],
    'delivered': [],  # Terminal state
    'cancelled': []   # Terminal state
}

def transition_delivery_status(
    delivery: Delivery,
    new_status: str,
    user: User
) -> Delivery:
    """
    Validate and perform status transition
    Returns 409 if transition not allowed
    """
    
    current_status = delivery.status
    
    # Check if transition is allowed
    allowed_transitions = DELIVERY_TRANSITIONS.get(current_status, [])
    
    if new_status not in allowed_transitions:
        raise HTTPException(
            409,
            detail={
                "message": f"Cannot transition from '{current_status}' to '{new_status}'",
                "current_status": current_status,
                "requested_status": new_status,
                "allowed_transitions": allowed_transitions
            }
        )
    
    # Transition allowed → update status
    old_status = delivery.status
    delivery.status = new_status
    
    # Side effects based on transition
    if new_status == 'in_transit':
        delivery.started_at = datetime.now()
    elif new_status == 'delivered':
        delivery.completed_at = datetime.now()
    
    # Log audit
    log_audit(
        db=db,
        user=user,
        action='STATUS_CHANGE',
        table_name='deliveries',
        record_id=delivery.id,
        old_values={'status': old_status},
        new_values={'status': new_status}
    )
    
    return delivery
```

---

## 📝 AUDIT LOGGING

### Example 4: Automatic Audit Trail

```python
from fastapi import Request

def log_audit(
    db: Session,
    user: User,
    action: str,
    table_name: str,
    record_id: int,
    old_values: dict = None,
    new_values: dict = None,
    request: Request = None
):
    """
    Log critical operations to audit_logs table
    """
    
    audit = AuditLog(
        user_id=user.id,
        action=action,
        table_name=table_name,
        record_id=record_id,
        old_values=old_values,
        new_values=new_values,
        ip_address=request.client.host if request else None,
        user_agent=request.headers.get('user-agent') if request else None
    )
    
    db.add(audit)
    # Note: Don't commit here, let caller handle transaction


# Usage example
def update_user_role(
    db: Session,
    user_id: int,
    new_role: str,
    current_user: User,
    request: Request
) -> User:
    """Update user role with audit logging"""
    
    user = get_user_by_id(db, user_id)
    
    # Capture old value
    old_role = user.role
    
    # Update
    user.role = new_role
    
    # Log audit
    log_audit(
        db=db,
        user=current_user,
        action='UPDATE_ROLE',
        table_name='users',
        record_id=user.id,
        old_values={'role': old_role},
        new_values={'role': new_role},
        request=request
    )
    
    db.commit()
    
    return user
```

---

## 🚦 RATE LIMITING

### Example 5: Protect Endpoints from Abuse

```python
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from fastapi import FastAPI, Request

# Initialize limiter
limiter = Limiter(key_func=get_remote_address)

app = FastAPI()
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Apply to specific endpoint
@router.post("/auth/login")
@limiter.limit("5/minute")  # Max 5 login attempts per minute
async def login(request: Request, credentials: LoginCredentials):
    """Login with rate limiting"""
    # ... login logic
    pass

# User-based rate limiting
def get_user_rate_limit(user: User) -> str:
    """Get rate limit based on user role"""
    limits = {
        'reporter': '60/minute',
        'driver': '100/minute',
        'coordinator': '100/minute',
        'super_admin': '200/minute'
    }
    return limits.get(user.role, '20/minute')

@router.post("/disasters/")
async def create_disaster(
    request: Request,
    data: DisasterCreate,
    current_user: User = Depends(get_current_user)
):
    # Apply dynamic rate limit
    limit = get_user_rate_limit(current_user)
    # ... create disaster logic
    pass
```

---

## 🔐 AUTHORIZATION DECORATOR

### Example 6: Role-Based Access Control

```python
from functools import wraps
from fastapi import HTTPException, Depends

def require_roles(*allowed_roles):
    """
    Decorator to check if user has required role
    
    Usage:
        @require_roles("coordinator", "super_admin")
        async def create_delivery(...):
            pass
    """
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, current_user: User = Depends(get_current_user), **kwargs):
            if current_user.role not in allowed_roles:
                raise HTTPException(
                    403,
                    detail=f"Access forbidden. Required roles: {', '.join(allowed_roles)}"
                )
            return await func(*args, current_user=current_user, **kwargs)
        return wrapper
    return decorator


# Usage in router
@router.post("/warehouses/")
@require_roles("coordinator", "super_admin")
async def create_warehouse(
    data: WarehouseCreate,
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    """Only coordinators and admins can create warehouses"""
    # ... create warehouse logic
    pass
```

---

## 🗺️ AI ROUTE OPTIMIZATION

### Example 7: Google OR-Tools VRP

```python
from ortools.constraint_solver import routing_enums_pb2, pywrapcp
import numpy as np

def calculate_distance(lat1, lon1, lat2, lon2) -> float:
    """Haversine formula for distance calculation"""
    from math import radians, sin, cos, sqrt, atan2
    
    R = 6371  # Earth radius in km
    
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))
    
    return R * c

def optimize_route(warehouse: dict, destinations: list) -> dict:
    """
    Optimize delivery route using OR-Tools
    
    Args:
        warehouse: {'latitude': float, 'longitude': float}
        destinations: [{'disaster_id': int, 'latitude': float, 'longitude': float}, ...]
    
    Returns:
        {'optimized_route': [...], 'total_distance_km': float}
    """
    
    # All locations (warehouse + destinations)
    locations = [warehouse] + destinations
    n = len(locations)
    
    # Create distance matrix
    matrix = np.zeros((n, n))
    for i in range(n):
        for j in range(n):
            if i != j:
                dist = calculate_distance(
                    locations[i]['latitude'], locations[i]['longitude'],
                    locations[j]['latitude'], locations[j]['longitude']
                )
                matrix[i][j] = dist * 1000  # Convert to meters
    
    distance_matrix = matrix.astype(int).tolist()
    
    # Create routing model
    manager = pywrapcp.RoutingIndexManager(len(distance_matrix), 1, 0)
    routing = pywrapcp.RoutingModel(manager)
    
    # Distance callback
    def distance_callback(from_index, to_index):
        from_node = manager.IndexToNode(from_index)
        to_node = manager.IndexToNode(to_index)
        return distance_matrix[from_node][to_node]
    
    transit_callback_index = routing.RegisterTransitCallback(distance_callback)
    routing.SetArcCostEvaluatorOfAllVehicles(transit_callback_index)
    
    # Search parameters
    search_parameters = pywrapcp.DefaultRoutingSearchParameters()
    search_parameters.first_solution_strategy = (
        routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    )
    
    # Solve
    solution = routing.SolveWithParameters(search_parameters)
    
    if not solution:
        return None
    
    # Extract route
    route = []
    index = routing.Start(0)
    total_distance = 0
    
    while not routing.IsEnd(index):
        node_index = manager.IndexToNode(index)
        
        if node_index > 0:  # Skip warehouse
            route.append({
                'stop_order': len(route) + 1,
                'disaster_id': destinations[node_index - 1]['disaster_id'],
                'latitude': destinations[node_index - 1]['latitude'],
                'longitude': destinations[node_index - 1]['longitude']
            })
        
        previous_index = index
        index = solution.Value(routing.NextVar(index))
        total_distance += routing.GetArcCostForVehicle(previous_index, index, 0)
    
    return {
        'optimized_route': route,
        'total_distance_km': round(total_distance / 1000, 2)
    }
```

---

## 🧪 TESTING EXAMPLES

### Example 8: Unit Test with Pytest

```python
import pytest
from fastapi.testclient import TestClient
from app.main import app
from app.database import get_db
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Test database
SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"
engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

client = TestClient(app)

@pytest.fixture
def test_user():
    """Create test user"""
    response = client.post("/api/auth/register", json={
        "name": "Test User",
        "email": "test@example.com",
        "password": "TestPass123!",
        "role": "coordinator"
    })
    return response.json()

@pytest.fixture
def auth_headers(test_user):
    """Get auth token"""
    response = client.post("/api/auth/login", data={
        "username": "test@example.com",
        "password": "TestPass123!"
    })
    token = response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}

def test_create_disaster(auth_headers):
    """Test disaster creation"""
    response = client.post("/api/disasters/", headers=auth_headers, json={
        "type": "gempa",
        "title": "Test Gempa",
        "description": "Test description",
        "location": "Test Location",
        "latitude": -6.9175,
        "longitude": 107.6191,
        "severity": "berat",
        "affected_people": 100,
        "occurred_at": "2024-01-10T10:00:00"
    })
    
    assert response.status_code == 201
    data = response.json()
    assert data["type"] == "gempa"
    assert "disaster_code" in data
    assert data["disaster_code"].startswith("GEMPA-")

def test_idempotency(auth_headers):
    """Test idempotent delivery creation"""
    idempotency_key = "test-key-123"
    
    payload = {
        "warehouse_id": 1,
        "driver_id": 2,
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
    
    # First request
    response1 = client.post(
        "/api/deliveries/",
        headers={**auth_headers, "X-Idempotency-Key": idempotency_key},
        json=payload
    )
    assert response1.status_code == 201
    delivery_id_1 = response1.json()["id"]
    
    # Retry (network failure simulation)
    response2 = client.post(
        "/api/deliveries/",
        headers={**auth_headers, "X-Idempotency-Key": idempotency_key},
        json=payload
    )
    assert response2.status_code == 200  # Returns existing
    delivery_id_2 = response2.json()["id"]
    
    # Same delivery returned
    assert delivery_id_1 == delivery_id_2
```

---

## ✅ QUICK REFERENCE

### Concurrency:
```python
.with_for_update()  # Lock rows
isolation_level="READ COMMITTED"  # Safe isolation
```

### Idempotency:
```python
client_request_id = UUID from client
request_hash = SHA256(payload)
UNIQUE(user, client_request_id)
```

### State Machine:
```python
TRANSITIONS = {'current': ['allowed', 'states']}
if new not in TRANSITIONS[current]:
    raise HTTPException(409, ...)
```

### Audit:
```python
log_audit(user, action, table, record_id, old, new)
```

### Rate Limit:
```python
@limiter.limit("100/minute")
```

### Authorization:
```python
@require_roles("coordinator", "super_admin")
```

---

**Next Document:** [09_PRD_V2_TESTING_GUIDE.md](09_PRD_V2_TESTING_GUIDE.md) 🚀

---

**Version:** 2.0  
**Last Updated:** 29 Desember 2026  
**Status:** ✅ COPY-PASTE READY
