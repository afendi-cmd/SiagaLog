# 📊 PRD v2.0 - DATABASE SCHEMA

> **Version:** 2.0  
> **Date:** 29 Desember 2026  
> **Database:** MySQL 8.0 / PostgreSQL 14+ / SQLite 3 (dev)  
> **ORM:** SQLAlchemy 2.x

---

## 📋 TABLE OF CONTENTS

1. [Overview](#overview)
2. [Core Tables (11)](#core-tables)
3. [NEW: Audit Tables (2)](#audit-tables)
4. [Relationships](#relationships)
5. [Indexes & Performance](#indexes)
6. [Migration Guide](#migration-guide)

---

## 🎯 OVERVIEW

### Total Tables: 13

**Core Business Tables (11):**
1. users - User accounts & authentication
2. disasters - Disaster reports & tracking
3. disaster_assessments - Detailed needs assessment
4. disaster_photos - Disaster documentation photos
5. warehouses - Supply storage locations
6. deliveries - Delivery missions
7. delivery_stops - Multi-stop routes
8. delivery_photos - Proof of delivery
9. gps_tracks - Real-time GPS tracking
10. notifications - Push notifications
11. system_configs - System configuration

**NEW: Audit & Tracking Tables (2):**
12. **audit_logs** - Track all critical changes (who, what, when)
13. **stock_movements** - Track all warehouse stock in/out

---

## 📦 CORE TABLES (11)

### 1. users

**Purpose:** User accounts, authentication, and authorization

```sql
CREATE TABLE users (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255) NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL,
    phone VARCHAR(20),
    region VARCHAR(100),
    role ENUM('super_admin', 'coordinator', 'driver', 'reporter') NOT NULL DEFAULT 'reporter',
    is_active BOOLEAN NOT NULL DEFAULT TRUE,
    email_verified_at TIMESTAMP NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_email (email),
    INDEX idx_role (role),
    INDEX idx_is_active (is_active)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

**Fields:**
- `id` - Primary key
- `name` - Full name
- `email` - Email (unique, used for login)
- `password` - Bcrypt hashed password
- `phone` - Contact number (optional)
- `region` - Geographic region (optional)
- `role` - User role (RBAC)
  - `super_admin` - Full system access
  - `coordinator` - Manage disasters, deliveries, warehouses
  - `driver` - Execute deliveries, update GPS
  - `reporter` - Report disasters, view status
- `is_active` - Soft delete flag
- `email_verified_at` - Email verification timestamp
- `created_at`, `updated_at` - Timestamps

**SQLAlchemy Model:**
```python
from sqlalchemy import Column, Integer, String, Boolean, DateTime, Enum
from sqlalchemy.sql import func
import enum

class UserRole(str, enum.Enum):
    SUPER_ADMIN = "super_admin"
    COORDINATOR = "coordinator"
    DRIVER = "driver"
    REPORTER = "reporter"

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    email = Column(String(255), unique=True, nullable=False, index=True)
    password = Column(String(255), nullable=False)
    phone = Column(String(20), nullable=True)
    region = Column(String(100), nullable=True)
    role = Column(Enum(UserRole), nullable=False, default=UserRole.REPORTER)
    is_active = Column(Boolean, default=True, nullable=False)
    email_verified_at = Column(DateTime, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now())
```

---

### 2. disasters

**Purpose:** Disaster event tracking & priority management

```sql
CREATE TABLE disasters (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    disaster_code VARCHAR(50) UNIQUE NOT NULL,
    type ENUM('gempa', 'banjir', 'longsor', 'kebakaran', 'angin_puting_beliung', 'tsunami', 'erupsi', 'lainnya') NOT NULL,
    title VARCHAR(255) NOT NULL,
    description TEXT NOT NULL,
    location VARCHAR(255) NOT NULL,
    latitude DECIMAL(10, 7) NOT NULL,
    longitude DECIMAL(10, 7) NOT NULL,
    severity ENUM('ringan', 'sedang', 'berat', 'sangat_berat') NOT NULL,
    affected_people INT DEFAULT 0,
    casualties INT DEFAULT 0,
    damaged_buildings INT DEFAULT 0,
    status ENUM('dilaporkan', 'terverifikasi', 'dalam_penanganan', 'selesai') NOT NULL DEFAULT 'dilaporkan',
    priority_score DECIMAL(5, 2) DEFAULT 0.00,
    is_verified BOOLEAN DEFAULT FALSE,
    reported_by BIGINT NOT NULL,
    verified_by BIGINT NULL,
    occurred_at TIMESTAMP NOT NULL,
    reported_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    verified_at TIMESTAMP NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (reported_by) REFERENCES users(id),
    FOREIGN KEY (verified_by) REFERENCES users(id),
    
    INDEX idx_disaster_code (disaster_code),
    INDEX idx_type (type),
    INDEX idx_severity (severity),
    INDEX idx_status (status),
    INDEX idx_priority_score (priority_score DESC),
    INDEX idx_location_coords (latitude, longitude),
    INDEX idx_occurred_at (occurred_at DESC)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

**Key Features:**
- Auto-generated disaster_code: `GEMPA-2024-001`
- Priority score calculated by AI (0-100)
- Status workflow: dilaporkan → terverifikasi → dalam_penanganan → selesai
- GPS coordinates for mapping
- Verification workflow (requires coordinator approval)

---

### 3. disaster_assessments

**Purpose:** Detailed needs assessment for each disaster

```sql
CREATE TABLE disaster_assessments (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    disaster_id BIGINT NOT NULL,
    food_needed INT DEFAULT 0,
    water_needed INT DEFAULT 0,
    medicine_needed INT DEFAULT 0,
    tents_needed INT DEFAULT 0,
    blankets_needed INT DEFAULT 0,
    infrastructure_damage TEXT,
    access_road_condition VARCHAR(100),
    estimated_recovery_days INT,
    notes TEXT,
    assessed_by BIGINT NOT NULL,
    assessed_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (disaster_id) REFERENCES disasters(id) ON DELETE CASCADE,
    FOREIGN KEY (assessed_by) REFERENCES users(id),
    
    INDEX idx_disaster_id (disaster_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

**Purpose:** Track specific needs at disaster location

---

### 4. disaster_photos

**Purpose:** Photo documentation of disasters

```sql
CREATE TABLE disaster_photos (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    disaster_id BIGINT NOT NULL,
    photo_url VARCHAR(500) NOT NULL,
    caption VARCHAR(255),
    uploaded_by BIGINT NOT NULL,
    uploaded_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (disaster_id) REFERENCES disasters(id) ON DELETE CASCADE,
    FOREIGN KEY (uploaded_by) REFERENCES users(id),
    
    INDEX idx_disaster_id (disaster_id),
    INDEX idx_uploaded_at (uploaded_at DESC)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

---

### 5. warehouses

**Purpose:** Supply storage locations

```sql
CREATE TABLE warehouses (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(255) UNIQUE NOT NULL,
    address TEXT NOT NULL,
    latitude DECIMAL(10, 7) NOT NULL,
    longitude DECIMAL(10, 7) NOT NULL,
    contact_person VARCHAR(255),
    phone VARCHAR(20),
    capacity_m3 DECIMAL(10, 2) DEFAULT 0.00,
    is_active BOOLEAN DEFAULT TRUE,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    INDEX idx_name (name),
    INDEX idx_is_active (is_active),
    INDEX idx_location_coords (latitude, longitude)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

**Key Features:**
- GPS coordinates for routing
- Capacity tracking (m³)
- Contact information
- Soft delete (is_active)

---

### 6. deliveries

**Purpose:** Delivery missions from warehouse to disaster locations

```sql
CREATE TABLE deliveries (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    delivery_code VARCHAR(50) UNIQUE NOT NULL,
    
    -- NEW v2.0: Idempotency fields
    client_request_id VARCHAR(64) NOT NULL,
    request_hash VARCHAR(64) NOT NULL,
    
    warehouse_id BIGINT NOT NULL,
    driver_id BIGINT NOT NULL,
    vehicle_number VARCHAR(20),
    vehicle_type VARCHAR(50),
    
    is_optimized_route BOOLEAN DEFAULT FALSE,
    estimated_distance_km DECIMAL(10, 2) DEFAULT 0.00,
    estimated_duration_minutes INT DEFAULT 0,
    
    status ENUM('pending', 'in_transit', 'delivered', 'cancelled') NOT NULL DEFAULT 'pending',
    
    scheduled_at TIMESTAMP NOT NULL,
    started_at TIMESTAMP NULL,
    completed_at TIMESTAMP NULL,
    
    created_by BIGINT NOT NULL,
    notes TEXT,
    
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (warehouse_id) REFERENCES warehouses(id),
    FOREIGN KEY (driver_id) REFERENCES users(id),
    FOREIGN KEY (created_by) REFERENCES users(id),
    
    -- NEW v2.0: Idempotency constraint
    UNIQUE KEY uk_idempotency (created_by, client_request_id),
    
    INDEX idx_delivery_code (delivery_code),
    INDEX idx_status (status),
    INDEX idx_driver_id (driver_id),
    INDEX idx_scheduled_at (scheduled_at),
    INDEX idx_created_by (created_by)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

**NEW in v2.0:**
- `client_request_id` - UUID from client for idempotency
- `request_hash` - SHA-256 hash of request payload
- Unique constraint on (created_by, client_request_id)

**Status Workflow:**
```
pending → in_transit → delivered
  ↓
cancelled
```

---

### 7. delivery_stops

**Purpose:** Multiple stops per delivery (route optimization)

```sql
CREATE TABLE delivery_stops (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    delivery_id BIGINT NOT NULL,
    disaster_id BIGINT NOT NULL,
    stop_order INT NOT NULL,
    items JSON NOT NULL,
    
    -- NEW v2.0: Partial delivery tracking
    items_sent JSON NOT NULL,
    items_received JSON NULL,
    
    status ENUM('pending', 'arrived', 'completed', 'skipped') NOT NULL DEFAULT 'pending',
    
    arrived_at TIMESTAMP NULL,
    completed_at TIMESTAMP NULL,
    
    received_by_name VARCHAR(255),
    received_by_phone VARCHAR(20),
    
    actual_latitude DECIMAL(10, 7),
    actual_longitude DECIMAL(10, 7),
    
    notes TEXT,
    
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (delivery_id) REFERENCES deliveries(id) ON DELETE CASCADE,
    FOREIGN KEY (disaster_id) REFERENCES disasters(id),
    
    INDEX idx_delivery_id (delivery_id),
    INDEX idx_disaster_id (disaster_id),
    INDEX idx_stop_order (stop_order),
    INDEX idx_status (status)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

**NEW in v2.0:**
- `items_sent` - What was loaded on truck
- `items_received` - What was actually delivered
- Difference tracked automatically

**Items JSON Format:**
```json
[
  {
    "item_name": "Beras",
    "qty": 100.0,
    "unit": "kg"
  },
  {
    "item_name": "Air Mineral",
    "qty": 50.0,
    "unit": "galon"
  }
]
```

---

### 8. delivery_photos

**Purpose:** Proof of delivery photos

```sql
CREATE TABLE delivery_photos (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    delivery_id BIGINT NOT NULL,
    stop_id BIGINT NULL,
    photo_url VARCHAR(500) NOT NULL,
    photo_type VARCHAR(50),
    caption VARCHAR(255),
    latitude DECIMAL(10, 7),
    longitude DECIMAL(10, 7),
    uploaded_by BIGINT NOT NULL,
    uploaded_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (delivery_id) REFERENCES deliveries(id) ON DELETE CASCADE,
    FOREIGN KEY (stop_id) REFERENCES delivery_stops(id) ON DELETE SET NULL,
    FOREIGN KEY (uploaded_by) REFERENCES users(id),
    
    INDEX idx_delivery_id (delivery_id),
    INDEX idx_stop_id (stop_id),
    INDEX idx_photo_type (photo_type),
    INDEX idx_uploaded_at (uploaded_at DESC)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

**Photo Types:**
- `proof_delivery` - Proof of delivery to recipient
- `damage` - Damaged items
- `loading` - Loading at warehouse
- `unloading` - Unloading at destination

---

### 9. gps_tracks

**Purpose:** Real-time GPS tracking during delivery

```sql
CREATE TABLE gps_tracks (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    delivery_id BIGINT NOT NULL,
    latitude DECIMAL(10, 7) NOT NULL,
    longitude DECIMAL(10, 7) NOT NULL,
    speed_kmh DECIMAL(5, 2),
    accuracy_meters DECIMAL(6, 2),
    battery_level INT,
    recorded_at TIMESTAMP NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (delivery_id) REFERENCES deliveries(id) ON DELETE CASCADE,
    
    INDEX idx_delivery_id (delivery_id),
    INDEX idx_recorded_at (recorded_at)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

**Key Features:**
- Real-time location tracking
- Speed monitoring (safety)
- Battery level (know if driver phone dying)
- Accuracy monitoring (GPS quality)

---

### 10. notifications

**Purpose:** Push notifications to users

```sql
CREATE TABLE notifications (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT NOT NULL,
    title VARCHAR(255) NOT NULL,
    message TEXT NOT NULL,
    type ENUM('info', 'warning', 'success', 'error') NOT NULL DEFAULT 'info',
    related_type VARCHAR(50),
    related_id BIGINT,
    is_read BOOLEAN DEFAULT FALSE,
    read_at TIMESTAMP NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    
    INDEX idx_user_id (user_id),
    INDEX idx_is_read (is_read),
    INDEX idx_created_at (created_at DESC)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

**Notification Types:**
- `info` - General information
- `warning` - Important warning
- `success` - Success message
- `error` - Error alert

**Related Types:**
- `disaster` - Related to disaster
- `delivery` - Related to delivery
- `assessment` - Related to assessment

---

### 11. system_configs

**Purpose:** System configuration key-value store

```sql
CREATE TABLE system_configs (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    config_key VARCHAR(100) UNIQUE NOT NULL,
    config_value TEXT NOT NULL,
    description TEXT,
    is_public BOOLEAN DEFAULT FALSE,
    updated_by BIGINT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP,
    
    FOREIGN KEY (updated_by) REFERENCES users(id),
    
    INDEX idx_config_key (config_key),
    INDEX idx_is_public (is_public)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

**Example Configs:**
```json
{
  "app_name": "Logistik Bencana AI",
  "version": "2.0.0",
  "maintenance_mode": "false",
  "max_upload_size_mb": "10",
  "gps_tracking_interval_seconds": "30",
  "priority_calculation_enabled": "true"
}
```

---

## 🆕 AUDIT TABLES (2 NEW!)

### 12. audit_logs (NEW in v2.0)

**Purpose:** Track all critical changes (who changed what when)

```sql
CREATE TABLE audit_logs (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    user_id BIGINT NOT NULL,
    action VARCHAR(50) NOT NULL,
    table_name VARCHAR(100) NOT NULL,
    record_id BIGINT NOT NULL,
    old_values JSON,
    new_values JSON,
    ip_address VARCHAR(45),
    user_agent TEXT,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (user_id) REFERENCES users(id),
    
    INDEX idx_user_id (user_id),
    INDEX idx_action (action),
    INDEX idx_table_name (table_name),
    INDEX idx_record_id (record_id),
    INDEX idx_created_at (created_at DESC)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

**Actions:**
- `CREATE` - New record created
- `UPDATE` - Record updated
- `DELETE` - Record deleted
- `STATUS_CHANGE` - Status transition
- `APPROVE` - Approval action
- `REJECT` - Rejection action

**Example:**
```json
{
  "user_id": 2,
  "action": "STATUS_CHANGE",
  "table_name": "deliveries",
  "record_id": 123,
  "old_values": {"status": "pending"},
  "new_values": {"status": "in_transit", "started_at": "2024-01-15T10:30:00"},
  "ip_address": "192.168.1.100",
  "created_at": "2024-01-15T10:30:05"
}
```

**SQLAlchemy Model:**
```python
class AuditLog(Base):
    __tablename__ = "audit_logs"
    
    id = Column(Integer, primary_key=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    action = Column(String(50), nullable=False)
    table_name = Column(String(100), nullable=False)
    record_id = Column(Integer, nullable=False)
    old_values = Column(JSON, nullable=True)
    new_values = Column(JSON, nullable=True)
    ip_address = Column(String(45), nullable=True)
    user_agent = Column(Text, nullable=True)
    created_at = Column(DateTime, server_default=func.now())
```

---

### 13. stock_movements (NEW in v2.0)

**Purpose:** Track all warehouse stock in/out

```sql
CREATE TABLE stock_movements (
    id BIGINT PRIMARY KEY AUTO_INCREMENT,
    warehouse_id BIGINT NOT NULL,
    item_name VARCHAR(255) NOT NULL,
    movement_type ENUM('in', 'out', 'adjustment', 'return') NOT NULL,
    quantity DECIMAL(12, 2) NOT NULL,
    unit VARCHAR(20) NOT NULL,
    reference_type VARCHAR(50),
    reference_id BIGINT,
    notes TEXT,
    performed_by BIGINT NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    
    FOREIGN KEY (warehouse_id) REFERENCES warehouses(id),
    FOREIGN KEY (performed_by) REFERENCES users(id),
    
    INDEX idx_warehouse_id (warehouse_id),
    INDEX idx_item_name (item_name),
    INDEX idx_movement_type (movement_type),
    INDEX idx_created_at (created_at DESC)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_unicode_ci;
```

**Movement Types:**
- `in` - Stock received (donation, purchase)
- `out` - Stock sent out (delivery)
- `adjustment` - Manual stock adjustment
- `return` - Returned from failed delivery

**Reference Types:**
- `delivery` - From delivery_id
- `donation` - From donation record
- `adjustment` - Manual adjustment

**Example:**
```json
{
  "warehouse_id": 1,
  "item_name": "Beras",
  "movement_type": "out",
  "quantity": 100.0,
  "unit": "kg",
  "reference_type": "delivery",
  "reference_id": 456,
  "notes": "Sent to Cianjur disaster area",
  "performed_by": 2,
  "created_at": "2024-01-15T10:30:00"
}
```

---

## 🔗 RELATIONSHIPS

### Entity Relationship Diagram (ERD)

```
users
  ├── reports many disasters (reported_by)
  ├── verifies many disasters (verified_by)
  ├── assesses many disaster_assessments
  ├── uploads many disaster_photos
  ├── creates many deliveries (created_by)
  ├── drives many deliveries (driver_id)
  ├── uploads many delivery_photos
  ├── performs many stock_movements
  ├── creates many audit_logs
  └── receives many notifications

disasters
  ├── has many disaster_assessments (1:N)
  ├── has many disaster_photos (1:N)
  └── has many delivery_stops (1:N)

warehouses
  ├── has many deliveries (1:N)
  └── has many stock_movements (1:N)

deliveries
  ├── has many delivery_stops (1:N)
  ├── has many delivery_photos (1:N)
  └── has many gps_tracks (1:N)

delivery_stops
  └── has many delivery_photos (1:N)
```

---

## 🚀 INDEXES & PERFORMANCE

### Primary Indexes (Auto-created):
- All `id` fields are PRIMARY KEY with AUTO_INCREMENT

### Foreign Key Indexes (Auto-created):
- All foreign key fields automatically indexed

### Custom Indexes:

**For Fast Lookups:**
```sql
-- Users
INDEX idx_email (email)  -- Login lookup
INDEX idx_role (role)     -- Filter by role

-- Disasters
INDEX idx_disaster_code (disaster_code)        -- Unique code lookup
INDEX idx_priority_score (priority_score DESC) -- Order by priority
INDEX idx_status (status)                      -- Filter by status

-- Deliveries
INDEX idx_delivery_code (delivery_code)        -- Unique code lookup
INDEX idx_driver_id (driver_id)                -- Filter by driver

-- Audit Logs
INDEX idx_created_at (created_at DESC)         -- Recent logs first
```

**For Geospatial Queries:**
```sql
-- Disasters
INDEX idx_location_coords (latitude, longitude)

-- Warehouses
INDEX idx_location_coords (latitude, longitude)

-- GPS Tracks
INDEX idx_delivery_id_time (delivery_id, recorded_at)
```

---

## 🔄 MIGRATION GUIDE

### From v1.0 to v2.0:

**Step 1: Backup Database**
```bash
# MySQL
mysqldump -u root -p disaster_logistics > backup_v1.sql

# PostgreSQL
pg_dump disaster_logistics > backup_v1.sql

# SQLite
cp disaster_logistics.db disaster_logistics_backup.db
```

**Step 2: Add New Fields to Existing Tables**

```sql
-- Add idempotency fields to deliveries
ALTER TABLE deliveries
ADD COLUMN client_request_id VARCHAR(64) NOT NULL DEFAULT '',
ADD COLUMN request_hash VARCHAR(64) NOT NULL DEFAULT '';

-- Add unique constraint after populating data
ALTER TABLE deliveries
ADD UNIQUE KEY uk_idempotency (created_by, client_request_id);

-- Add partial delivery tracking to delivery_stops
ALTER TABLE delivery_stops
ADD COLUMN items_sent JSON NOT NULL,
ADD COLUMN items_received JSON NULL;

-- Copy existing items to items_sent
UPDATE delivery_stops SET items_sent = items WHERE items IS NOT NULL;
```

**Step 3: Create New Tables**

```sql
-- Create audit_logs table
CREATE TABLE audit_logs (
    -- (full DDL from above)
);

-- Create stock_movements table
CREATE TABLE stock_movements (
    -- (full DDL from above)
);
```

**Step 4: Populate client_request_id (One-time)**

```sql
-- Generate UUID for existing deliveries
UPDATE deliveries
SET client_request_id = UUID(),
    request_hash = SHA2(CONCAT(id, delivery_code, created_at), 256)
WHERE client_request_id = '';
```

**Step 5: Verify Migration**

```sql
-- Check all tables exist
SHOW TABLES;

-- Check new fields exist
DESCRIBE deliveries;
DESCRIBE delivery_stops;

-- Check data integrity
SELECT COUNT(*) FROM deliveries WHERE client_request_id = '';
-- Should return 0

SELECT COUNT(*) FROM delivery_stops WHERE items_sent IS NULL;
-- Should return 0
```

---

## 📝 ALEMBIC MIGRATION SCRIPT

```python
"""add_v2_audit_tables

Revision ID: v2_audit_001
Revises: v1_complete
Create Date: 2024-01-15 10:00:00

"""
from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import mysql

# revision identifiers
revision = 'v2_audit_001'
down_revision = 'v1_complete'
branch_labels = None
depends_on = None


def upgrade():
    # Add idempotency fields to deliveries
    op.add_column('deliveries', sa.Column('client_request_id', sa.String(64), nullable=False, server_default=''))
    op.add_column('deliveries', sa.Column('request_hash', sa.String(64), nullable=False, server_default=''))
    
    # Add partial delivery tracking to delivery_stops
    op.add_column('delivery_stops', sa.Column('items_sent', sa.JSON, nullable=False))
    op.add_column('delivery_stops', sa.Column('items_received', sa.JSON, nullable=True))
    
    # Create audit_logs table
    op.create_table(
        'audit_logs',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('user_id', sa.BigInteger(), nullable=False),
        sa.Column('action', sa.String(50), nullable=False),
        sa.Column('table_name', sa.String(100), nullable=False),
        sa.Column('record_id', sa.BigInteger(), nullable=False),
        sa.Column('old_values', sa.JSON(), nullable=True),
        sa.Column('new_values', sa.JSON(), nullable=True),
        sa.Column('ip_address', sa.String(45), nullable=True),
        sa.Column('user_agent', sa.Text(), nullable=True),
        sa.Column('created_at', sa.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.ForeignKeyConstraint(['user_id'], ['users.id']),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_user_id', 'audit_logs', ['user_id'])
    op.create_index('idx_action', 'audit_logs', ['action'])
    op.create_index('idx_table_name', 'audit_logs', ['table_name'])
    op.create_index('idx_record_id', 'audit_logs', ['record_id'])
    op.create_index('idx_created_at', 'audit_logs', ['created_at'], order_by=sa.desc('created_at'))
    
    # Create stock_movements table
    op.create_table(
        'stock_movements',
        sa.Column('id', sa.BigInteger(), autoincrement=True, nullable=False),
        sa.Column('warehouse_id', sa.BigInteger(), nullable=False),
        sa.Column('item_name', sa.String(255), nullable=False),
        sa.Column('movement_type', sa.Enum('in', 'out', 'adjustment', 'return'), nullable=False),
        sa.Column('quantity', sa.DECIMAL(12, 2), nullable=False),
        sa.Column('unit', sa.String(20), nullable=False),
        sa.Column('reference_type', sa.String(50), nullable=True),
        sa.Column('reference_id', sa.BigInteger(), nullable=True),
        sa.Column('notes', sa.Text(), nullable=True),
        sa.Column('performed_by', sa.BigInteger(), nullable=False),
        sa.Column('created_at', sa.TIMESTAMP(), server_default=sa.text('CURRENT_TIMESTAMP'), nullable=False),
        sa.ForeignKeyConstraint(['warehouse_id'], ['warehouses.id']),
        sa.ForeignKeyConstraint(['performed_by'], ['users.id']),
        sa.PrimaryKeyConstraint('id')
    )
    op.create_index('idx_warehouse_id', 'stock_movements', ['warehouse_id'])
    op.create_index('idx_item_name', 'stock_movements', ['item_name'])
    op.create_index('idx_movement_type', 'stock_movements', ['movement_type'])
    op.create_index('idx_created_at_sm', 'stock_movements', ['created_at'], order_by=sa.desc('created_at'))


def downgrade():
    # Drop new tables
    op.drop_table('stock_movements')
    op.drop_table('audit_logs')
    
    # Remove new columns
    op.drop_column('delivery_stops', 'items_received')
    op.drop_column('delivery_stops', 'items_sent')
    op.drop_column('deliveries', 'request_hash')
    op.drop_column('deliveries', 'client_request_id')
```

---

## ✅ CHECKLIST

### Database Setup:
- [ ] Install MySQL 8.0 / PostgreSQL 14+ / SQLite 3
- [ ] Create database: `disaster_logistics`
- [ ] Configure connection in `.env`
- [ ] Install SQLAlchemy 2.x
- [ ] Install Alembic

### Migration:
- [ ] Backup existing database
- [ ] Run migration script
- [ ] Verify all tables created
- [ ] Verify indexes created
- [ ] Test queries performance

### Data Population:
- [ ] Create seed data for users
- [ ] Create seed data for warehouses
- [ ] Create seed data for system_configs
- [ ] Test foreign key constraints

---

**Next Document:** [03_PRD_V2_API_SPECIFICATION.md](03_PRD_V2_API_SPECIFICATION.md) 🚀

---

**Version:** 2.0  
**Last Updated:** 29 Desember 2026  
**Author:** Ronal (Team Lead)  
**Status:** ✅ READY FOR IMPLEMENTATION
