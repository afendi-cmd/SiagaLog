# 🌐 API ENDPOINTS COMPLETE SPECIFICATION

> **Backend Base URL**: `http://localhost:8000/api` (development)  
> **AI Service Base URL**: `http://localhost:8001/api` (development)  
> **Authentication**: Bearer Token (Laravel Sanctum)

---

## 📋 Daftar Isi

1. [Authentication Endpoints](#authentication-endpoints)
2. [User Management Endpoints](#user-management-endpoints)
3. [Disaster Management Endpoints](#disaster-management-endpoints)
4. [Warehouse Endpoints](#warehouse-endpoints)
5. [Delivery Endpoints](#delivery-endpoints)
6. [AI Service Endpoints](#ai-service-endpoints)
7. [Notification Endpoints](#notification-endpoints)
8. [System Config Endpoints](#system-config-endpoints)

---

## 🔐 Authentication Endpoints

### POST /auth/register
**Public**: Yes  
**Purpose**: Register new user

**Request**:
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "password123",
  "password_confirmation": "password123",
  "phone": "08123456789",
  "role": "reporter",  // Optional, default: reporter
  "region": "Jakarta"  // Optional
}
```

**Validation**:
- name: required, string, max:255
- email: required, email, unique:users
- password: required, min:8, confirmed
- phone: optional, string
- role: optional, in:reporter,driver,coordinator,super_admin
- region: optional, string

**Response** (201):
```json
{
  "success": true,
  "message": "User registered successfully",
  "data": {
    "user": {
      "id": 1,
      "name": "John Doe",
      "email": "john@example.com",
      "role": "reporter",
      "phone": "08123456789",
      "region": "Jakarta",
      "is_active": true,
      "created_at": "2026-12-29T10:00:00Z"
    },
    "token": "1|abcdef123456..."
  }
}
```

---

### POST /auth/login
**Public**: Yes  
**Purpose**: User login

**Request**:
```json
{
  "email": "john@example.com",
  "password": "password123"
}
```

**Response** (200):
```json
{
  "success": true,
  "message": "Login successful",
  "data": {
    "user": {
      "id": 1,
      "name": "John Doe",
      "email": "john@example.com",
      "role": "coordinator",
      "phone": "08123456789",
      "region": "Jakarta"
    },
    "token": "2|xyz789...",
    "token_type": "Bearer"
  }
}
```

**Error** (401):
```json
{
  "success": false,
  "message": "Invalid credentials"
}
```

---

### POST /auth/logout
**Auth**: Required  
**Purpose**: Logout user

**Headers**:
```
Authorization: Bearer {token}
```

**Response** (200):
```json
{
  "success": true,
  "message": "Logged out successfully"
}
```

---

### GET /auth/me
**Auth**: Required  
**Purpose**: Get current user data

**Response** (200):
```json
{
  "success": true,
  "data": {
    "id": 1,
    "name": "John Doe",
    "email": "john@example.com",
    "role": "coordinator",
    "phone": "08123456789",
    "region": "Jakarta",
    "is_active": true,
    "email_verified_at": "2026-12-29T10:00:00Z",
    "created_at": "2026-12-29T09:00:00Z"
  }
}
```

---

## 👥 User Management Endpoints

### GET /users
**Auth**: super_admin, coordinator  
**Purpose**: Get all users with pagination

**Query Params**:
- page: int (default: 1)
- per_page: int (default: 15, max: 100)
- role: string (filter)
- is_active: boolean (filter)
- region: string (filter)
- search: string (search name/email)

**Example**: `GET /users?role=driver&is_active=true&per_page=20`

**Response** (200):
```json
{
  "success": true,
  "data": {
    "users": [
      {
        "id": 2,
        "name": "Driver One",
        "email": "driver1@example.com",
        "role": "driver",
        "phone": "08123456789",
        "region": "Jakarta",
        "is_active": true,
        "created_at": "2026-12-28T10:00:00Z"
      }
    ],
    "pagination": {
      "current_page": 1,
      "per_page": 20,
      "total": 45,
      "last_page": 3
    }
  }
}
```

---

### POST /users
**Auth**: super_admin  
**Purpose**: Create new user

**Request**:
```json
{
  "name": "New User",
  "email": "newuser@example.com",
  "password": "password123",
  "role": "driver",
  "phone": "08123456789",
  "region": "Bandung"
}
```

**Response** (201): Same as register response

---

### GET /users/{id}
**Auth**: super_admin, coordinator, self  
**Purpose**: Get user detail

**Response** (200):
```json
{
  "success": true,
  "data": {
    "id": 2,
    "name": "Driver One",
    "email": "driver1@example.com",
    "role": "driver",
    "phone": "08123456789",
    "region": "Jakarta",
    "is_active": true,
    "statistics": {
      "total_deliveries": 25,
      "completed_deliveries": 23,
      "completion_rate": 92,
      "average_rating": 4.5
    },
    "created_at": "2026-12-28T10:00:00Z"
  }
}
```

---

### PUT /users/{id}
**Auth**: super_admin, self (limited)  
**Purpose**: Update user

**Request**:
```json
{
  "name": "Updated Name",
  "phone": "08199999999",
  "region": "Surabaya",
  "is_active": true  // super_admin only
}
```

**Response** (200):
```json
{
  "success": true,
  "message": "User updated successfully",
  "data": { /* updated user object */ }
}
```

---

### DELETE /users/{id}
**Auth**: super_admin  
**Purpose**: Delete user (soft delete)

**Response** (200):
```json
{
  "success": true,
  "message": "User deleted successfully"
}
```

---

## 🚨 Disaster Management Endpoints

### GET /disasters
**Auth**: Optional (public can filter their own reports)  
**Purpose**: Get disasters list

**Query Params**:
- page, per_page (pagination)
- status: pending|approved|rejected|assessed|assigned|in_progress|completed
- type: flood|earthquake|landslide|fire|storm|tsunami|volcanic|other
- urgency_level: critical|high|medium|low
- region: string
- start_date, end_date: ISO date
- search: string (search description)
- reference_number: string (track specific report)
- sort_by: priority|created_at|updated_at
- sort_order: asc|desc

**Example**: `GET /disasters?status=approved&type=flood&sort_by=priority&sort_order=desc`

**Response** (200):
```json
{
  "success": true,
  "data": {
    "disasters": [
      {
        "id": 1,
        "reference_number": "DR-20261229-001",
        "type": "flood",
        "description": "Heavy flooding in residential area",
        "latitude": -6.2088,
        "longitude": 106.8456,
        "address": "Jl. Sudirman, Jakarta",
        "status": "assessed",
        "urgency_level": "high",
        "reporter_name": "John Doe",
        "reporter_phone": "08123456789",
        "approved_by": {
          "id": 3,
          "name": "Coordinator A"
        },
        "approved_at": "2026-12-29T11:00:00Z",
        "assessment": {
          "severity": 8,
          "population_affected": 500,
          "priority_score": 85.5,
          "priority_rank": 2
        },
        "photos": [
          {
            "id": 1,
            "photo_url": "https://cloudinary.com/...",
            "caption": "Flooded street"
          }
        ],
        "created_at": "2026-12-29T10:00:00Z",
        "updated_at": "2026-12-29T11:30:00Z"
      }
    ],
    "pagination": { /*...*/ }
  }
}
```

---

### POST /disasters
**Auth**: Optional (anyone can report)  
**Purpose**: Create disaster report

**Request** (multipart/form-data):
```json
{
  "type": "flood",
  "description": "Heavy flooding in residential area",
  "latitude": -6.2088,
  "longitude": 106.8456,
  "address": "Jl. Sudirman, Jakarta",
  "urgency_level": "high",
  "reporter_name": "John Doe",  // Required if not authenticated
  "reporter_phone": "08123456789",  // Required
  "photos[]": [File, File]  // Optional, max 5 files, max 5MB each
}
```

**Validation**:
- type: required, in:flood,earthquake,landslide,fire,storm,tsunami,volcanic,other
- description: required, string, max:1000
- latitude: required, numeric, between:-90,90
- longitude: required, numeric, between:-180,180
- address: optional, string
- urgency_level: required, in:critical,high,medium,low
- reporter_name: required_without:auth
- reporter_phone: required, regex:phone
- photos: optional, array, max:5
- photos.*: image, max:5120 (5MB)

**Response** (201):
```json
{
  "success": true,
  "message": "Disaster report submitted successfully",
  "data": {
    "id": 1,
    "reference_number": "DR-20261229-001",
    "type": "flood",
    "description": "Heavy flooding in residential area",
    "latitude": -6.2088,
    "longitude": 106.8456,
    "address": "Jl. Sudirman, Jakarta",
    "status": "pending",
    "urgency_level": "high",
    "reporter_name": "John Doe",
    "reporter_phone": "08123456789",
    "photos": [],
    "created_at": "2026-12-29T10:00:00Z",
    "tracking_info": {
      "message": "Your report has been received. Reference number: DR-20261229-001",
      "next_steps": "Our team will review your report within 24 hours"
    }
  }
}
```

---

### GET /disasters/{id}
**Auth**: Optional  
**Purpose**: Get disaster detail

**Response** (200):
```json
{
  "success": true,
  "data": {
    "id": 1,
    "reference_number": "DR-20261229-001",
    "type": "flood",
    "description": "Heavy flooding in residential area",
    "latitude": -6.2088,
    "longitude": 106.8456,
    "address": "Jl. Sudirman, Jakarta",
    "status": "assessed",
    "urgency_level": "high",
    "reporter": {
      "id": 1,
      "name": "John Doe",
      "phone": "08123456789"
    },
    "approved_by": {
      "id": 3,
      "name": "Coordinator A",
      "email": "coord@example.com"
    },
    "approved_at": "2026-12-29T11:00:00Z",
    "assessment": {
      "id": 1,
      "severity": 8,
      "population_affected": 500,
      "casualties": 0,
      "access_difficulty": "medium",
      "supply_needs": {
        "food_kg": 250,
        "water_liter": 1500,
        "medicine_boxes": 5,
        "clothes_sets": 50,
        "blankets": 100
      },
      "priority_score": 85.5,
      "priority_rank": 2,
      "score_breakdown": {
        "severity_contribution": 32,
        "urgency_contribution": 29.75,
        "population_contribution": 23.75
      },
      "assessed_by": {
        "id": 3,
        "name": "Coordinator A"
      },
      "assessed_at": "2026-12-29T11:30:00Z"
    },
    "photos": [
      {
        "id": 1,
        "photo_url": "https://cloudinary.com/...",
        "caption": "Flooded street",
        "created_at": "2026-12-29T10:05:00Z"
      }
    ],
    "delivery_history": [
      {
        "id": 1,
        "delivery_id": 1,
        "status": "completed",
        "arrived_at": "2026-12-29T14:30:00Z",
        "completed_at": "2026-12-29T15:00:00Z",
        "supplies_delivered": {
          "food_kg": 250,
          "water_liter": 1500
        },
        "driver": {
          "id": 2,
          "name": "Driver One"
        }
      }
    ],
    "created_at": "2026-12-29T10:00:00Z",
    "updated_at": "2026-12-29T15:00:00Z"
  }
}
```

---

### GET /disasters/track/{reference_number}
**Auth**: Not required  
**Purpose**: Track disaster report status by reference number

**Example**: `GET /disasters/track/DR-20261229-001`

**Response** (200):
```json
{
  "success": true,
  "data": {
    "reference_number": "DR-20261229-001",
    "current_status": "in_progress",
    "timeline": [
      {
        "status": "pending",
        "timestamp": "2026-12-29T10:00:00Z",
        "description": "Report received"
      },
      {
        "status": "approved",
        "timestamp": "2026-12-29T11:00:00Z",
        "description": "Report approved by Coordinator A",
        "by": "Coordinator A"
      },
      {
        "status": "assessed",
        "timestamp": "2026-12-29T11:30:00Z",
        "description": "Needs assessment completed",
        "details": {
          "priority_score": 85.5,
          "priority_rank": 2
        }
      },
      {
        "status": "assigned",
        "timestamp": "2026-12-29T13:00:00Z",
        "description": "Delivery assigned to Driver One"
      },
      {
        "status": "in_progress",
        "timestamp": "2026-12-29T14:00:00Z",
        "description": "Driver en route",
        "eta": "2026-12-29T15:00:00Z"
      }
    ],
    "latest_update": "Driver is on the way. Estimated arrival: 15:00",
    "can_view_tracking": true,
    "tracking_url": "/disasters/1/track-live"
  }
}
```

---

### POST /disasters/{id}/approve
**Auth**: coordinator, super_admin  
**Purpose**: Approve disaster report

**Request**:
```json
{
  "notes": "Verified by field team"  // Optional
}
```

**Response** (200):
```json
{
  "success": true,
  "message": "Disaster report approved",
  "data": {
    "id": 1,
    "status": "approved",
    "approved_by": {
      "id": 3,
      "name": "Coordinator A"
    },
    "approved_at": "2026-12-29T11:00:00Z"
  }
}
```

---

### POST /disasters/{id}/reject
**Auth**: coordinator, super_admin  
**Purpose**: Reject disaster report

**Request**:
```json
{
  "reason": "Duplicate report / Insufficient information / Not a disaster"
}
```

**Validation**:
- reason: required, string, max:500

**Response** (200):
```json
{
  "success": true,
  "message": "Disaster report rejected",
  "data": {
    "id": 1,
    "status": "rejected",
    "rejection_reason": "Duplicate report",
    "rejected_by": {
      "id": 3,
      "name": "Coordinator A"
    },
    "rejected_at": "2026-12-29T11:00:00Z"
  }
}
```

---

### POST /disasters/{id}/assess
**Auth**: coordinator, super_admin  
**Purpose**: Create/update disaster assessment

**Request**:
```json
{
  "severity": 8,  // 1-10
  "population_affected": 500,
  "casualties": 0,
  "access_difficulty": "medium",  // easy|medium|hard
  "supply_needs": {
    "food_kg": 250,
    "water_liter": 1500,
    "medicine_boxes": 5,
    "clothes_sets": 50,
    "blankets": 100,
    "others": {
      "tents": 10,
      "flashlights": 50
    }
  }
}
```

**Validation**:
- severity: required, integer, between:1,10
- population_affected: required, integer, min:0
- casualties: optional, integer, min:0
- access_difficulty: required, in:easy,medium,hard
- supply_needs: required, json

**Response** (200):
```json
{
  "success": true,
  "message": "Assessment saved and priority calculated",
  "data": {
    "assessment": {
      "id": 1,
      "disaster_id": 1,
      "severity": 8,
      "population_affected": 500,
      "casualties": 0,
      "access_difficulty": "medium",
      "supply_needs": { /*...*/ },
      "priority_score": 85.5,
      "priority_rank": 2,
      "score_breakdown": {
        "severity_contribution": 32,
        "urgency_contribution": 29.75,
        "population_contribution": 23.75
      },
      "assessed_at": "2026-12-29T11:30:00Z"
    },
    "disaster": {
      "id": 1,
      "status": "assessed"
    }
  }
}
```

---

## 🏭 Warehouse Endpoints

### GET /warehouses
**Auth**: Any authenticated user  
**Purpose**: Get all warehouses

**Query Params**:
- is_active: boolean
- region: string

**Response** (200):
```json
{
  "success": true,
  "data": {
    "warehouses": [
      {
        "id": 1,
        "name": "Warehouse Jakarta Central",
        "address": "Jl. Gatot Subroto, Jakarta",
        "latitude": -6.2088,
        "longitude": 106.8456,
        "inventory": {
          "food_kg": 5000,
          "water_liter": 10000,
          "medicine_boxes": 200,
          "clothes_sets": 1000,
          "blankets": 500
        },
        "capacity_kg": 20000,
        "utilization_percentage": 75,
        "is_active": true,
        "created_at": "2026-12-01T00:00:00Z"
      }
    ]
  }
}
```

---

### POST /warehouses
**Auth**: super_admin  
**Purpose**: Create new warehouse

**Request**:
```json
{
  "name": "Warehouse Bandung",
  "address": "Jl. Asia Afrika, Bandung",
  "latitude": -6.9175,
  "longitude": 107.6191,
  "inventory": {
    "food_kg": 3000,
    "water_liter": 8000,
    "medicine_boxes": 150,
    "clothes_sets": 800,
    "blankets": 400
  },
  "capacity_kg": 15000
}
```

**Response** (201): Same structure as GET response

---

### PUT /warehouses/{id}/inventory
**Auth**: super_admin, coordinator  
**Purpose**: Update warehouse inventory

**Request**:
```json
{
  "inventory": {
    "food_kg": 4500,  // New total
    "water_liter": 9000,
    "medicine_boxes": 180
  }
}
```

**Response** (200):
```json
{
  "success": true,
  "message": "Inventory updated",
  "data": {
    "warehouse": { /*...*/ }
  }
}
```

---

## 🚚 Delivery Endpoints

### GET /deliveries
**Auth**: Required (filtered by role)  
**Purpose**: Get deliveries list

**Query Params**:
- driver_id: int (filter)
- status: pending|assigned|accepted|rejected|in_progress|completed|cancelled
- start_date, end_date: ISO date
- page, per_page

**Response** (200):
```json
{
  "success": true,
  "data": {
    "deliveries": [
      {
        "id": 1,
        "warehouse": {
          "id": 1,
          "name": "Warehouse Jakarta Central"
        },
        "driver": {
          "id": 2,
          "name": "Driver One",
          "phone": "08123456789"
        },
        "status": "in_progress",
        "total_stops": 5,
        "completed_stops": 2,
        "total_distance_km": 25.5,
        "estimated_time_minutes": 120,
        "assigned_at": "2026-12-29T13:00:00Z",
        "accepted_at": "2026-12-29T13:05:00Z",
        "started_at": "2026-12-29T14:00:00Z",
        "estimated_completion": "2026-12-29T16:00:00Z",
        "created_at": "2026-12-29T12:00:00Z"
      }
    ],
    "pagination": { /*...*/ }
  }
}
```

---

### POST /deliveries
**Auth**: coordinator, super_admin  
**Purpose**: Create delivery (after route optimization)

**Request**:
```json
{
  "warehouse_id": 1,
  "disaster_ids": [1, 2, 3, 4, 5],
  "route_data": {
    // Full output from AI optimization
    "optimized_sequence": [ /*...*/ ],
    "total_distance_km": 25.5,
    "estimated_time_minutes": 120
  },
  "driver_id": 2,  // Optional, can assign later
  "notes": "High priority delivery"
}
```

**Response** (201):
```json
{
  "success": true,
  "message": "Delivery created and assigned to driver",
  "data": {
    "delivery": {
      "id": 1,
      "warehouse_id": 1,
      "driver_id": 2,
      "status": "assigned",
      "route_data": { /*...*/ },
      "total_distance_km": 25.5,
      "estimated_time_minutes": 120,
      "stops": [
        {
          "id": 1,
          "disaster_id": 3,
          "sequence": 1,
          "status": "pending",
          "supplies_to_deliver": { /*...*/ }
        }
      ],
      "assigned_at": "2026-12-29T13:00:00Z",
      "created_at": "2026-12-29T12:00:00Z"
    }
  }
}
```

---

### GET /deliveries/{id}
**Auth**: Required  
**Purpose**: Get delivery detail with real-time tracking

**Response** (200):
```json
{
  "success": true,
  "data": {
    "id": 1,
    "warehouse": { /*...*/ },
    "driver": {
      "id": 2,
      "name": "Driver One",
      "phone": "08123456789",
      "current_location": {
        "latitude": -6.2088,
        "longitude": 106.8456,
        "last_updated": "2026-12-29T14:30:00Z"
      }
    },
    "status": "in_progress",
    "stops": [
      {
        "id": 1,
        "disaster_id": 3,
        "sequence": 1,
        "status": "completed",
        "disaster": {
          "id": 3,
          "reference_number": "DR-20261229-003",
          "type": "flood",
          "latitude": -6.2100,
          "longitude": 106.8460,
          "address": "Location A"
        },
        "supplies_to_deliver": {
          "food_kg": 100,
          "water_liter": 500
        },
        "supplies_delivered": {
          "food_kg": 100,
          "water_liter": 500
        },
        "arrived_at": "2026-12-29T14:10:00Z",
        "distributed_at": "2026-12-29T14:15:00Z",
        "completed_at": "2026-12-29T14:25:00Z",
        "recipient_name": "Village Chief",
        "notes": "All supplies received",
        "photos": [
          {
            "id": 1,
            "photo_url": "https://cloudinary.com/...",
            "caption": "Distribution completed"
          }
        ]
      },
      {
        "id": 2,
        "disaster_id": 1,
        "sequence": 2,
        "status": "in_progress",
        "disaster": {
          "id": 1,
          "reference_number": "DR-20261229-001",
          "latitude": -6.2150,
          "longitude": 106.8500,
          "address": "Location B"
        },
        "supplies_to_deliver": {
          "food_kg": 150,
          "water_liter": 750
        },
        "arrived_at": "2026-12-29T14:30:00Z",
        "estimated_completion": "2026-12-29T14:50:00Z"
      }
    ],
    "route_coordinates": [
      [-6.2088, 106.8456],
      [-6.2100, 106.8460],
      [-6.2150, 106.8500]
    ],
    "total_distance_km": 25.5,
    "estimated_time_minutes": 120,
    "progress_percentage": 40,
    "assigned_at": "2026-12-29T13:00:00Z",
    "accepted_at": "2026-12-29T13:05:00Z",
    "started_at": "2026-12-29T14:00:00Z",
    "estimated_completion": "2026-12-29T16:00:00Z"
  }
}
```

---

### POST /deliveries/{id}/accept
**Auth**: driver (assigned driver only)  
**Purpose**: Driver accepts delivery assignment

**Response** (200):
```json
{
  "success": true,
  "message": "Delivery accepted",
  "data": {
    "delivery": {
      "id": 1,
      "status": "accepted",
      "accepted_at": "2026-12-29T13:05:00Z"
    }
  }
}
```

---

### POST /deliveries/{id}/reject
**Auth**: driver (assigned driver only)  
**Purpose**: Driver rejects delivery assignment

**Request**:
```json
{
  "reason": "Vehicle issue / Personal emergency / Route too far / Other"
}
```

**Response** (200):
```json
{
  "success": true,
  "message": "Delivery rejected. Coordinator will reassign.",
  "data": {
    "delivery": {
      "id": 1,
      "status": "rejected",
      "rejection_reason": "Vehicle issue"
    }
  }
}
```

---

### POST /deliveries/{id}/start
**Auth**: driver (assigned driver only)  
**Purpose**: Start delivery journey

**Response** (200):
```json
{
  "success": true,
  "message": "Delivery started. GPS tracking activated.",
  "data": {
    "delivery": {
      "id": 1,
      "status": "in_progress",
      "started_at": "2026-12-29T14:00:00Z"
    }
  }
}
```

---

### POST /deliveries/{id}/track
**Auth**: driver (assigned driver only)  
**Purpose**: Send GPS location update

**Request**:
```json
{
  "latitude": -6.2088,
  "longitude": 106.8456,
  "accuracy": 10  // meters
}
```

**Response** (200):
```json
{
  "success": true,
  "message": "Location updated"
}
```

**Note**: This should be called every 10 seconds while delivery is in progress.

---

### POST /deliveries/{id}/stops/{stopId}/arrive
**Auth**: driver  
**Purpose**: Mark arrived at stop

**Response** (200):
```json
{
  "success": true,
  "message": "Arrival recorded",
  "data": {
    "stop": {
      "id": 1,
      "status": "arrived",
      "arrived_at": "2026-12-29T14:10:00Z"
    }
  }
}
```

---

### POST /deliveries/{id}/stops/{stopId}/complete
**Auth**: driver  
**Purpose**: Complete stop with photos

**Request** (multipart/form-data):
```json
{
  "supplies_delivered": {
    "food_kg": 100,
    "water_liter": 500
  },
  "recipient_name": "Village Chief",  // Optional
  "notes": "All supplies received",  // Optional
  "photos[]": [File, File]  // Required, min 2, max 5
}
```

**Response** (200):
```json
{
  "success": true,
  "message": "Stop completed",
  "data": {
    "stop": {
      "id": 1,
      "status": "completed",
      "completed_at": "2026-12-29T14:25:00Z",
      "photos": [
        {
          "id": 1,
          "photo_url": "https://cloudinary.com/...",
          "caption": "Distribution completed"
        }
      ]
    },
    "next_stop": {
      "id": 2,
      "sequence": 2,
      "disaster": { /*...*/ }
    }
  }
}
```

---

### POST /deliveries/{id}/complete
**Auth**: driver  
**Purpose**: Complete entire delivery

**Response** (200):
```json
{
  "success": true,
  "message": "Delivery completed successfully",
  "data": {
    "delivery": {
      "id": 1,
      "status": "completed",
      "completed_at": "2026-12-29T16:00:00Z",
      "summary": {
        "total_stops": 5,
        "completed_stops": 5,
        "total_distance_km": 25.5,
        "total_time_minutes": 115
      }
    }
  }
}
```

---

## 🤖 AI Service Endpoints

Base URL: `http://localhost:8001/api`

### POST /ai/calculate-priority
**Auth**: Backend service (API key)  
**Purpose**: Calculate disaster priority score

**Request**:
```json
{
  "disaster_id": 1,
  "severity": 8,
  "hours_since_disaster": 2,
  "population_affected": 500,
  "casualties": 0,
  "access_difficulty": "medium"
}
```

**Response** (200):
```json
{
  "success": true,
  "data": {
    "disaster_id": 1,
    "priority_score": 85.5,
    "priority_rank": null,  // Backend will update this
    "breakdown": {
      "severity_contribution": 32,
      "urgency_contribution": 29.75,
      "population_contribution": 23.75,
      "adjustments": {
        "access_difficulty": "medium",
        "casualties_boost": 0
      }
    },
    "confidence": 95,
    "calculated_at": "2026-12-29T11:30:00Z",
    "execution_time_ms": 45
  }
}
```

---

### POST /ai/optimize-route
**Auth**: Backend service (API key)  
**Purpose**: Optimize delivery route

**Request**:
```json
{
  "warehouse": {
    "id": 1,
    "latitude": -6.2088,
    "longitude": 106.8456
  },
  "disasters": [
    {
      "id": 1,
      "latitude": -6.2150,
      "longitude": 106.8500,
      "priority_score": 85.5,
      "supplies_weight": 650  // kg
    },
    {
      "id": 3,
      "latitude": -6.2100,
      "longitude": 106.8460,
      "priority_score": 92.0,
      "supplies_weight": 600
    }
  ],
  "vehicle": {
    "capacity_kg": 5000,
    "max_stops": 10
  },
  "options": {
    "optimize_for": "priority",  // priority|time|distance
    "avoid_tolls": false,
    "avoid_highways": false
  }
}
```

**Response** (200):
```json
{
  "success": true,
  "data": {
    "optimized_sequence": [
      {
        "disaster_id": 3,
        "sequence": 1,
        "latitude": -6.2100,
        "longitude": 106.8460,
        "priority_score": 92.0,
        "distance_from_previous_km": 0.5,
        "estimated_arrival": "14:10"
      },
      {
        "disaster_id": 1,
        "sequence": 2,
        "latitude": -6.2150,
        "longitude": 106.8500,
        "priority_score": 85.5,
        "distance_from_previous_km": 0.6,
        "estimated_arrival": "14:30"
      }
    ],
    "route_coordinates": [
      [-6.2088, 106.8456],
      [-6.2100, 106.8460],
      [-6.2150, 106.8500]
    ],
    "total_distance_km": 1.1,
    "estimated_time_minutes": 30,
    "total_stops": 2,
    "optimization_metrics": {
      "algorithm_used": "OR-Tools VRP",
      "execution_time_ms": 1250,
      "solutions_evaluated": 128,
      "optimality_gap": 2.5  // percentage
    },
    "warnings": []
  }
}
```

**Error** (400):
```json
{
  "success": false,
  "error": "optimization_failed",
  "message": "No feasible solution found",
  "details": {
    "reason": "Vehicle capacity exceeded",
    "total_weight_kg": 5500,
    "vehicle_capacity_kg": 5000
  }
}
```

---

## 🔔 Notification Endpoints

### GET /notifications
**Auth**: Required  
**Purpose**: Get user notifications

**Query Params**:
- is_read: boolean
- page, per_page

**Response** (200):
```json
{
  "success": true,
  "data": {
    "notifications": [
      {
        "id": 1,
        "type": "delivery_assigned",
        "title": "New Delivery Assignment",
        "message": "You have been assigned a new delivery with 5 stops",
        "data": {
          "delivery_id": 1,
          "total_stops": 5,
          "estimated_time_minutes": 120
        },
        "is_read": false,
        "created_at": "2026-12-29T13:00:00Z"
      }
    ],
    "unread_count": 3,
    "pagination": { /*...*/ }
  }
}
```

---

### POST /notifications/{id}/read
**Auth**: Required  
**Purpose**: Mark notification as read

**Response** (200):
```json
{
  "success": true,
  "message": "Notification marked as read"
}
```

---

### POST /notifications/read-all
**Auth**: Required  
**Purpose**: Mark all notifications as read

**Response** (200):
```json
{
  "success": true,
  "message": "All notifications marked as read"
}
```

---

## ⚙️ System Config Endpoints

### GET /system-configs
**Auth**: super_admin  
**Purpose**: Get all system configurations

**Response** (200):
```json
{
  "success": true,
  "data": {
    "configs": {
      "priority_weight_severity": "0.4",
      "priority_weight_urgency": "0.35",
      "priority_weight_population": "0.25"
    }
  }
}
```

---

### PUT /system-configs
**Auth**: super_admin  
**Purpose**: Update system configurations

**Request**:
```json
{
  "priority_weight_severity": 0.45,
  "priority_weight_urgency": 0.30,
  "priority_weight_population": 0.25
}
```

**Validation**:
- Weights must sum to 1.0
- Each weight between 0 and 1

**Response** (200):
```json
{
  "success": true,
  "message": "System configurations updated",
  "data": {
    "configs": { /*...*/ }
  }
}
```

---

## 📊 Statistics & Analytics Endpoints

### GET /dashboard/stats
**Auth**: Required (filtered by role)  
**Purpose**: Get dashboard statistics

**Response** (200):
```json
{
  "success": true,
  "data": {
    "disasters": {
      "total": 50,
      "pending": 5,
      "approved": 10,
      "assessed": 8,
      "in_progress": 12,
      "completed": 15
    },
    "deliveries": {
      "total": 25,
      "assigned": 3,
      "in_progress": 5,
      "completed": 17
    },
    "response_times": {
      "average_approval_time_hours": 4.5,
      "average_delivery_time_hours": 2.3
    },
    "coverage": {
      "total_population_helped": 12500,
      "total_supplies_distributed_kg": 8500
    }
  }
}
```

---

## 🔒 Standard Error Responses

### 400 Bad Request
```json
{
  "success": false,
  "message": "Validation error",
  "errors": {
    "email": ["The email field is required"],
    "password": ["The password must be at least 8 characters"]
  }
}
```

### 401 Unauthorized
```json
{
  "success": false,
  "message": "Unauthenticated"
}
```

### 403 Forbidden
```json
{
  "success": false,
  "message": "You do not have permission to perform this action"
}
```

### 404 Not Found
```json
{
  "success": false,
  "message": "Resource not found"
}
```

### 500 Server Error
```json
{
  "success": false,
  "message": "Internal server error",
  "error": "Detailed error message (dev only)"
}
```

---

## 🎯 Rate Limiting

```
Default: 60 requests per minute per user
API Key (AI Service): 1000 requests per minute
GPS Tracking: Unlimited (but throttled to 10s intervals)
```

---

## 🔐 Authentication Headers

```
Authorization: Bearer {token}
Accept: application/json
Content-Type: application/json (or multipart/form-data for file uploads)
```

---

**Total API Endpoints**: 40+  
**Last Updated**: 29 Desember 2026
