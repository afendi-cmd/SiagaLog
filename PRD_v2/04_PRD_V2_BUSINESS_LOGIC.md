# 🧠 PRD v2.0 - BUSINESS LOGIC & PATTERNS

> **Version:** 2.0  
> **Date:** 29 Desember 2026  
> **Purpose:** Production-grade business logic patterns

---

## 📋 TABLE OF CONTENTS

1. [Concurrency Handling](#concurrency-handling)
2. [Idempotency Pattern](#idempotency-pattern)
3. [State Machines](#state-machines)
4. [Validation Rules](#validation-rules)
5. [Partial Delivery Logic](#partial-delivery-logic)
6. [Audit Trail Strategy](#audit-trail-strategy)

---

## 🔒 CONCURRENCY HANDLING

### Problem
Multiple users updating same resource simultaneously can cause:
- Race conditions (double allocation)
- Lost updates
- Negative stock
- Data inconsistency

### Solution: Database Locking

#### 1. Pessimistic Locking (FOR UPDATE)

**When to Use:**
- Stock updates
- Delivery creation
- Status transitions

**SQLAlchemy Implementation:**
```python
from sqlalchemy import select
from sqlalchemy.orm import Session

def allocate_stock(db: Session, warehouse_id: int, items: list):
    # Lock warehouse row until transaction completes
    warehouse = db.execute(
        select(Warehouse)
        .where(Warehouse.id == warehouse_id)
        .with_for_update()  # 🔒 LOCKS ROW
    ).scalar_one()
    
    # Now safe to update stock
    for item in items:
        if warehouse.stock[item.name] < item.qty:
            raise InsufficientStockError()
        warehouse.stock[item.name] -= item.qty
    
    db.commit()  # 🔓 RELEASES LOCK
```

#### 2. Locking Order (Prevent Deadlocks)

**Rule:** Always lock resources in same order

**Example:**
```python
# WRONG: Can cause deadlock
# User A locks warehouse 1, then warehouse 2
# User B locks warehouse 2, then warehouse 1
# → DEADLOCK!

# RIGHT: Always lock in ID order
def allocate_multiple_warehouses(db: Session, warehouse_ids: list):
    # Sort IDs to ensure consistent locking order
    sorted_ids = sorted(warehouse_ids)
    
    # Lock in order
    warehouses = db.execute(
        select(Warehouse)
        .where(Warehouse.id.in_(sorted_ids))
        .order_by(Warehouse.id)  # Consistent order
        .with_for_update()
    ).scalars().all()
    
    # Safe to update
    for warehouse in warehouses:
        # ... update logic
        pass
```

#### 3. Isolation Level

**Configuration:**
```python
from sqlalchemy import create_engine

engine = create_engine(
    database_url,
    isolation_level="READ COMMITTED"  # Recommended
)
```

**Isolation Levels:**
- `READ UNCOMMITTED` - ❌ Not recommended (dirty reads)
- `READ COMMITTED` - ✅ Recommended (no dirty reads, good performance)
- `REPEATABLE READ` - ⚠️ Can cause phantom reads
- `SERIALIZABLE` - ⚠️ Slowest, rarely needed

---

## 🔄 IDEMPOTENCY PATTERN

### Problem
Network failures cause clients to retry requests → duplicate transactions

### Solution: Idempotency Keys

#### Implementation

**1. Database Schema:**
```sql
ALTER TABLE deliveries
ADD COLUMN client_request_id VARCHAR(64) NOT NULL,
ADD COLUMN request_hash VARCHAR(64) NOT NULL,
ADD UNIQUE KEY uk_idempotency (created_by, client_request_id);
```

**2. Service Logic:**
```python
import hashlib
import json
from fastapi import HTTPException

def create_delivery_idempotent(
    db: Session,
    user_id: int,
    client_request_id: str,
    data: DeliveryCreate
) -> Delivery:
    # Calculate request hash
    canonical_payload = json.dumps(
        data.model_dump(),
        sort_keys=True
    )
    request_hash = hashlib.sha256(
        canonical_payload.encode()
    ).hexdigest()
    
    # Check if request already exists
    existing = db.query(Delivery).filter(
        Delivery.created_by == user_id,
        Delivery.client_request_id == client_request_id
    ).first()
    
    if existing:
        # Request ID exists, check hash
        if existing.request_hash == request_hash:
            # Same request → return existing (idempotent!)
            return existing
        else:
            # Same ID, different data → conflict
            raise HTTPException(
                409,
                detail="Idempotency key reused with different payload",
                error_code="IDEMPOTENCY_KEY_REUSED"
            )
    
    # New request → create
    delivery = Delivery(
        client_request_id=client_request_id,
        request_hash=request_hash,
        created_by=user_id,
        **data.model_dump()
    )
    
    db.add(delivery)
    db.commit()
    
    return delivery
```

**3. Client Usage:**
```javascript
// JavaScript/React Native client
import uuid from 'uuid';

async function createDelivery(data) {
    const idempotencyKey = uuid.v4();
    
    try {
        const response = await fetch('/api/deliveries/', {
            method: 'POST',
            headers: {
                'X-Idempotency-Key': idempotencyKey,
                'Content-Type': 'application/json'
            },
            body: JSON.stringify(data)
        });
        
        if (!response.ok) throw new Error('Request failed');
        
        return await response.json();
    } catch (error) {
        // Network timeout → safe to retry with same key
        console.log('Retrying with same idempotency key...');
        return createDelivery(data);  // Uses same UUID!
    }
}
```

#### Applicable Endpoints

✅ **MUST HAVE:**
- POST /api/deliveries/
- POST /api/disasters/
- POST /api/deliveries/{id}/start
- POST /api/deliveries/stops/{id}/complete

⚠️ **OPTIONAL:**
- POST /api/warehouses/
- POST /api/users/

❌ **NOT NEEDED:**
- GET requests (naturally idempotent)
- DELETE requests (naturally idempotent)

---

## 🔀 STATE MACHINES

### Delivery Status Workflow

```
        CREATE
          ↓
      [pending] ────cancel───→ [cancelled]
          ↓
       start
          ↓
    [in_transit]
          ↓
      complete
          ↓
     [delivered]
```

**Allowed Transitions:**
```python
DELIVERY_TRANSITIONS = {
    'pending': ['in_transit', 'cancelled'],
    'in_transit': ['delivered', 'cancelled'],
    'delivered': [],  # Terminal state
    'cancelled': []   # Terminal state
}
```

**Validation:**
```python
def transition_delivery_status(
    delivery: Delivery,
    new_status: DeliveryStatus
) -> Delivery:
    current_status = delivery.status
    
    # Check if transition allowed
    allowed = DELIVERY_TRANSITIONS.get(current_status, [])
    
    if new_status not in allowed:
        raise HTTPException(
            409,
            detail=f"Cannot transition from '{current_status}' to '{new_status}'",
            current_status=current_status,
            requested_status=new_status,
            allowed_transitions=allowed
        )
    
    # Transition allowed
    delivery.status = new_status
    
    # Side effects based on transition
    if new_status == 'in_transit':
        delivery.started_at = datetime.now()
    elif new_status == 'delivered':
        delivery.completed_at = datetime.now()
    
    return delivery
```

### Delivery Stop Status Workflow

```
   [pending]
       ↓
    arrive
       ↓
   [arrived] ───skip──→ [skipped]
       ↓
   complete
       ↓
  [completed]
```

**Transitions:**
```python
STOP_TRANSITIONS = {
    'pending': ['arrived', 'skipped'],
    'arrived': ['completed', 'skipped'],
    'completed': [],  # Terminal
    'skipped': []     # Terminal
}
```

### Disaster Status Workflow

```
  [dilaporkan]
       ↓
    verify
       ↓
[terverifikasi]
       ↓
   start_handling
       ↓
[dalam_penanganan]
       ↓
   mark_complete
       ↓
   [selesai]
```

---

## ✅ VALIDATION RULES

### 1. Delivery Creation

```python
def validate_delivery_creation(data: DeliveryCreate):
    # Rule 1: Must have at least 1 stop
    if not data.stops or len(data.stops) == 0:
        raise ValidationError("Delivery must have at least 1 stop")
    
    # Rule 2: Stop orders must be unique and sequential
    orders = [stop.stop_order for stop in data.stops]
    if len(orders) != len(set(orders)):
        raise ValidationError("Stop orders must be unique")
    if sorted(orders) != list(range(1, len(orders) + 1)):
        raise ValidationError("Stop orders must be sequential starting from 1")
    
    # Rule 3: Scheduled date must be in future
    if data.scheduled_at <= datetime.now():
        raise ValidationError("Scheduled date must be in future")
    
    # Rule 4: Driver must have 'driver' role
    driver = db.query(User).get(data.driver_id)
    if driver.role != 'driver':
        raise ValidationError(f"User {driver.name} is not a driver")
    
    # Rule 5: Warehouse must be active
    warehouse = db.query(Warehouse).get(data.warehouse_id)
    if not warehouse.is_active:
        raise ValidationError("Warehouse is not active")
```

### 2. Stop Completion

```python
def validate_stop_completion(stop: DeliveryStop, data: StopCompletionUpdate):
    # Rule 1: Must be in 'arrived' status
    if stop.status != 'arrived':
        raise ValidationError("Stop must be in 'arrived' status to complete")
    
    # Rule 2: Delivery must be in_transit
    if stop.delivery.status != 'in_transit':
        raise ValidationError("Delivery must be in_transit")
    
    # Rule 3: Received quantities must be <= sent quantities
    for received_item in data.items_received:
        sent_item = next(
            (i for i in stop.items_sent if i['item_name'] == received_item.item_name),
            None
        )
        if not sent_item:
            raise ValidationError(f"Item {received_item.item_name} was not sent")
        
        if received_item.qty > sent_item['qty']:
            raise ValidationError(
                f"Received qty ({received_item.qty}) cannot exceed sent qty ({sent_item['qty']})"
            )
```

### 3. Disaster Verification

```python
def validate_disaster_verification(disaster: Disaster, user: User):
    # Rule 1: User must be coordinator or admin
    if user.role not in ['coordinator', 'super_admin']:
        raise PermissionError("Only coordinators can verify disasters")
    
    # Rule 2: Cannot verify own report
    if disaster.reported_by == user.id:
        raise ValidationError("Cannot verify own disaster report")
    
    # Rule 3: Cannot verify already verified
    if disaster.is_verified:
        raise ValidationError("Disaster already verified")
    
    # Rule 4: Must be in 'dilaporkan' status
    if disaster.status != 'dilaporkan':
        raise ValidationError("Only 'dilaporkan' disasters can be verified")
```

---

## 📦 PARTIAL DELIVERY LOGIC

### Problem
Sometimes not all items reach destination:
- Damaged in transit
- Lost
- Stolen
- Given to other location

### Solution: Track Sent vs Received

**Data Structure:**
```python
# delivery_stops table
items_sent = [
    {"item_name": "Beras", "qty": 100, "unit": "kg"},
    {"item_name": "Air Mineral", "qty": 50, "unit": "galon"}
]

items_received = [
    {"item_name": "Beras", "qty": 95, "unit": "kg"},  # 5kg lost/damaged
    {"item_name": "Air Mineral", "qty": 50, "unit": "galon"}  # All received
]
```

**Calculation:**
```python
def calculate_delivery_discrepancy(stop: DeliveryStop):
    discrepancies = []
    
    for sent_item in stop.items_sent:
        received_item = next(
            (i for i in stop.items_received 
             if i['item_name'] == sent_item['item_name']),
            None
        )
        
        if not received_item:
            # Item not received at all
            discrepancies.append({
                'item_name': sent_item['item_name'],
                'sent': sent_item['qty'],
                'received': 0,
                'difference': sent_item['qty'],
                'status': 'not_received'
            })
        elif received_item['qty'] < sent_item['qty']:
            # Partial received
            diff = sent_item['qty'] - received_item['qty']
            discrepancies.append({
                'item_name': sent_item['item_name'],
                'sent': sent_item['qty'],
                'received': received_item['qty'],
                'difference': diff,
                'status': 'partial'
            })
    
    return discrepancies
```

**Auto Status Calculation:**
```python
def update_stop_status_on_completion(stop: DeliveryStop):
    # Calculate total sent and received
    total_sent = sum(item['qty'] for item in stop.items_sent)
    total_received = sum(item['qty'] for item in stop.items_received)
    
    # Update stop status
    if total_received == total_sent:
        stop.delivery_status = 'delivered_full'
    elif total_received > 0:
        stop.delivery_status = 'delivered_partial'
    else:
        stop.delivery_status = 'not_delivered'
    
    # Log discrepancy if any
    if total_received < total_sent:
        discrepancy = total_sent - total_received
        log_stock_movement(
            type='discrepancy',
            quantity=discrepancy,
            reference='delivery_stop',
            reference_id=stop.id,
            notes=f"Lost/damaged during delivery"
        )
```

---

## 📝 AUDIT TRAIL STRATEGY

### What to Audit

**Critical Operations:**
- ✅ User role changes
- ✅ Delivery status changes
- ✅ Disaster verification
- ✅ Stock movements
- ✅ Configuration changes
- ✅ Deletions

**Non-Critical (Skip):**
- ❌ View operations (GET requests)
- ❌ Photo uploads (too many)
- ❌ GPS tracks (too many)

### Implementation

**1. Audit Log Model:**
```python
class AuditLog(Base):
    __tablename__ = "audit_logs"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey('users.id'), nullable=False)
    action = Column(String(50), nullable=False)  # CREATE, UPDATE, DELETE, etc.
    table_name = Column(String(100), nullable=False)
    record_id = Column(Integer, nullable=False)
    old_values = Column(JSON, nullable=True)
    new_values = Column(JSON, nullable=True)
    ip_address = Column(String(45), nullable=True)
    user_agent = Column(Text, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
```

**2. Automatic Logging:**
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
    # Note: Commit happens in main transaction
```

**3. Usage in Service:**
```python
def update_user_role(
    db: Session,
    user_id: int,
    new_role: str,
    current_user: User,
    request: Request
) -> User:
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

**4. Query Audit Logs:**
```python
# Get all role changes
role_changes = db.query(AuditLog).filter(
    AuditLog.table_name == 'users',
    AuditLog.action == 'UPDATE_ROLE'
).order_by(AuditLog.created_at.desc()).all()

# Get user activity
user_activity = db.query(AuditLog).filter(
    AuditLog.user_id == 123
).order_by(AuditLog.created_at.desc()).limit(50).all()

# Get changes to specific record
delivery_history = db.query(AuditLog).filter(
    AuditLog.table_name == 'deliveries',
    AuditLog.record_id == 456
).order_by(AuditLog.created_at).all()
```

---

## 📊 STOCK MOVEMENT TRACKING

### Purpose
Track all warehouse stock in/out for inventory management

**Stock Movement Model:**
```python
class StockMovement(Base):
    __tablename__ = "stock_movements"
    
    id = Column(Integer, primary_key=True)
    warehouse_id = Column(Integer, ForeignKey('warehouses.id'))
    item_name = Column(String(255), nullable=False)
    movement_type = Column(Enum('in', 'out', 'adjustment', 'return'))
    quantity = Column(Numeric(12, 2), nullable=False)
    unit = Column(String(20), nullable=False)
    reference_type = Column(String(50))  # 'delivery', 'donation', etc.
    reference_id = Column(Integer)
    notes = Column(Text)
    performed_by = Column(Integer, ForeignKey('users.id'))
    created_at = Column(DateTime, server_default=func.now())
```

**Usage:**
```python
def log_stock_movement(
    db: Session,
    warehouse_id: int,
    item_name: str,
    movement_type: str,
    quantity: float,
    unit: str,
    reference_type: str = None,
    reference_id: int = None,
    notes: str = None,
    user_id: int = None
):
    movement = StockMovement(
        warehouse_id=warehouse_id,
        item_name=item_name,
        movement_type=movement_type,
        quantity=quantity,
        unit=unit,
        reference_type=reference_type,
        reference_id=reference_id,
        notes=notes,
        performed_by=user_id
    )
    db.add(movement)
    # Commit in main transaction

# Example: Log delivery allocation
def allocate_delivery_stock(delivery: Delivery):
    for stop in delivery.stops:
        for item in stop.items_sent:
            log_stock_movement(
                db=db,
                warehouse_id=delivery.warehouse_id,
                item_name=item['item_name'],
                movement_type='out',
                quantity=item['qty'],
                unit=item['unit'],
                reference_type='delivery',
                reference_id=delivery.id,
                notes=f"Allocated to delivery {delivery.delivery_code}",
                user_id=delivery.created_by
            )
```

---

## ✅ CHECKLIST

### Concurrency:
- [ ] Add `.with_for_update()` to stock queries
- [ ] Configure isolation level: READ COMMITTED
- [ ] Implement locking order for multi-resource updates
- [ ] Test concurrent transactions (simulate 100 users)

### Idempotency:
- [ ] Add client_request_id & request_hash columns
- [ ] Implement hash calculation
- [ ] Add unique constraint (user, request_id)
- [ ] Test retry scenarios

### State Machines:
- [ ] Define transition rules (dict)
- [ ] Implement validation function
- [ ] Return 409 on invalid transition
- [ ] Test all valid/invalid transitions

### Audit Trail:
- [ ] Create audit_logs table
- [ ] Create stock_movements table
- [ ] Implement log_audit() function
- [ ] Add logging to critical operations
- [ ] Test audit queries

---

**Next Document:** [05_PRD_V2_SECURITY_PATTERNS.md](05_PRD_V2_SECURITY_PATTERNS.md) 🚀

---

**Version:** 2.0  
**Last Updated:** 29 Desember 2026  
**Status:** ✅ READY FOR IMPLEMENTATION
