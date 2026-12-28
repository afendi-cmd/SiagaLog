# 📋 SPESIFIKASI LENGKAP 100% EXECUTABLE
## Sistem Logistik Bencana AI - Detail Implementasi

> **Status**: 100% Ready to Execute  
> **Last Updated**: 29 Desember 2026  
> **Purpose**: Panduan lengkap untuk implementasi tanpa ambiguitas

---

## 📑 Daftar Isi

1. [Overview Sistem](#overview-sistem)
2. [Alur Kerja & Bisnis Proses](#alur-kerja--bisnis-proses)
3. [Roles & Permissions](#roles--permissions)
4. [Fitur Lengkap Per Role](#fitur-lengkap-per-role)
5. [Fitur AI Detail](#fitur-ai-detail)
6. [API Gratis yang Digunakan](#api-gratis-yang-digunakan)
7. [Database Schema Complete](#database-schema-complete)
8. [API Endpoints Complete](#api-endpoints-complete)
9. [UI/UX Screens Detail](#uiux-screens-detail)
10. [Implementation Timeline](#implementation-timeline)

---

## 🎯 1. Overview Sistem

### Tujuan Sistem
Mengoptimalkan distribusi bantuan bencana menggunakan AI untuk:
- **Priority Scoring**: Menentukan lokasi mana yang harus didahulukan
- **Route Optimization**: Mencari rute tercepat untuk distribusi
- **Real-time Tracking**: Monitor status distribusi secara live

### Tech Stack Final

#### Backend (Laravel 13)
```yaml
Framework: Laravel 13
Database: 
  - Development: SQLite
  - Production: MySQL (Gratis via Railway/PlanetScale)
Authentication: Laravel Sanctum
API: RESTful JSON
```

#### Frontend (Expo React Native)
```yaml
Framework: Expo SDK 51 (Latest Stable)
Language: TypeScript
State Management: Zustand (lebih simple dari Redux)
API Client: Axios + React Query
Maps: React Native Maps (Gratis)
  - iOS: Apple Maps (built-in)
  - Android: Google Maps (free tier 25k requests/month)
Navigation: React Navigation v6
UI: React Native Paper (Material Design)
```

#### AI Service (Python)
```yaml
Language: Python 3.10+
Framework: FastAPI
Optimization: OR-Tools (Google, Gratis!)
ML: scikit-learn (Gratis)
Database: Shared MySQL dengan Backend
Deployment: Docker + Railway (Free Tier)
```

---

## 🔄 2. Alur Kerja & Bisnis Proses

### Alur Utama Sistem

```mermaid
graph TB
    Start[Bencana Terjadi] --> Report[Pelaporan Bencana]
    Report --> Admin[Admin Review Laporan]
    Admin --> Approve{Approved?}
    
    Approve -->|Yes| Assess[Assess Kebutuhan]
    Approve -->|No| Reject[Tolak Laporan]
    
    Assess --> Priority[AI Calculate Priority Score]
    Priority --> Warehouse[Pilih Warehouse]
    Warehouse --> Calculate[AI Optimize Route]
    
    Calculate --> Assign[Assign ke Driver]
    Assign --> Notify[Notify Driver via Push Notification]
    
    Notify --> Accept{Driver Accept?}
    Accept -->|Yes| Start Delivery[Mulai Perjalanan]
    Accept -->|No| Reassign[Assign Driver Lain]
    
    Start Delivery --> Track[Real-time GPS Tracking]
    Track --> Arrive[Tiba di Lokasi]
    Arrive --> Distribute[Distribusi Bantuan]
    Distribute --> Confirm[Konfirmasi Penerimaan]
    Confirm --> Photo[Upload Foto Bukti]
    Photo --> Complete[Complete]
    
    Complete --> Report Card[Generate Report]
    Report Card --> End[Selesai]
```

### Alur Detail Per Role

#### **👤 Super Admin**
```
1. Login ke sistem
2. Dashboard Overview
   - Total disasters
   - Active deliveries
   - System statistics
3. Manage Users
   - Create/Edit/Delete users
   - Assign roles
4. Manage Warehouses
   - Add warehouse locations
   - Set inventory
5. System Configuration
   - Set priority weights
   - Configure notifications
6. View All Reports & Analytics
```

#### **👤 Coordinator (Koordinator Bencana)**
```
1. Login ke sistem
2. Dashboard
   - Active disasters in area
   - Pending approvals
   - Delivery status
3. Review Disaster Reports
   - View dari public/reporter
   - Approve/Reject dengan alasan
4. Assess Disaster Needs
   - Input jumlah kebutuhan:
     * Makanan (kg)
     * Air (liter)
     * Obat-obatan (kotak)
     * Pakaian (sak)
     * Selimut (buah)
5. Calculate Priority (AI)
   - System auto-calculate based on:
     * Severity (1-10)
     * Time since disaster
     * Population affected
6. Create Optimization Request
   - Select multiple disasters
   - Choose warehouse
   - Set vehicle capacity
7. Review Optimized Route (AI)
   - See sequence
   - See estimated time
   - View map visualization
8. Assign to Driver
   - Choose available driver
   - Send notification
9. Monitor Delivery Progress
   - Real-time GPS tracking
   - Status updates
10. Review Completion
    - Verify photos
    - Confirm delivery
    - Generate report
```

#### **👤 Driver (Pengemudi)**
```
1. Login ke sistem
2. Dashboard
   - Assigned deliveries
   - Current location
3. View Delivery Assignment
   - List of locations
   - Route on map
   - Estimated time
4. Accept/Reject Assignment
   - If reject: provide reason
5. Start Delivery
   - Turn on GPS tracking
   - Navigate using maps
6. Update Status per Location
   - Arrived
   - Distributing
   - Completed
7. Upload Photo Proof
   - Photo of distribution
   - Photo with recipients
8. Mark Complete
9. View Delivery History
```

#### **👤 Reporter (Masyarakat/Public)**
```
1. Open App (No login required)
2. Report Disaster
   - Lokasi (GPS auto-detect)
   - Jenis bencana (dropdown)
   - Deskripsi
   - Upload foto (optional)
   - Contact info
3. Submit Report
4. Get Reference Number
5. Track Report Status
   - Pending review
   - Approved
   - In progress
   - Completed
```

---

## 👥 3. Roles & Permissions

### Role Definitions

| Role | Description | Access Level |
|------|-------------|--------------|
| **Super Admin** | System administrator, full access | 100% |
| **Coordinator** | Disaster response coordinator | 70% |
| **Driver** | Delivery driver | 30% |
| **Reporter** | Public/masyarakat | 10% |

### Permission Matrix

| Feature | Super Admin | Coordinator | Driver | Reporter |
|---------|-------------|-------------|--------|----------|
| **Dashboard Overview** | ✅ All stats | ✅ Area stats | ✅ Personal | ❌ |
| **User Management** | ✅ CRUD All | ❌ | ❌ | ❌ |
| **Warehouse Management** | ✅ CRUD | ✅ View | ✅ View | ❌ |
| **Disaster Reports** | ✅ View All | ✅ View & Approve | ✅ View assigned | ✅ Create only |
| **Disaster Assessment** | ✅ All | ✅ CRUD | ❌ | ❌ |
| **Priority Calculation** | ✅ All | ✅ Request | ❌ | ❌ |
| **Route Optimization** | ✅ All | ✅ Request | ✅ View assigned | ❌ |
| **Driver Assignment** | ✅ All | ✅ Assign | ❌ | ❌ |
| **Delivery Tracking** | ✅ All | ✅ Monitor All | ✅ Own only | ✅ Own reports |
| **Photo Upload** | ✅ All | ✅ View | ✅ Upload | ✅ Upload (reports) |
| **Reports & Analytics** | ✅ All | ✅ Area only | ✅ Own only | ❌ |
| **System Configuration** | ✅ | ❌ | ❌ | ❌ |

---

## 🎛️ 4. Fitur Lengkap Per Role

### 🔧 Super Admin Features

#### 1. User Management
```typescript
Features:
- List all users dengan pagination
- Filter by role, status, region
- Create new user
  * Input: name, email, password, role, phone, region
  * Validation: email unique, password min 8 char
- Edit user
- Delete user (soft delete)
- Reset password
- Activate/Deactivate account
```

#### 2. Warehouse Management
```typescript
Features:
- List all warehouses
- Add warehouse
  * Input: name, address, lat, lng, capacity, inventory
  * Validation: lat/lng valid coordinates
- Edit warehouse
- Delete warehouse
- View inventory levels
- Update inventory
```

#### 3. System Configuration
```typescript
Features:
- Set Priority Weights
  * W1 (Severity): slider 0-1
  * W2 (Urgency): slider 0-1
  * W3 (Population): slider 0-1
  * Total must = 1.0
- Configure Notifications
  * Email settings
  * Push notification settings
- Manage Disaster Types
  * Add/Edit/Delete types
- Manage Supply Categories
  * Add/Edit/Delete categories
```

#### 4. Analytics & Reports
```typescript
Features:
- Overview Dashboard
  * Total disasters (by status)
  * Total deliveries (completed/pending)
  * Total users (by role)
  * Response time average
  * Coverage area map
- Disaster Analytics
  * Trend over time
  * By type
  * By region
  * Response effectiveness
- Delivery Analytics
  * Completion rate
  * Average delivery time
  * Driver performance
- Export Reports
  * PDF
  * Excel
  * Date range filter
```

---

### 🎯 Coordinator Features

#### 1. Disaster Management Dashboard
```typescript
Features:
- Disaster List View
  * Pending approval (badge count)
  * Active disasters
  * Completed
  * Filter: status, type, region, date
  * Sort: priority, date, severity
- Map View
  * All disasters as markers
  * Color-coded by priority
  * Click marker → see details
  * Clustering for many markers
```

#### 2. Review & Approve Disaster Reports
```typescript
Features:
- View report details
  * Reporter info
  * Location on map
  * Photos
  * Description
  * Timestamp
- Approve Report
  * Proceed to assessment
- Reject Report
  * Input reason (required)
  * Notify reporter
```

#### 3. Disaster Assessment
```typescript
Features:
- Input Assessment Form
  * Severity: slider 1-10
  * Population affected: number
  * Estimated casualties: number
  * Access difficulty: dropdown (easy/medium/hard)
  * Disaster type: dropdown
  * Description: textarea
  
- Supply Needs Input
  * Food (kg): number
  * Water (liter): number
  * Medicine (box): number
  * Clothes (sack): number
  * Blankets (pcs): number
  * Others: custom items
  
- Save Assessment
  * Auto-calculate priority score (AI)
  * Update disaster status to "Assessed"
```

#### 4. AI Priority Calculation
```typescript
Features:
- Trigger Calculation
  * Manual: "Calculate Priority" button
  * Auto: on assessment save
  
- View Results
  * Priority Score (0-100)
  * Rank among all disasters
  * Breakdown:
    - Severity contribution
    - Urgency contribution  
    - Population contribution
  * Confidence level
  
- Adjust if needed
  * Override manual priority (with reason)
```

#### 5. Route Optimization Request
```typescript
Features:
- Select Multiple Disasters
  * Checkbox selection
  * Show on map
  * Total weight/volume calculation
  
- Configuration
  * Choose warehouse
  * Vehicle capacity (kg)
  * Max stops: number
  * Time window: start/end time
  * Preferred route type: fastest/shortest
  
- Request Optimization (AI)
  * Show loading state
  * Timeout: 30 seconds
  
- View Optimized Route
  * Sequence list (numbered)
  * Map with route line
  * Estimated total time
  * Estimated total distance
  * Delivery order
  * Load per stop
  
- Save Route or Re-optimize
  * Save: proceed to driver assignment
  * Re-optimize: change parameters
```

#### 6. Driver Assignment
```typescript
Features:
- View Available Drivers
  * Online status
  * Current location on map
  * Distance from warehouse
  * Current assignment count
  * Rating/performance
  
- Select Driver
  * Radio button selection
  * View driver details
  
- Send Assignment
  * Push notification to driver
  * Include: route details, estimated time, priority
  
- Wait for Acceptance
  * Real-time status update
  * Timeout: 5 minutes
  * If rejected: reason shown, select another driver
```

#### 7. Monitoring & Tracking
```typescript
Features:
- Active Deliveries List
  * Assigned
  * In Progress
  * Completed today
  
- Real-time Tracking
  * Driver location on map (updates every 10s)
  * Route visualization
  * Current stop indicator
  * ETA calculation
  * Status updates:
    - Departed warehouse
    - Arrived at location X
    - Distributing at location X
    - Completed location X
    - Returned to warehouse
    
- Communication
  * Call driver (phone)
  * Chat/message driver
  * Send alert/reminder
```

#### 8. Completion Review
```typescript
Features:
- View Completion Report
  * All stops completed
  * Photos uploaded
  * Timestamps
  * Signatures (optional)
  * Recipient names
  
- Verify & Approve
  * Check photos
  * Verify quantities
  * Approve completion
  
- Generate Final Report
  * Summary
  * Timeline
  * Photos
  * Export PDF
```

---

### 🚗 Driver Features

#### 1. Driver Dashboard
```typescript
Features:
- Today's Summary
  * Assigned deliveries
  * Completed deliveries
  * Total distance
  * Total time
  
- Current Status
  * Online/Offline toggle
  * Current location
  
- Upcoming Assignments
  * List with priority badge
  * Tap to view details
```

#### 2. View Assignment Details
```typescript
Features:
- Route Overview
  * Total stops
  * Total distance
  * Estimated time
  * Priority level
  
- Stop List
  * Numbered sequence
  * Location name
  * Address
  * Supplies to deliver
  * Contact info
  
- Map View
  * All stops as markers
  * Route line
  * Current location
  * "Navigate" button per stop
```

#### 3. Accept/Reject Assignment
```typescript
Features:
- Accept Assignment
  * Button: "Accept & Start"
  * Confirm dialog
  
- Reject Assignment
  * Button: "Reject"
  * Reason dropdown:
    - Vehicle issue
    - Personal emergency
    - Route too far
    - Other (text input)
  * Submit rejection
```

#### 4. Navigation & Delivery
```typescript
Features:
- Start Delivery
  * Turn on GPS tracking
  * Auto-send location every 10s
  * Status: "Departed"
  
- Navigate to Stop
  * "Navigate" button → opens Maps app
  * Choice: Google Maps / Waze / Apple Maps
  
- Arrive at Stop
  * Auto-detect arrival (geofence 50m)
  * Manual: "Mark Arrived" button
  * Status: "Arrived"
  * Timestamp recorded
  
- Distribute Supplies
  * Checklist of items to deliver
  * "Start Distribution" button
  * Status: "Distributing"
  
- Photo Upload
  * Required: min 2 photos
  * Optional: recipient signature
  * Photo types:
    - Distribution process
    - Recipients
    - Supplies delivered
  * Camera or gallery
  
- Complete Stop
  * "Mark Complete" button
  * Optional: recipient name input
  * Optional: notes
  * Status: "Completed"
  * Move to next stop
  
- Complete All Stops
  * "Return to Warehouse" button
  * Status: "Returning"
  * Final completion
```

#### 5. Issues & Support
```typescript
Features:
- Report Issue
  * During delivery
  * Issue types:
    - Road blocked
    - Location inaccessible
    - Recipient not found
    - Vehicle breakdown
    - Other
  * Take photo
  * Text description
  * Submit to coordinator
  
- Emergency Contact
  * Call coordinator
  * Emergency hotline
```

#### 6. History & Performance
```typescript
Features:
- Delivery History
  * Past deliveries list
  * Filter by date
  * View details
  * Photos
  
- Performance Stats
  * Total deliveries
  * On-time percentage
  * Rating/feedback
  * Achievements/badges
```

---

### 📢 Reporter (Public) Features

#### 1. Report Disaster (No Login)
```typescript
Features:
- Simple Form
  * Location:
    - Auto-detect GPS
    - Or search address
    - Or pick on map
  
  * Disaster Type:
    - Banjir
    - Gempa
    - Longsor
    - Kebakaran
    - Angin Topan
    - Other
  
  * Urgency Level:
    - Critical (merah)
    - High (oranye)
    - Medium (kuning)
    - Low (hijau)
  
  * Description: textarea (max 500 char)
  
  * Photos:
    - Upload up to 5 photos
    - Camera or gallery
  
  * Reporter Info:
    - Name (optional)
    - Phone (required for updates)
    - Email (optional)
  
- Submit Report
  * Validation checks
  * Show loading
  * Success: get reference number
  * Save reference locally
```

#### 2. Track Report Status
```typescript
Features:
- Input Reference Number
  * Or auto-load from saved
  
- View Status
  * Timeline view:
    - Reported (timestamp)
    - Under Review
    - Approved / Rejected
    - Assessment Done
    - Delivery Assigned
    - In Progress
    - Completed
  
  * If rejected: show reason
  
  * If in progress: show ETA
  
  * If completed: show completion photos
```

#### 3. Receive Notifications (Optional)
```typescript
Features:
- SMS Notifications (if phone provided)
  * Report received
  * Status updates
  * Delivery ETA
  
- Push Notifications (if app installed)
  * Same as SMS
```

---

## 🤖 5. Fitur AI Detail

### AI Feature 1: Priority Scoring System

#### **Input**
```typescript
interface PriorityInput {
  disaster_id: number;
  severity: number;           // 1-10, dari assessment coordinator
  hours_since_disaster: number; // Auto-calculated dari timestamp
  population_affected: number; // Dari assessment
  casualties: number;          // Optional, dari assessment
  access_difficulty: string;   // "easy" | "medium" | "hard"
}
```

#### **Algorithm**
```python
# Normalisasi inputs ke 0-1
def normalize(value, min_val, max_val):
    return (value - min_val) / (max_val - min_val)

# Hitung urgency score berdasarkan waktu
def calculate_urgency(hours):
    # Semakin lama, semakin urgent
    # 0 jam = 1.0 (most urgent)
    # 72 jam = 0.0 (least urgent dalam 3 hari)
    if hours >= 72:
        return 0.0
    return 1.0 - (hours / 72)

# Main priority calculation
def calculate_priority_score(input, weights):
    # Normalize severity (1-10 → 0-1)
    severity_norm = normalize(input.severity, 1, 10)
    
    # Calculate urgency
    urgency_norm = calculate_urgency(input.hours_since_disaster)
    
    # Normalize population (0-10000 → 0-1)
    population_norm = normalize(input.population_affected, 0, 10000)
    
    # Weighted sum
    score = (
        severity_norm * weights.W1 +
        urgency_norm * weights.W2 +
        population_norm * weights.W3
    )
    
    # Adjust for access difficulty
    if input.access_difficulty == "hard":
        score *= 1.2  # Increase priority for hard-to-reach areas
    elif input.access_difficulty == "easy":
        score *= 0.9
    
    # Adjust for casualties
    if input.casualties > 0:
        score *= 1.1
    
    # Clamp to 0-1
    score = min(1.0, max(0.0, score))
    
    # Convert to 0-100 for display
    return score * 100
```

#### **Default Weights** (Configurable)
```python
W1 (Severity) = 0.4      # 40% weight
W2 (Urgency) = 0.35      # 35% weight  
W3 (Population) = 0.25   # 25% weight
Total = 1.0
```

#### **Output**
```typescript
interface PriorityOutput {
  disaster_id: number;
  priority_score: number;      // 0-100
  rank: number;                // Rank among all active disasters
  breakdown: {
    severity_contribution: number;
    urgency_contribution: number;
    population_contribution: number;
  };
  confidence: number;          // 0-100, based on data completeness
  calculated_at: string;       // ISO timestamp
}
```

#### **Performance Requirements**
- Response time: < 100ms
- Accuracy: N/A (scoring system, not prediction)
- Consistency: Same inputs = same output

---

### AI Feature 2: Route Optimization

#### **Input**
```typescript
interface RouteOptimizationInput {
  warehouse: {
    id: number;
    lat: number;
    lng: number;
  };
  
  disasters: Array<{
    id: number;
    lat: number;
    lng: number;
    priority_score: number;
    supplies_weight: number;  // kg
  }>;
  
  vehicle: {
    capacity_kg: number;
    max_stops: number;
    start_time: string;        // HH:MM
    max_duration_hours: number;
  };
  
  options: {
    optimize_for: "time" | "distance" | "priority";
    avoid_tolls: boolean;
    avoid_highways: boolean;
  };
}
```

#### **Algorithm** (Using OR-Tools VRP)
```python
from ortools.constraint_solver import routing_enums_pb2
from ortools.constraint_solver import pywrapcp

def optimize_route(input):
    # 1. Create distance/time matrix
    matrix = create_distance_matrix(
        [input.warehouse] + input.disasters
    )
    
    # 2. Create routing model
    manager = pywrapcp.RoutingIndexManager(
        len(matrix),
        1,  # number of vehicles
        0   # warehouse index
    )
    routing = pywrapcp.RoutingModel(manager)
    
    # 3. Define cost function
    def distance_callback(from_index, to_index):
        from_node = manager.IndexToNode(from_index)
        to_node = manager.IndexToNode(to_index)
        return matrix[from_node][to_node]
    
    transit_callback_index = routing.RegisterTransitCallback(distance_callback)
    routing.SetArcCostEvaluatorOfAllVehicles(transit_callback_index)
    
    # 4. Add capacity constraint
    def demand_callback(from_index):
        from_node = manager.IndexToNode(from_index)
        if from_node == 0:  # warehouse
            return 0
        return input.disasters[from_node - 1].supplies_weight
    
    demand_callback_index = routing.RegisterUnaryTransitCallback(demand_callback)
    routing.AddDimensionWithVehicleCapacity(
        demand_callback_index,
        0,  # null capacity slack
        [input.vehicle.capacity_kg],  # vehicle maximum capacities
        True,  # start cumul to zero
        'Capacity'
    )
    
    # 5. Add priority weight
    # Higher priority locations get bonus for being visited earlier
    def priority_callback(from_index):
        from_node = manager.IndexToNode(from_index)
        if from_node == 0:
            return 0
        disaster = input.disasters[from_node - 1]
        # Inverse priority: high priority = low cost to visit
        return int((100 - disaster.priority_score) * 10)
    
    if input.options.optimize_for == "priority":
        priority_callback_index = routing.RegisterUnaryTransitCallback(priority_callback)
        routing.AddDimension(
            priority_callback_index,
            0,  # no slack
            100000,  # maximum value
            True,  # start cumul to zero
            'Priority'
        )
    
    # 6. Set search parameters
    search_parameters = pywrapcp.DefaultRoutingSearchParameters()
    search_parameters.first_solution_strategy = (
        routing_enums_pb2.FirstSolutionStrategy.PATH_CHEAPEST_ARC
    )
    search_parameters.local_search_metaheuristic = (
        routing_enums_pb2.LocalSearchMetaheuristic.GUIDED_LOCAL_SEARCH
    )
    search_parameters.time_limit.seconds = 30
    
    # 7. Solve
    solution = routing.SolveWithParameters(search_parameters)
    
    # 8. Extract solution
    if solution:
        return extract_solution(manager, routing, solution, input)
    else:
        raise Exception("No feasible solution found")

def extract_solution(manager, routing, solution, input):
    route = []
    index = routing.Start(0)
    total_distance = 0
    total_time = 0
    
    while not routing.IsEnd(index):
        node = manager.IndexToNode(index)
        if node > 0:  # Skip warehouse at start
            disaster = input.disasters[node - 1]
            route.append({
                "disaster_id": disaster.id,
                "sequence": len(route) + 1,
                "lat": disaster.lat,
                "lng": disaster.lng,
                "priority_score": disaster.priority_score
            })
        
        previous_index = index
        index = solution.Value(routing.NextVar(index))
        total_distance += routing.GetArcCostForVehicle(
            previous_index, index, 0
        )
    
    # Estimate time (distance / avg_speed)
    avg_speed_kmh = 40
    total_time = (total_distance / 1000) / avg_speed_kmh * 60  # minutes
    
    return {
        "optimized_sequence": route,
        "total_distance_km": total_distance / 1000,
        "estimated_time_minutes": int(total_time),
        "route_coordinates": get_route_coordinates(route)
    }

def create_distance_matrix(locations):
    # Option 1: Straight-line distance (Haversine)
    # Option 2: Use OSRM API (Free) for real road distances
    matrix = []
    for i, loc1 in enumerate(locations):
        row = []
        for j, loc2 in enumerate(locations):
            if i == j:
                distance = 0
            else:
                distance = haversine_distance(
                    loc1.lat, loc1.lng,
                    loc2.lat, loc2.lng
                )
            row.append(int(distance * 1000))  # convert to meters
        matrix.append(row)
    return matrix

def haversine_distance(lat1, lon1, lat2, lon2):
    from math import radians, cos, sin, asin, sqrt
    
    R = 6371  # Earth radius in km
    
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * asin(sqrt(a))
    
    return R * c
```

#### **Output**
```typescript
interface RouteOptimizationOutput {
  optimized_sequence: Array<{
    disaster_id: number;
    sequence: number;        // 1, 2, 3, ...
    lat: number;
    lng: number;
    priority_score: number;
    estimated_arrival: string;  // HH:MM
    supplies_to_deliver: {...};
  }>;
  
  total_distance_km: number;
  estimated_time_minutes: number;
  total_stops: number;
  
  route_coordinates: Array<[number, number]>;  // For map polyline
  
  optimization_metrics: {
    algorithm_used: string;
    execution_time_ms: number;
    solutions_evaluated: number;
  };
  
  warnings: Array<string>;  // e.g., "Vehicle capacity exceeded at stop 3"
}
```

#### **Performance Requirements**
- Response time: 
  - < 5s for 10 locations
  - < 15s for 50 locations
  - < 30s for 100 locations
- Optimality: Within 95% of optimal solution
- Success rate: > 95% (find feasible solution)

---

### AI Feature 3: Demand Forecasting (Future Enhancement)

#### **Purpose**
Predict supply needs based on:
- Historical disaster data
- Seasonal patterns
- Population density
- Weather forecasts

#### **Algorithm**
```python
# Simplified approach for MVP
# Full ML implementation can be added later

def forecast_demand(disaster_type, location, population):
    # Rule-based estimation for MVP
    base_needs = {
        "food_kg_per_person_per_day": 0.5,
        "water_liter_per_person_per_day": 3,
        "medicine_boxes_per_100_people": 1,
        "clothes_sets_per_10_people": 1,
        "blankets_per_5_people": 1
    }
    
    # Adjust by disaster type
    multiplier = {
        "flood": 1.2,
        "earthquake": 1.5,
        "landslide": 1.3,
        "fire": 1.1,
        "storm": 1.2
    }.get(disaster_type, 1.0)
    
    # Estimate for 3 days
    days = 3
    
    forecast = {
        "food_kg": int(population * base_needs["food_kg_per_person_per_day"] * days * multiplier),
        "water_liter": int(population * base_needs["water_liter_per_person_per_day"] * days * multiplier),
        "medicine_boxes": int((population / 100) * base_needs["medicine_boxes_per_100_people"] * multiplier),
        "clothes_sets": int((population / 10) * base_needs["clothes_sets_per_10_people"] * multiplier),
        "blankets": int((population / 5) * base_needs["blankets_per_5_people"] * multiplier)
    }
    
    return forecast
```

---

## 🌐 6. API Gratis yang Digunakan

### Maps & Location

#### **1. React Native Maps** ✅ GRATIS
```yaml
Platform: React Native
Cost: FREE
Limits: Unlimited
Features:
  - Display maps
  - Markers
  - Polylines (routes)
  - Current location
iOS: Uses Apple Maps (free)
Android: Uses Google Maps
```

#### **2. Google Maps Platform** (Android)
```yaml
Free Tier:
  - 25,000 map loads/month FREE
  - $7 per 1,000 after that
  - Dynamic Maps: $7/1000 requests
  
Recommendation: Stay within free tier
  - Typical usage: ~300 users × 10 views/day = 3,000/day
  - Monthly: 90,000 (need to optimize or upgrade)
  
Optimization:
  - Cache map tiles
  - Use static maps where possible
  - Implement map loading throttling
```

#### **3. OpenStreetMap + OSRM** ✅ GRATIS
```yaml
Service: Open Source Routing Machine
Cost: FREE
Limits: 
  - Public API: Fair use (don't abuse)
  - Self-hosted: Unlimited
  
Features:
  - Turn-by-turn directions
  - Route calculation
  - Distance matrix
  
API Endpoint: https://router.project-osrm.org
  
Recommendation: Use for route calculation
Alternative if limit reached: Self-host OSRM
```

#### **4. Nominatim (Geocoding)** ✅ GRATIS
```yaml
Service: OpenStreetMap Geocoding
Cost: FREE
Limits: 1 request/second
Features:
  - Address → Coordinates
  - Coordinates → Address
  
API: https://nominatim.openstreetmap.org

Recommendation: Use for address search
```

### Database

#### **5. PlanetScale** ✅ GRATIS
```yaml
Service: Serverless MySQL
Free Tier:
  - 1 database
  - 10 GB storage
  - 1 billion row reads/month
  - 10 million row writes/month
  
Perfect for: Backend database

Setup:
  1. Sign up: planetscale.com
  2. Create database
  3. Get connection string
  4. Use in Laravel .env
```

#### **Alternative: Railway** ✅ GRATIS
```yaml
Service: Cloud Platform
Free Tier:
  - $5 credit/month (500 hours)
  - MySQL, PostgreSQL
  - Up to 1GB RAM
  
Perfect for: Backend + AI Service
```

### AI & Optimization

#### **6. OR-Tools** ✅ GRATIS
```yaml
Service: Google Optimization Tools
Cost: FREE & Open Source
Features:
  - Vehicle Routing Problem (VRP)
  - Constraint Programming
  - Linear Programming
  
Perfect for: Route optimization
Installation: pip install ortools
```

#### **7. scikit-learn** ✅ GRATIS
```yaml
Service: Machine Learning Library
Cost: FREE & Open Source
Features:
  - Classification
  - Regression
  - Clustering
  
Perfect for: Demand forecasting (future)
Installation: pip install scikit-learn
```

### Hosting & Deployment

#### **8. Railway** ✅ GRATIS (Trial)
```yaml
Service: Cloud Platform
Free Tier: $5/month credit
Perfect for:
  - Backend API (Laravel)
  - AI Service (Python/FastAPI)
  - Database (MySQL)
  
Setup:
  1. Connect GitHub repo
  2. Auto-deploy on push
  3. Environment variables
```

#### **9. Expo** ✅ GRATIS
```yaml
Service: React Native Platform
Free Tier:
  - Unlimited app builds
  - EAS Build: Free for open source
  - EAS Submit: Free
  - EAS Update: Unlimited
  
Perfect for: Mobile app deployment
```

### Push Notifications

#### **10. Expo Push Notifications** ✅ GRATIS
```yaml
Service: Expo Notifications
Cost: FREE
Limits: Unlimited
Features:
  - Push notifications
  - iOS & Android
  - Easy integration
  
Perfect for: Driver & coordinator notifications
```

### File Storage

#### **11. Cloudinary** ✅ GRATIS
```yaml
Service: Image & Video Management
Free Tier:
  - 25 GB storage
  - 25 GB bandwidth/month
  - Unlimited transformations
  
Perfect for: Disaster photos, proof photos

Alternative: **Supabase Storage**
  - 1 GB free
  - Open source
```

### Summary Cost Analysis

```
Total Monthly Cost: $0 - $5

Breakdown:
✅ Maps: FREE (within limits)
✅ Database: FREE (PlanetScale/Railway)
✅ Hosting: FREE (Railway $5 credit)
✅ AI/Optimization: FREE (OR-Tools)
✅ Push Notifications: FREE (Expo)
✅ File Storage: FREE (Cloudinary)
✅ Routing API: FREE (OSRM)

Potential Scaling Costs:
- If >25k map loads/month: ~$7-20/month
- If >500 compute hours: ~$5-15/month
- If >25GB image storage: ~$5-10/month

Total if scaled: ~$20-45/month
Still very affordable for college project!
```

---

## 🗄️ 7. Database Schema Complete

### ERD (Entity Relationship Diagram)

```mermaid
erDiagram
    USERS ||--o{ DISASTERS : creates
    USERS ||--o{ DELIVERIES : assigned_to
    DISASTERS ||--o{ DISASTER_ASSESSMENTS : has
    DISASTERS ||--o{ DISASTER_PHOTOS : has
    WAREHOUSES ||--o{ DELIVERIES : starts_from
    DELIVERIES ||--o{ DELIVERY_STOPS : contains
    DELIVERY_STOPS ||--o{ DELIVERY_PHOTOS : has
    DISASTERS ||--o{ DELIVERY_STOPS : delivered_to
    
    USERS {
        bigint id PK
        string name
        string email UK
        string password
        enum role
        string phone
        string region
        timestamp email_verified_at
        boolean is_active
        timestamps
    }
    
    DISASTERS {
        bigint id PK
        bigint reporter_id FK
        string reference_number UK
        string type
        string description
        decimal latitude
        decimal longitude
        string address
        enum status
        enum urgency_level
        string reporter_name
        string reporter_phone
        bigint approved_by FK
        timestamp approved_at
        string rejection_reason
        timestamps
        softDeletes
    }
    
    DISASTER_ASSESSMENTS {
        bigint id PK
        bigint disaster_id FK UK
        bigint assessed_by FK
        integer severity
        integer population_affected
        integer casualties
        enum access_difficulty
        json supply_needs
        decimal priority_score
        integer priority_rank
        json score_breakdown
        timestamp assessed_at
        timestamps
    }
    
    DISASTER_PHOTOS {
        bigint id PK
        bigint disaster_id FK
        string photo_url
        string caption
        timestamps
    }
    
    WAREHOUSES {
        bigint id PK
        string name
        string address
        decimal latitude
        decimal longitude
        json inventory
        integer capacity_kg
        boolean is_active
        timestamps
    }
    
    DELIVERIES {
        bigint id PK
        bigint warehouse_id FK
        bigint driver_id FK
        bigint created_by FK
        enum status
        json route_data
        decimal total_distance_km
        integer estimated_time_minutes
        timestamp assigned_at
        timestamp accepted_at
        timestamp started_at
        timestamp completed_at
        string rejection_reason
        timestamps
    }
    
    DELIVERY_STOPS {
        bigint id PK
        bigint delivery_id FK
        bigint disaster_id FK
        integer sequence
        enum status
        json supplies_delivered
        timestamp arrived_at
        timestamp distributed_at
        timestamp completed_at
        string recipient_name
        string notes
        timestamps
    }
    
    DELIVERY_PHOTOS {
        bigint id PK
        bigint delivery_stop_id FK
        string photo_url
        string caption
        timestamps
    }
    
    GPS_TRACKS {
        bigint id PK
        bigint delivery_id FK
        decimal latitude
        decimal longitude
        decimal accuracy
        timestamp recorded_at
    }
    
    NOTIFICATIONS {
        bigint id PK
        bigint user_id FK
        string type
        string title
        string message
        json data
        boolean is_read
        timestamp read_at
        timestamps
    }
    
    SYSTEM_CONFIGS {
        bigint id PK
        string key UK
        string value
        string description
        timestamps
    }
```

### Table Definitions (Laravel Migrations)

#### **users**
```php
Schema::create('users', function (Blueprint $table) {
    $table->id();
    $table->string('name');
    $table->string('email')->unique();
    $table->string('password');
    $table->enum('role', ['super_admin', 'coordinator', 'driver', 'reporter'])
          ->default('reporter');
    $table->string('phone')->nullable();
    $table->string('region')->nullable();
    $table->timestamp('email_verified_at')->nullable();
    $table->boolean('is_active')->default(true);
    $table->rememberToken();
    $table->timestamps();
    
    $table->index('role');
    $table->index('is_active');
});
```

#### **disasters**
```php
Schema::create('disasters', function (Blueprint $table) {
    $table->id();
    $table->foreignId('reporter_id')->nullable()->constrained('users');
    $table->string('reference_number')->unique();
    $table->enum('type', [
        'flood', 'earthquake', 'landslide', 'fire', 
        'storm', 'tsunami', 'volcanic', 'other'
    ]);
    $table->text('description');
    $table->decimal('latitude', 10, 8);
    $table->decimal('longitude', 11, 8);
    $table->string('address')->nullable();
    $table->enum('status', [
        'pending', 'approved', 'rejected', 'assessed', 
        'assigned', 'in_progress', 'completed'
    ])->default('pending');
    $table->enum('urgency_level', ['critical', 'high', 'medium', 'low'])
          ->default('medium');
    $table->string('reporter_name')->nullable();
    $table->string('reporter_phone')->nullable();
    $table->foreignId('approved_by')->nullable()->constrained('users');
    $table->timestamp('approved_at')->nullable();
    $table->text('rejection_reason')->nullable();
    $table->timestamps();
    $table->softDeletes();
    
    $table->index('status');
    $table->index('type');
    $table->index(['latitude', 'longitude']);
});
```

#### **disaster_assessments**
```php
Schema::create('disaster_assessments', function (Blueprint $table) {
    $table->id();
    $table->foreignId('disaster_id')->unique()->constrained()->onDelete('cascade');
    $table->foreignId('assessed_by')->constrained('users');
    $table->integer('severity')->default(5); // 1-10
    $table->integer('population_affected')->default(0);
    $table->integer('casualties')->default(0);
    $table->enum('access_difficulty', ['easy', 'medium', 'hard'])->default('medium');
    $table->json('supply_needs'); // {food_kg, water_liter, medicine_boxes, ...}
    $table->decimal('priority_score', 5, 2)->default(0); // 0-100
    $table->integer('priority_rank')->nullable();
    $table->json('score_breakdown')->nullable();
    $table->timestamp('assessed_at');
    $table->timestamps();
    
    $table->index('priority_score');
    $table->index('priority_rank');
});
```

#### **disaster_photos**
```php
Schema::create('disaster_photos', function (Blueprint $table) {
    $table->id();
    $table->foreignId('disaster_id')->constrained()->onDelete('cascade');
    $table->string('photo_url');
    $table->string('caption')->nullable();
    $table->timestamps();
    
    $table->index('disaster_id');
});
```

#### **warehouses**
```php
Schema::create('warehouses', function (Blueprint $table) {
    $table->id();
    $table->string('name');
    $table->string('address');
    $table->decimal('latitude', 10, 8);
    $table->decimal('longitude', 11, 8);
    $table->json('inventory'); // {food_kg, water_liter, ...}
    $table->integer('capacity_kg')->default(10000);
    $table->boolean('is_active')->default(true);
    $table->timestamps();
    
    $table->index('is_active');
});
```

#### **deliveries**
```php
Schema::create('deliveries', function (Blueprint $table) {
    $table->id();
    $table->foreignId('warehouse_id')->constrained();
    $table->foreignId('driver_id')->nullable()->constrained('users');
    $table->foreignId('created_by')->constrained('users');
    $table->enum('status', [
        'pending', 'assigned', 'accepted', 'rejected',
        'in_progress', 'completed', 'cancelled'
    ])->default('pending');
    $table->json('route_data'); // Full optimization output
    $table->decimal('total_distance_km', 8, 2);
    $table->integer('estimated_time_minutes');
    $table->timestamp('assigned_at')->nullable();
    $table->timestamp('accepted_at')->nullable();
    $table->timestamp('started_at')->nullable();
    $table->timestamp('completed_at')->nullable();
    $table->text('rejection_reason')->nullable();
    $table->timestamps();
    
    $table->index('driver_id');
    $table->index('status');
});
```

#### **delivery_stops**
```php
Schema::create('delivery_stops', function (Blueprint $table) {
    $table->id();
    $table->foreignId('delivery_id')->constrained()->onDelete('cascade');
    $table->foreignId('disaster_id')->constrained();
    $table->integer('sequence'); // 1, 2, 3, ...
    $table->enum('status', [
        'pending', 'arrived', 'distributing', 'completed', 'skipped'
    ])->default('pending');
    $table->json('supplies_delivered');
    $table->timestamp('arrived_at')->nullable();
    $table->timestamp('distributed_at')->nullable();
    $table->timestamp('completed_at')->nullable();
    $table->string('recipient_name')->nullable();
    $table->text('notes')->nullable();
    $table->timestamps();
    
    $table->index(['delivery_id', 'sequence']);
    $table->index('status');
});
```

#### **delivery_photos**
```php
Schema::create('delivery_photos', function (Blueprint $table) {
    $table->id();
    $table->foreignId('delivery_stop_id')->constrained()->onDelete('cascade');
    $table->string('photo_url');
    $table->string('caption')->nullable();
    $table->timestamps();
});
```

#### **gps_tracks**
```php
Schema::create('gps_tracks', function (Blueprint $table) {
    $table->id();
    $table->foreignId('delivery_id')->constrained()->onDelete('cascade');
    $table->decimal('latitude', 10, 8);
    $table->decimal('longitude', 11, 8);
    $table->decimal('accuracy', 5, 2)->nullable(); // meters
    $table->timestamp('recorded_at');
    
    $table->index(['delivery_id', 'recorded_at']);
});
```

#### **notifications**
```php
Schema::create('notifications', function (Blueprint $table) {
    $table->id();
    $table->foreignId('user_id')->constrained()->onDelete('cascade');
    $table->string('type'); // delivery_assigned, status_update, etc.
    $table->string('title');
    $table->text('message');
    $table->json('data')->nullable();
    $table->boolean('is_read')->default(false);
    $table->timestamp('read_at')->nullable();
    $table->timestamps();
    
    $table->index(['user_id', 'is_read']);
});
```

#### **system_configs**
```php
Schema::create('system_configs', function (Blueprint $table) {
    $table->id();
    $table->string('key')->unique();
    $table->text('value');
    $table->string('description')->nullable();
    $table->timestamps();
});

// Seed default configs
DB::table('system_configs')->insert([
    ['key' => 'priority_weight_severity', 'value' => '0.4', 'description' => 'W1'],
    ['key' => 'priority_weight_urgency', 'value' => '0.35', 'description' => 'W2'],
    ['key' => 'priority_weight_population', 'value' => '0.25', 'description' => 'W3'],
]);
```

---

Saya akan lanjutkan dengan API Endpoints, UI Screens, dan Timeline. Apakah Anda ingin saya lanjutkan sekarang atau ada bagian yang ingin didiskusikan lebih detail dulu?