# 🌐 PRD v2.0 - API SPECIFICATION

> **Version:** 2.0  
> **Date:** 29 Desember 2026  
> **Base URL:** `https://api.logistikbencana.id` (production)  
> **Base URL:** `http://localhost:8000` (development)  
> **API Style:** REST  
> **Authentication:** JWT Bearer Token

---

## 📋 TABLE OF CONTENTS

1. [Overview](#overview)
2. [Authentication](#authentication)
3. [Error Handling](#error-handling)
4. [Idempotency (NEW v2.0)](#idempotency)
5. [Rate Limiting (NEW v2.0)](#rate-limiting)
6. [Endpoints by Module](#endpoints-by-module)
   - [Auth (4 endpoints)](#auth-endpoints)
   - [Users (5 endpoints)](#users-endpoints)
   - [Disasters (10 endpoints)](#disasters-endpoints)
   - [Warehouses (4 endpoints)](#warehouses-endpoints)
   - [Deliveries (12 endpoints)](#deliveries-endpoints)
   - [Notifications (3 endpoints)](#notifications-endpoints)
   - [System Config (2 endpoints)](#config-endpoints)
   - [AI Features (3 endpoints)](#ai-endpoints)

---

## 🎯 OVERVIEW

### Total Endpoints: 43

| Module | Endpoints | Description |
|--------|-----------|-------------|
| Auth | 4 | Register, Login, Logout, Get Current User |
| Users | 5 | User management (CRUD + role update) |
| Disasters | 10 | Disaster reporting & management |
| Warehouses | 4 | Warehouse management |
| Deliveries | 12 | Delivery missions & tracking |
| Notifications | 3 | Push notifications |
| System Config | 2 | System configuration |
| AI Features | 3 | Priority, Route, Forecast |

---

## 🔐 AUTHENTICATION

### Bearer Token (JWT)

All API requests (except `/auth/register` and `/auth/login`) require authentication via JWT token.

**Request Header:**
```http
Authorization: Bearer <jwt_token>
```

**Token Format:**
```json
{
  "sub": "user@example.com",
  "role": "coordinator",
  "exp": 1736441234
}
```

**Token Expiration:** 30 days (2592000 seconds)

**Example:**
```bash
curl -H "Authorization: Bearer eyJhbGc..." https://api.logistikbencana.id/api/users/me
```

---

## ❌ ERROR HANDLING

### HTTP Status Codes (Enhanced in v2.0)

| Code | Meaning | Usage |
|------|---------|-------|
| **200** | OK | Successful GET/PUT/PATCH request |
| **201** | Created | Successful POST request |
| **204** | No Content | Successful DELETE request |
| **400** | Bad Request | Validation error, invalid input |
| **401** | Unauthorized | Missing or invalid token |
| **403** | Forbidden | Insufficient permissions |
| **404** | Not Found | Resource not found |
| **409** | Conflict | Duplicate request, invalid state transition (NEW v2.0) |
| **429** | Too Many Requests | Rate limit exceeded (NEW v2.0) |
| **500** | Internal Server Error | Server error |
| **503** | Service Unavailable | External service down (NEW v2.0) |

### Error Response Format

```json
{
  "detail": "Human-readable error message",
  "error_code": "VALIDATION_ERROR",
  "field": "email",
  "value": "invalid-email"
}
```

**Example Errors:**

**400 Bad Request:**
```json
{
  "detail": [
    {
      "loc": ["body", "email"],
      "msg": "Invalid email format",
      "type": "value_error.email"
    }
  ]
}
```

**401 Unauthorized:**
```json
{
  "detail": "Could not validate credentials"
}
```

**403 Forbidden:**
```json
{
  "detail": "Access forbidden. Required roles: super_admin, coordinator"
}
```

**404 Not Found:**
```json
{
  "detail": "Disaster dengan ID 999 tidak ditemukan"
}
```

**409 Conflict (NEW v2.0):**
```json
{
  "detail": "Cannot transition from 'delivered' to 'pending'. Invalid state transition.",
  "current_status": "delivered",
  "requested_status": "pending"
}
```

**429 Too Many Requests (NEW v2.0):**
```json
{
  "detail": "Rate limit exceeded. Max 100 requests per minute.",
  "retry_after": 42
}
```

---

## 🔄 IDEMPOTENCY (NEW v2.0)

### Purpose
Prevent duplicate transactions when client retries due to network issues.

### How It Works

**Client Side:**
1. Generate UUID for each request: `client_request_id`
2. Include in request header or body
3. Same `client_request_id` = same operation

**Server Side:**
1. Check if `client_request_id` exists for this user
2. If exists:
   - Calculate hash of current request
   - If hash matches → return existing result (200 OK)
   - If hash different → return 409 Conflict (request ID reused)
3. If not exists → create new record

### Request Headers

```http
X-Idempotency-Key: 550e8400-e29b-41d4-a716-446655440000
```

### Request Body (Alternative)

```json
{
  "client_request_id": "550e8400-e29b-41d4-a716-446655440000",
  "data": { ... }
}
```

### Example: Idempotent Delivery Creation

**First Request:**
```bash
POST /api/deliveries/
X-Idempotency-Key: 550e8400-e29b-41d4-a716-446655440000

{
  "warehouse_id": 1,
  "driver_id": 2,
  "vehicle_number": "B 1234 XYZ",
  "scheduled_at": "2024-01-20T10:00:00",
  "stops": [...]
}

Response: 201 Created
{
  "id": 123,
  "delivery_code": "DEL-2024-123",
  ...
}
```

**Retry (Network Timeout):**
```bash
POST /api/deliveries/
X-Idempotency-Key: 550e8400-e29b-41d4-a716-446655440000

{
  "warehouse_id": 1,
  "driver_id": 2,
  "vehicle_number": "B 1234 XYZ",
  "scheduled_at": "2024-01-20T10:00:00",
  "stops": [...]
}

Response: 200 OK (same delivery returned, no duplicate!)
{
  "id": 123,
  "delivery_code": "DEL-2024-123",
  ...
}
```

**Reused Key with Different Data:**
```bash
POST /api/deliveries/
X-Idempotency-Key: 550e8400-e29b-41d4-a716-446655440000

{
  "warehouse_id": 2,  // DIFFERENT!
  "driver_id": 3,     // DIFFERENT!
  "vehicle_number": "B 5678 DEF",
  "scheduled_at": "2024-01-21T10:00:00",
  "stops": [...]
}

Response: 409 Conflict
{
  "detail": "Idempotency key reused with different payload",
  "existing_id": 123
}
```

### Applicable Endpoints

Idempotency REQUIRED for these endpoints:
- ✅ `POST /api/deliveries/`
- ✅ `POST /api/disasters/`
- ✅ `POST /api/deliveries/{id}/start`
- ✅ `POST /api/deliveries/stops/{stop_id}/complete`

---

## 🚦 RATE LIMITING (NEW v2.0)

### Limits

| User Type | Per Minute | Per Hour |
|-----------|------------|----------|
| **Unauthenticated** | 20 | 100 |
| **Reporter** | 60 | 1000 |
| **Driver** | 100 | 2000 |
| **Coordinator** | 100 | 3000 |
| **Super Admin** | 200 | 5000 |

### Response Headers

```http
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1736441280
```

### 429 Too Many Requests

```json
{
  "detail": "Rate limit exceeded. Max 100 requests per minute.",
  "limit": 100,
  "reset_at": "2024-01-10T10:35:00Z",
  "retry_after": 42
}
```

**Retry-After Header:**
```http
HTTP/1.1 429 Too Many Requests
Retry-After: 42
```

---

## 🔑 AUTH ENDPOINTS (4)

### 1. Register User

**POST** `/api/auth/register`

**Request:**
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "SecurePass123!",
  "phone": "08123456789",
  "region": "Jakarta",
  "role": "reporter"
}
```

**Response:** `201 Created`
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "08123456789",
  "region": "Jakarta",
  "role": "reporter",
  "is_active": true,
  "email_verified_at": null,
  "created_at": "2024-01-10T10:00:00"
}
```

**Errors:**
- `400`: Email already registered
- `400`: Password too weak

---

### 2. Login

**POST** `/api/auth/login`

**Request:** (Form Data)
```
username=john@example.com
password=SecurePass123!
```

**Response:** `200 OK`
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Errors:**
- `401`: Invalid credentials
- `403`: Account deactivated

---

### 3. Get Current User

**GET** `/api/auth/me`

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "08123456789",
  "region": "Jakarta",
  "role": "reporter",
  "is_active": true,
  "created_at": "2024-01-10T10:00:00"
}
```

---

### 4. Logout

**POST** `/api/auth/logout`

**Headers:**
```
Authorization: Bearer <token>
```

**Response:** `200 OK`
```json
{
  "message": "Successfully logged out"
}
```

---

## 👥 USERS ENDPOINTS (5)

### 1. List Users

**GET** `/api/users/`

**Query Parameters:**
- `skip` (int, default: 0) - Pagination offset
- `limit` (int, default: 100, max: 100) - Items per page
- `role` (string, optional) - Filter by role
- `search` (string, optional) - Search by name or email

**Example:**
```
GET /api/users/?role=coordinator&search=john&skip=0&limit=20
```

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "role": "coordinator",
    "is_active": true,
    "created_at": "2024-01-10T10:00:00"
  },
  ...
]
```

**Permissions:** coordinator, super_admin

---

### 2. Get User by ID

**GET** `/api/users/{user_id}`

**Response:** `200 OK`
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "phone": "08123456789",
  "region": "Jakarta",
  "role": "coordinator",
  "is_active": true,
  "created_at": "2024-01-10T10:00:00"
}
```

**Errors:**
- `404`: User not found

**Permissions:** Any authenticated user (can view self), coordinator can view all

---

### 3. Update User

**PUT** `/api/users/{user_id}`

**Request:**
```json
{
  "name": "John Updated",
  "phone": "08199999999",
  "region": "Bandung"
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "name": "John Updated",
  "email": "john@example.com",
  "phone": "08199999999",
  "region": "Bandung",
  "role": "coordinator",
  "is_active": true,
  "updated_at": "2024-01-10T11:00:00"
}
```

**Permissions:** Self or coordinator/super_admin

---

### 4. Update User Role

**PUT** `/api/users/{user_id}/role`

**Request:**
```json
{
  "role": "coordinator"
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "name": "John Doe",
  "role": "coordinator",
  "updated_at": "2024-01-10T11:00:00"
}
```

**Errors:**
- `403`: Cannot change own role
- `403`: Only super_admin can change super_admin role

**Permissions:** coordinator, super_admin

---

### 5. Delete User (Soft Delete)

**DELETE** `/api/users/{user_id}`

**Response:** `204 No Content`

**Errors:**
- `400`: Cannot delete self
- `403`: Only super_admin can delete super_admin

**Permissions:** coordinator, super_admin

---

## 🌋 DISASTERS ENDPOINTS (10)

### 1. Create Disaster Report

**POST** `/api/disasters/`

**Headers:**
```
X-Idempotency-Key: uuid-here
```

**Request:**
```json
{
  "type": "gempa",
  "title": "Gempa Bumi Cianjur M 5.6",
  "description": "Gempa dengan kekuatan 5.6 SR mengguncang Cianjur...",
  "location": "Cianjur, Jawa Barat",
  "latitude": -6.9175,
  "longitude": 107.6191,
  "severity": "berat",
  "affected_people": 500,
  "casualties": 10,
  "damaged_buildings": 50,
  "occurred_at": "2024-01-10T08:30:00"
}
```

**Response:** `201 Created`
```json
{
  "id": 1,
  "disaster_code": "GEMPA-2024-001",
  "type": "gempa",
  "title": "Gempa Bumi Cianjur M 5.6",
  "description": "...",
  "location": "Cianjur, Jawa Barat",
  "latitude": -6.9175,
  "longitude": 107.6191,
  "severity": "berat",
  "affected_people": 500,
  "casualties": 10,
  "damaged_buildings": 50,
  "status": "dilaporkan",
  "priority_score": 0.0,
  "is_verified": false,
  "reported_by": 1,
  "verified_by": null,
  "occurred_at": "2024-01-10T08:30:00",
  "reported_at": "2024-01-10T09:00:00",
  "verified_at": null,
  "created_at": "2024-01-10T09:00:00"
}
```

**Permissions:** Any authenticated user

---

### 2. List Disasters

**GET** `/api/disasters/`

**Query Parameters:**
- `skip`, `limit` - Pagination
- `status` - Filter by status
- `type` - Filter by disaster type
- `severity` - Filter by severity
- `is_verified` - Filter by verification status (true/false)
- `search` - Search by title or location

**Example:**
```
GET /api/disasters/?status=terverifikasi&severity=berat&skip=0&limit=20
```

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "disaster_code": "GEMPA-2024-001",
    "type": "gempa",
    "title": "Gempa Bumi Cianjur M 5.6",
    "location": "Cianjur, Jawa Barat",
    "severity": "berat",
    "status": "terverifikasi",
    "priority_score": 85.5,
    "is_verified": true,
    "occurred_at": "2024-01-10T08:30:00",
    "created_at": "2024-01-10T09:00:00"
  },
  ...
]
```

---

### 3. Get Disaster by ID

**GET** `/api/disasters/{disaster_id}`

**Response:** `200 OK`
```json
{
  "id": 1,
  "disaster_code": "GEMPA-2024-001",
  "type": "gempa",
  "title": "Gempa Bumi Cianjur M 5.6",
  "description": "...",
  "location": "Cianjur, Jawa Barat",
  "latitude": -6.9175,
  "longitude": 107.6191,
  "severity": "berat",
  "affected_people": 500,
  "casualties": 10,
  "damaged_buildings": 50,
  "status": "terverifikasi",
  "priority_score": 85.5,
  "is_verified": true,
  "reported_by": 1,
  "verified_by": 2,
  "occurred_at": "2024-01-10T08:30:00",
  "verified_at": "2024-01-10T10:00:00",
  "created_at": "2024-01-10T09:00:00",
  "updated_at": "2024-01-10T10:00:00"
}
```

---

### 4. Update Disaster

**PUT** `/api/disasters/{disaster_id}`

**Request:**
```json
{
  "affected_people": 600,
  "casualties": 15,
  "description": "Updated description..."
}
```

**Response:** `200 OK`

**Permissions:** coordinator, super_admin, or reporter (if own report and not verified)

---

### 5. Delete Disaster

**DELETE** `/api/disasters/{disaster_id}`

**Response:** `204 No Content`

**Permissions:** coordinator, super_admin

---

### 6. Verify Disaster

**POST** `/api/disasters/{disaster_id}/verify`

**Request:**
```json
{
  "notes": "Verified by field coordinator"
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "disaster_code": "GEMPA-2024-001",
  "status": "terverifikasi",
  "is_verified": true,
  "verified_by": 2,
  "verified_at": "2024-01-10T10:00:00"
}
```

**Errors:**
- `409`: Already verified

**Permissions:** coordinator, super_admin

---

### 7. Create Assessment

**POST** `/api/disasters/{disaster_id}/assessments`

**Request:**
```json
{
  "food_needed": 500,
  "water_needed": 1000,
  "medicine_needed": 50,
  "tents_needed": 20,
  "blankets_needed": 100,
  "infrastructure_damage": "Jalan utama terputus, 3 jembatan rusak",
  "access_road_condition": "rusak_berat",
  "estimated_recovery_days": 30,
  "notes": "Butuh bantuan segera"
}
```

**Response:** `201 Created`

**Permissions:** coordinator, super_admin

---

### 8. Get Assessments

**GET** `/api/disasters/{disaster_id}/assessments`

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "disaster_id": 1,
    "food_needed": 500,
    "water_needed": 1000,
    "assessed_by": 2,
    "assessed_at": "2024-01-10T11:00:00"
  }
]
```

---

### 9. Update Assessment

**PUT** `/api/disasters/assessments/{assessment_id}`

**Request:**
```json
{
  "food_needed": 600,
  "notes": "Updated needs"
}
```

**Response:** `200 OK`

**Permissions:** coordinator, super_admin

---

### 10. Upload Disaster Photo

**POST** `/api/disasters/{disaster_id}/photos`

**Request:** (multipart/form-data)
```
file: <image file>
caption: "Damage to main road"
```

**Response:** `201 Created`
```json
{
  "id": 1,
  "disaster_id": 1,
  "photo_url": "https://storage.example.com/disasters/photo123.jpg",
  "caption": "Damage to main road",
  "uploaded_by": 1,
  "uploaded_at": "2024-01-10T12:00:00"
}
```

---

## 🏭 WAREHOUSES ENDPOINTS (4)

### 1. Create Warehouse

**POST** `/api/warehouses/`

**Request:**
```json
{
  "name": "Gudang Pusat Jakarta",
  "address": "Jl. Sudirman No. 123, Jakarta Pusat",
  "latitude": -6.2088,
  "longitude": 106.8456,
  "contact_person": "Pak Budi",
  "phone": "08123456789",
  "capacity_m3": 500.0
}
```

**Response:** `201 Created`

**Permissions:** coordinator, super_admin

---

### 2. List Warehouses

**GET** `/api/warehouses/`

**Query Parameters:**
- `skip`, `limit` - Pagination
- `is_active` - Filter by active status

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "name": "Gudang Pusat Jakarta",
    "address": "Jl. Sudirman No. 123",
    "latitude": -6.2088,
    "longitude": 106.8456,
    "is_active": true,
    "created_at": "2024-01-10T10:00:00"
  }
]
```

---

### 3. Get Warehouse by ID

**GET** `/api/warehouses/{warehouse_id}`

**Response:** `200 OK`

---

### 4. Update Warehouse

**PUT** `/api/warehouses/{warehouse_id}`

**Request:**
```json
{
  "phone": "08199999999",
  "capacity_m3": 600.0
}
```

**Response:** `200 OK`

**Permissions:** coordinator, super_admin

---

## 🚚 DELIVERIES ENDPOINTS (12)

### 1. Create Delivery

**POST** `/api/deliveries/`

**Headers:**
```
X-Idempotency-Key: uuid-here
```

**Request:**
```json
{
  "warehouse_id": 1,
  "driver_id": 3,
  "vehicle_number": "B 1234 XYZ",
  "vehicle_type": "Truck",
  "scheduled_at": "2024-01-15T08:00:00",
  "notes": "Prioritas tinggi",
  "stops": [
    {
      "disaster_id": 1,
      "stop_order": 1,
      "items": [
        {
          "item_name": "Beras",
          "qty": 100,
          "unit": "kg"
        },
        {
          "item_name": "Air Mineral",
          "qty": 50,
          "unit": "galon"
        }
      ],
      "notes": "Prioritas pertama"
    },
    {
      "disaster_id": 2,
      "stop_order": 2,
      "items": [
        {
          "item_name": "Selimut",
          "qty": 30,
          "unit": "unit"
        }
      ]
    }
  ]
}
```

**Response:** `201 Created`
```json
{
  "id": 1,
  "delivery_code": "DEL-2024-001",
  "warehouse_id": 1,
  "driver_id": 3,
  "vehicle_number": "B 1234 XYZ",
  "vehicle_type": "Truck",
  "is_optimized_route": false,
  "estimated_distance_km": 0.0,
  "estimated_duration_minutes": 0,
  "status": "pending",
  "scheduled_at": "2024-01-15T08:00:00",
  "created_by": 2,
  "created_at": "2024-01-10T14:00:00",
  "stops": [
    {
      "id": 1,
      "disaster_id": 1,
      "stop_order": 1,
      "items_sent": [...],
      "status": "pending"
    },
    {
      "id": 2,
      "disaster_id": 2,
      "stop_order": 2,
      "items_sent": [...],
      "status": "pending"
    }
  ]
}
```

**Permissions:** coordinator, super_admin

---

### 2. List Deliveries

**GET** `/api/deliveries/`

**Query Parameters:**
- `skip`, `limit` - Pagination
- `status` - Filter by status
- `driver_id` - Filter by driver

**Response:** `200 OK`

---

### 3. Get Delivery by ID

**GET** `/api/deliveries/{delivery_id}`

**Response:** `200 OK`

---

### 4. Update Delivery

**PUT** `/api/deliveries/{delivery_id}`

**Request:**
```json
{
  "scheduled_at": "2024-01-15T09:00:00",
  "notes": "Updated notes"
}
```

**Response:** `200 OK`

**Errors:**
- `400`: Can only update if status is 'pending'

**Permissions:** coordinator, super_admin

---

### 5. Delete Delivery

**DELETE** `/api/deliveries/{delivery_id}`

**Response:** `204 No Content`

**Errors:**
- `400`: Can only delete if status is 'pending'

**Permissions:** coordinator, super_admin

---

### 6. Start Delivery

**POST** `/api/deliveries/{delivery_id}/start`

**Headers:**
```
X-Idempotency-Key: uuid-here
```

**Request:**
```json
{
  "actual_latitude": -6.2088,
  "actual_longitude": 106.8456
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "delivery_code": "DEL-2024-001",
  "status": "in_transit",
  "started_at": "2024-01-15T08:05:00"
}
```

**Errors:**
- `403`: Only assigned driver can start
- `409`: Cannot transition from current status

**Permissions:** driver (assigned)

---

### 7. Complete Delivery

**POST** `/api/deliveries/{delivery_id}/complete`

**Request:**
```json
{
  "notes": "All stops completed successfully"
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "delivery_code": "DEL-2024-001",
  "status": "delivered",
  "completed_at": "2024-01-15T14:30:00"
}
```

**Errors:**
- `400`: All stops must be completed or skipped
- `409`: Cannot transition from current status

**Permissions:** driver (assigned)

---

### 8. Mark Stop Arrived

**POST** `/api/deliveries/stops/{stop_id}/arrive`

**Request:**
```json
{
  "actual_latitude": -6.9175,
  "actual_longitude": 107.6191
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "stop_order": 1,
  "status": "arrived",
  "arrived_at": "2024-01-15T10:00:00"
}
```

**Permissions:** driver (assigned)

---

### 9. Complete Stop

**POST** `/api/deliveries/stops/{stop_id}/complete`

**Headers:**
```
X-Idempotency-Key: uuid-here
```

**Request:**
```json
{
  "received_by_name": "Pak RT 05",
  "received_by_phone": "08123456789",
  "items_received": [
    {
      "item_name": "Beras",
      "qty": 95,
      "unit": "kg"
    },
    {
      "item_name": "Air Mineral",
      "qty": 50,
      "unit": "galon"
    }
  ],
  "notes": "5kg beras rusak/bocor di jalan"
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "stop_order": 1,
  "status": "completed",
  "completed_at": "2024-01-15T10:30:00",
  "received_by_name": "Pak RT 05",
  "items_sent": [...],
  "items_received": [...],
  "discrepancy": [
    {
      "item_name": "Beras",
      "sent": 100,
      "received": 95,
      "difference": 5
    }
  ]
}
```

**Permissions:** driver (assigned)

---

### 10. Skip Stop

**POST** `/api/deliveries/stops/{stop_id}/skip`

**Request:**
```json
{
  "reason": "Tidak ada yang menerima di lokasi"
}
```

**Response:** `200 OK`
```json
{
  "id": 1,
  "stop_order": 1,
  "status": "skipped",
  "notes": "[SKIPPED] Tidak ada yang menerima di lokasi"
}
```

**Permissions:** driver (assigned)

---

### 11. Upload Delivery Photo

**POST** `/api/deliveries/{delivery_id}/photos`

**Request:** (multipart/form-data)
```
file: <image file>
stop_id: 1
photo_type: "proof_delivery"
caption: "Bukti serah terima"
latitude: -6.9175
longitude: 107.6191
```

**Response:** `201 Created`

---

### 12. Send GPS Track

**POST** `/api/deliveries/{delivery_id}/gps`

**Request:**
```json
{
  "latitude": -6.5,
  "longitude": 107.1,
  "speed_kmh": 45.5,
  "accuracy_meters": 5.0,
  "battery_level": 85,
  "recorded_at": "2024-01-15T09:30:00"
}
```

**Response:** `201 Created`

**Permissions:** driver (assigned)

---

## 🔔 NOTIFICATIONS ENDPOINTS (3)

### 1. Create Notification

**POST** `/api/notifications/`

**Request:**
```json
{
  "user_id": 1,
  "title": "Delivery Completed",
  "message": "Your delivery DEL-2024-001 has been completed",
  "type": "success",
  "related_type": "delivery",
  "related_id": 1
}
```

**Response:** `201 Created`

**Permissions:** coordinator, super_admin

---

### 2. Get My Notifications

**GET** `/api/notifications/`

**Query Parameters:**
- `skip`, `limit` - Pagination
- `is_read` - Filter by read status

**Response:** `200 OK`
```json
[
  {
    "id": 1,
    "title": "Delivery Completed",
    "message": "Your delivery DEL-2024-001 has been completed",
    "type": "success",
    "is_read": false,
    "created_at": "2024-01-15T14:35:00"
  }
]
```

---

### 3. Mark as Read

**PUT** `/api/notifications/{notification_id}/read`

**Response:** `200 OK`

---

## ⚙️ CONFIG ENDPOINTS (2)

### 1. Get Configs

**GET** `/api/config/`

**Query Parameters:**
- `is_public` - Filter by public configs only

**Response:** `200 OK`
```json
[
  {
    "config_key": "app_name",
    "config_value": "Logistik Bencana AI",
    "description": "Application name"
  },
  {
    "config_key": "gps_tracking_interval_seconds",
    "config_value": "30"
  }
]
```

---

### 2. Update Config

**PUT** `/api/config/{config_key}`

**Request:**
```json
{
  "config_value": "60"
}
```

**Response:** `200 OK`

**Permissions:** super_admin

---

## 🤖 AI ENDPOINTS (3)

### 1. Calculate Priority Score

**POST** `/api/disasters/{disaster_id}/calculate-priority`

**Response:** `200 OK`
```json
{
  "disaster_id": 1,
  "priority_score": 85.5,
  "breakdown": {
    "severity_score": 90.0,
    "impact_score": 85.0,
    "urgency_score": 82.0
  },
  "calculated_at": "2024-01-10T11:00:00"
}
```

---

### 2. Optimize Route

**POST** `/api/ai/optimize-route`

**Request:**
```json
{
  "warehouse_id": 1,
  "destinations": [
    {
      "disaster_id": 1,
      "latitude": -6.9175,
      "longitude": 107.6191,
      "priority": 1
    },
    {
      "disaster_id": 2,
      "latitude": -7.5,
      "longitude": 108.0,
      "priority": 2
    }
  ],
  "vehicle_capacity_kg": 1000,
  "max_duration_hours": 8
}
```

**Response:** `200 OK`
```json
{
  "optimized_route": [
    {
      "stop_order": 1,
      "disaster_id": 1,
      "distance_from_prev_km": 150.5,
      "estimated_duration_minutes": 180
    },
    {
      "stop_order": 2,
      "disaster_id": 2,
      "distance_from_prev_km": 75.2,
      "estimated_duration_minutes": 90
    }
  ],
  "total_distance_km": 225.7,
  "total_duration_minutes": 270,
  "optimization_time_ms": 450
}
```

---

### 3. Forecast Demand

**POST** `/api/ai/forecast-demand`

**Request:**
```json
{
  "disaster_type": "gempa",
  "affected_people": 500,
  "duration_days": 7
}
```

**Response:** `200 OK`
```json
{
  "forecasted_needs": {
    "food_kg": 1400,
    "water_liters": 3500,
    "medicine_units": 50,
    "tents": 25,
    "blankets": 100
  },
  "confidence": 0.85,
  "based_on": "historical_data"
}
```

---

## ✅ CHECKLIST

### Implementation:
- [ ] All 43 endpoints implemented
- [ ] Idempotency for critical endpoints
- [ ] Rate limiting middleware
- [ ] Error handling (400, 401, 403, 404, 409, 429, 500, 503)
- [ ] Request validation (Pydantic)
- [ ] Response formatting (consistent JSON)

### Testing:
- [ ] Unit tests for each endpoint
- [ ] Integration tests (end-to-end flows)
- [ ] Idempotency tests (retry scenarios)
- [ ] Rate limiting tests
- [ ] Error handling tests

### Documentation:
- [ ] Swagger/OpenAPI docs
- [ ] Postman collection
- [ ] Example requests/responses
- [ ] Authentication guide
- [ ] Rate limit guide

---

**Next Document:** [04_PRD_V2_BUSINESS_LOGIC.md](04_PRD_V2_BUSINESS_LOGIC.md) 🚀

---

**Version:** 2.0  
**Last Updated:** 29 Desember 2026  
**Author:** Ronal (Team Lead)  
**Status:** ✅ READY FOR IMPLEMENTATION
