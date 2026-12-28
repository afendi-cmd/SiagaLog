# 🔄 ALUR KERJA SISTEM - LENGKAP & VISUAL

> **Purpose**: Penjelasan lengkap alur kerja sistem dari berbagai perspektif  
> **Last Updated**: 29 Desember 2026

---

## 📋 Daftar Isi

1. [Alur Utama Sistem](#alur-utama-sistem)
2. [Alur Per Role](#alur-per-role)
3. [Alur Data Flow](#alur-data-flow)
4. [User Journey](#user-journey)
5. [Sequence Diagrams](#sequence-diagrams)

---

## 🎯 1. ALUR UTAMA SISTEM

### High-Level Flow

```mermaid
graph TB
    Start([🚨 Bencana Terjadi]) --> Report[📢 Reporter Melaporkan]
    Report --> Review{🎯 Coordinator Review}
    
    Review -->|❌ Reject| NotifyReject[📧 Notify Reporter: Ditolak]
    Review -->|✅ Approve| Assess[📋 Assessment Kebutuhan]
    
    Assess --> Priority[🤖 AI Calculate Priority]
    Priority --> Score[📊 Get Priority Score & Rank]
    
    Score --> Select[🔍 Coordinator Select Multiple Disasters]
    Select --> Optimize[🗺️ AI Optimize Route]
    
    Optimize --> RouteResult[✅ Dapat Route Optimal]
    RouteResult --> AssignDriver[👤 Assign ke Driver]
    
    AssignDriver --> DriverNotif[📱 Driver Dapat Notifikasi]
    DriverNotif --> DriverDecision{🤔 Driver Accept?}
    
    DriverDecision -->|❌ Reject| Reassign[🔄 Coordinator Assign Driver Lain]
    DriverDecision -->|✅ Accept| StartDelivery[🚗 Driver Mulai Delivery]
    
    Reassign --> AssignDriver
    
    StartDelivery --> Navigate[🗺️ Navigate ke Lokasi]
    Navigate --> Arrive[📍 Tiba di Lokasi]
    Arrive --> Distribute[📦 Distribusi Bantuan]
    Distribute --> Photo[📸 Upload Foto Bukti]
    Photo --> CheckMore{❓ Ada Stop Lagi?}
    
    CheckMore -->|Yes| Navigate
    CheckMore -->|No| Complete[✅ Semua Stop Complete]
    
    Complete --> Report Card[📊 Generate Report]
    Report Card --> End([🎉 Selesai])
    
    style Start fill:#ff6b6b
    style End fill:#51cf66
    style Priority fill:#74b9ff
    style Optimize fill:#74b9ff
    style Complete fill:#51cf66
```

---

## 👥 2. ALUR PER ROLE

### 📢 **REPORTER (Masyarakat)**

#### Alur Lengkap:
```
1. Bencana Terjadi
   ↓
2. Buka App (TIDAK PERLU LOGIN!)
   ↓
3. Tap "Laporkan Bencana"
   ↓
4. Form Muncul:
   • GPS auto-detect lokasi
   • Atau manual search alamat
   • Pilih jenis bencana (dropdown)
   • Urgency level (dropdown)
   • Deskripsi (textarea)
   • Upload foto (opsional, max 5)
   • Input nama (opsional)
   • Input nomor HP (WAJIB untuk notifikasi)
   ↓
5. Tap "Submit"
   ↓
6. Validasi:
   ✅ Location valid?
   ✅ Phone number valid?
   ✅ Photos < 5MB each?
   ↓
7. ✅ Berhasil!
   • Dapat reference number: DR-20261229-001
   • Dapat estimasi review: 1-24 jam
   ↓
8. Simpan Reference Number
   ↓
9. Track Status Kapan Saja:
   • Input reference number
   • Lihat timeline:
     - Reported ✅
     - Under Review ⏳
     - Approved ✅
     - In Progress 🚗
     - Completed ✅
```

#### Timeline View untuk Reporter:
```
📱 TRACK STATUS: DR-20261229-001

✅ Reported
   29 Dec 2026, 10:00 AM
   Your report has been received

⏳ Under Review
   Status: Pending
   Est. Review Time: 1-24 hours

(Auto-update ketika ada progress)
```

---

### 🎯 **COORDINATOR (Koordinator Bencana)**

#### Alur Lengkap:

```
=== PHASE 1: REVIEW LAPORAN ===

1. Login ke App
   ↓
2. Dashboard Muncul:
   📊 Statistics:
   • 5 pending approval
   • 12 assessed
   • 8 in progress
   • 15 completed
   ↓
3. Tap "Pending Approval (5)"
   ↓
4. List Laporan Muncul:
   📋 DR-20261229-001 | Banjir | High | 2 jam lalu
   📋 DR-20261229-002 | Gempa | Critical | 30 min lalu
   ↓
5. Tap Salah Satu Laporan
   ↓
6. Detail Muncul:
   • Lokasi di map
   • Foto-foto
   • Deskripsi
   • Reporter info
   • Waktu laporan
   ↓
7. Keputusan:
   
   ✅ APPROVE?
   → Tap "Approve"
   → (Optional) Tambah notes
   → Konfirmasi
   → Status jadi "Approved"
   → Lanjut ke Assessment
   
   ❌ REJECT?
   → Tap "Reject"
   → Input alasan (WAJIB):
     • Duplicate report
     • Insufficient information
     • Not a disaster
     • Other (text input)
   → Konfirmasi
   → Reporter dapat notifikasi


=== PHASE 2: ASSESSMENT ===

8. Setelah Approve → Form Assessment Muncul:
   
   📋 DISASTER ASSESSMENT
   
   Severity Level (1-10): [======== 8 ]
   
   Population Affected: [ 500 ] orang
   
   Casualties: [ 0 ] orang
   
   Access Difficulty:
   ( ) Easy
   (•) Medium
   ( ) Hard
   
   Supply Needs:
   • Food: [ 250 ] kg
   • Water: [ 1500 ] liter
   • Medicine: [ 5 ] boxes
   • Clothes: [ 50 ] sets
   • Blankets: [ 100 ] pcs
   • Others: [ Tenda 10 buah ]
   
   [Save Assessment]
   ↓
9. Tap "Save Assessment"
   ↓
10. ⚡ AI AUTO-CALCULATE PRIORITY!
    Loading... (< 2 detik)
    ↓
11. Hasil Priority Muncul:
    
    🎯 PRIORITY SCORE: 85.5
    🏆 RANK: #2 (Highest Priority)
    
    Breakdown:
    • Severity: 32.0 (40%)
    • Urgency: 29.75 (35%)
    • Population: 23.75 (25%)
    
    Confidence: 95%
    
    [OK] [View All Rankings]


=== PHASE 3: ROUTE OPTIMIZATION ===

12. Tap "Create Delivery Route"
    ↓
13. Multi-Select Screen Muncul:
    
    📍 SELECT DISASTERS FOR ROUTE
    
    [✓] #2 - DR-001 | Banjir | Score 85.5 | 500 orang
    [✓] #3 - DR-003 | Gempa | Score 92.0 | 300 orang
    [✓] #4 - DR-005 | Longsor | Score 78.0 | 200 orang
    [ ] #5 - DR-007 | Banjir | Score 70.0 | 150 orang
    [ ] #8 - DR-009 | Kebakaran | Score 65.0 | 100 orang
    
    Selected: 3 disasters
    Total Population: 1000 orang
    Total Supplies: 1,850 kg
    
    [Next: Configure Route]
    ↓
14. Configuration Screen:
    
    ⚙️ ROUTE CONFIGURATION
    
    Warehouse:
    (•) Jakarta Central (5km from first location)
    ( ) Bandung Main (25km from first location)
    
    Vehicle:
    Capacity: [ 5000 ] kg
    Max Stops: [ 10 ]
    
    Optimize For:
    (•) Priority (Highest first)
    ( ) Time (Fastest route)
    ( ) Distance (Shortest route)
    
    [Calculate Optimal Route]
    ↓
15. Tap "Calculate Optimal Route"
    ↓
16. ⚡ AI CALCULATING...
    Loading... (5-10 detik)
    ↓
17. Hasil Optimization Muncul:
    
    ✅ OPTIMIZED ROUTE
    
    🗺️ Map dengan polyline route
    
    Sequence:
    📍 Warehouse Jakarta Central (Start)
         ↓ 5km, 12 min
    1️⃣ DR-003 | Gempa | Priority 92.0
         ↓ 3km, 8 min
    2️⃣ DR-001 | Banjir | Priority 85.5
         ↓ 4km, 10 min
    3️⃣ DR-005 | Longsor | Priority 78.0
    
    📊 Summary:
    • Total Distance: 12 km
    • Est. Time: 30 minutes (driving only)
    • Total Stops: 3
    • Vehicle Load: 1,850 kg / 5,000 kg (37%)
    
    [Save Route] [Re-optimize]
    ↓
18. Tap "Save Route"


=== PHASE 4: DRIVER ASSIGNMENT ===

19. Driver Selection Screen:
    
    👥 SELECT DRIVER
    
    Available Drivers:
    
    (•) Driver Andi
        📍 2 km from warehouse
        ⭐ Rating: 4.8/5.0
        🚗 Available now
        📊 Completed: 23/25 deliveries
    
    ( ) Driver Budi
        📍 8 km from warehouse
        ⭐ Rating: 4.5/5.0
        🚗 Available now
        📊 Completed: 18/20 deliveries
    
    [Assign to Selected Driver]
    ↓
20. Tap "Assign to Driver Andi"
    ↓
21. Confirmation:
    "Send delivery assignment to Driver Andi?"
    [Yes] [No]
    ↓
22. ✅ Assigned!
    📱 Push notification sent to driver
    ⏰ Waiting for driver response (timeout: 5 min)


=== PHASE 5: MONITORING ===

23. Monitoring Screen:
    
    🚗 ACTIVE DELIVERIES
    
    Driver Andi | 3 stops | In Progress
    
    🗺️ Live Map:
    • Blue marker: Driver current location (updating every 10s)
    • Red markers: Disaster locations
    • Green line: Planned route
    • Gray line: Completed route
    
    Status:
    ✅ Stop 1 - DR-003 | Completed at 14:25
    ⏳ Stop 2 - DR-001 | Arrived at 14:35, Distributing...
    ⏸️ Stop 3 - DR-005 | Pending
    
    ETA Stop 2 Completion: 14:50
    ETA All Complete: 15:30
    
    [Call Driver] [Send Message]
    ↓
24. Wait for Completion...
    (Auto-refresh setiap 10 detik)


=== PHASE 6: REVIEW COMPLETION ===

25. Ketika Driver Complete → Notification Muncul
    ↓
26. Tap Notification → Review Screen:
    
    ✅ DELIVERY COMPLETED
    
    Stop 1: DR-003 | Gempa
    ✅ Completed at 14:25
    📸 Photos (3):
    [Photo 1] [Photo 2] [Photo 3]
    📦 Delivered:
    • Food: 100 kg ✓
    • Water: 500 L ✓
    • Medicine: 2 boxes ✓
    👤 Received by: Pak RT
    📝 Notes: Semua diterima dengan baik
    
    Stop 2: DR-001 | Banjir
    ... (similar)
    
    Stop 3: DR-005 | Longsor
    ... (similar)
    
    [Approve Completion] [Request Revision]
    ↓
27. Tap "Approve Completion"
    ↓
28. ✅ Delivery Marked Complete!
    📊 Report auto-generated
    📧 Notifications sent to all stakeholders
```

---

### 🚗 **DRIVER (Pengemudi)**

#### Alur Lengkap:

```
=== PHASE 1: RECEIVE ASSIGNMENT ===

1. 📱 PUSH NOTIFICATION!
   "New Delivery Assignment"
   "3 stops, Est. 2 hours"
   [Open]
   ↓
2. Tap "Open"
   ↓
3. Assignment Detail Screen:
   
   📦 NEW DELIVERY ASSIGNMENT
   
   🗺️ Map dengan 3 markers
   
   Route Overview:
   • Start: Warehouse Jakarta Central
   • Stops: 3 locations
   • Distance: 12 km
   • Est. Time: 30 min (driving)
   • Priority: High
   
   Stop Details:
   1️⃣ DR-003 | Gempa Bumi
       📍 Jl. Sudirman No. 123
       📦 Food 100kg, Water 500L, Med 2 boxes
       ⏰ ETA: 14:15
   
   2️⃣ DR-001 | Banjir
       📍 Jl. Thamrin No. 45
       📦 Food 150kg, Water 750L, Med 3 boxes
       ⏰ ETA: 14:35
   
   3️⃣ DR-005 | Tanah Longsor
       📍 Jl. Gatsu No. 67
       📦 Food 200kg, Water 500L, Med 5 boxes
       ⏰ ETA: 14:50
   
   [Accept Assignment] [Reject]
   ↓
4. Decision:
   
   ✅ ACCEPT?
   → Tap "Accept Assignment"
   → Confirmation: "Start delivery now?"
   → [Yes, Start Now] [Accept, Start Later]
   → Status: Accepted ✅
   
   ❌ REJECT?
   → Tap "Reject"
   → Select Reason:
     ( ) Vehicle issue
     ( ) Personal emergency
     ( ) Route too far
     ( ) Other
   → If Other: [ Text input ]
   → [Submit Rejection]
   → Coordinator dapat notifikasi


=== PHASE 2: START DELIVERY ===

5. Jika "Start Now" → Delivery Screen:
   
   🚗 DELIVERY IN PROGRESS
   
   Current Stop: 1/3
   
   📍 Stop 1: DR-003 | Gempa
   Jl. Sudirman No. 123
   Distance: 5 km
   ETA: 12 min
   
   📦 To Deliver:
   • Food: 100 kg
   • Water: 500 L
   • Medicine: 2 boxes
   
   🗺️ [Open in Google Maps]
   🗺️ [Open in Waze]
   
   [Mark as Arrived] (disabled until close)
   ↓
6. Tap "Open in Google Maps"
   → Google Maps opens dengan directions
   → Drive menuju lokasi
   → (GPS auto-send ke server setiap 10 detik)


=== PHASE 3: AT LOCATION ===

7. Ketika Dekat (< 50m):
   → Button "Mark as Arrived" active ✅
   ↓
8. Tap "Mark as Arrived"
   ↓
9. Status Update:
   "✅ Arrived at Stop 1"
   Timestamp: 14:15
   ↓
10. Distribution Screen:
    
    📦 DISTRIBUTING SUPPLIES
    
    Stop 1: DR-003 | Gempa
    
    Checklist:
    [✓] Food: 100 kg
    [✓] Water: 500 L
    [✓] Medicine: 2 boxes
    
    📸 Take Photos (Min 2 required):
    [ Photo 1 ] [ Photo 2 ] [ + Add ]
    
    👤 Recipient Name (Optional):
    [ Pak RT Sudirman ]
    
    📝 Notes (Optional):
    [ Semua bantuan diterima dengan baik ]
    
    [Complete This Stop]
    ↓
11. Tap "+ Add Photo" (2x)
    → Camera opens
    → Take photo 1
    → Take photo 2
    ↓
12. Tap "Complete This Stop"
    ↓
13. Confirmation:
    "Mark Stop 1 as completed?"
    Photos: 2 ✓
    [Yes, Complete] [Cancel]
    ↓
14. Tap "Yes, Complete"
    ↓
15. ✅ Stop 1 Completed!
    "Great job! 2 stops remaining"
    
    Next Stop:
    2️⃣ DR-001 | Banjir
    Distance: 3 km
    ETA: 8 min
    
    [Navigate to Next Stop]


=== PHASE 4: CONTINUE TO NEXT STOPS ===

16. Tap "Navigate to Next Stop"
    → Repeat steps 6-15 untuk Stop 2
    → Repeat steps 6-15 untuk Stop 3
    ↓
17. After All Stops Completed:
    
    🎉 ALL DELIVERIES COMPLETED!
    
    Summary:
    ✅ Stop 1 - Completed at 14:25
    ✅ Stop 2 - Completed at 14:45
    ✅ Stop 3 - Completed at 15:10
    
    Total Time: 1h 10m
    Total Distance: 12 km
    Photos Uploaded: 6
    
    [Return to Warehouse] [View Full Report]
    ↓
18. Tap "Return to Warehouse"
    ↓
19. ✅ DELIVERY MISSION COMPLETE!
    "Thank you for your service! 🎉"
    
    Performance:
    ⭐⭐⭐⭐⭐ Excellent!
    • On time: Yes ✓
    • All photos: Yes ✓
    • No issues: Yes ✓
    
    [Back to Dashboard]
```

---

## 📊 3. ALUR DATA FLOW

```mermaid
sequenceDiagram
    participant R as Reporter (Mobile)
    participant B as Backend API
    participant DB as Database
    participant AI as AI Service
    participant C as Coordinator (Mobile)
    participant D as Driver (Mobile)
    
    R->>B: POST /disasters (Report)
    B->>DB: Save disaster
    B->>R: 201 Created (Reference #)
    
    C->>B: GET /disasters (Pending)
    B->>DB: Query disasters
    DB->>B: Disaster list
    B->>C: Disaster list
    
    C->>B: POST /disasters/{id}/approve
    B->>DB: Update status = approved
    B->>R: Send notification (approved)
    
    C->>B: POST /disasters/{id}/assess
    B->>AI: POST /ai/calculate-priority
    AI->>AI: Calculate score
    AI->>B: Priority score + rank
    B->>DB: Save assessment + score
    B->>C: Assessment saved
    
    C->>B: POST /ai/optimize-route
    B->>AI: POST /ai/optimize-route
    AI->>AI: Run OR-Tools VRP
    AI->>B: Optimized sequence
    B->>C: Optimized route
    
    C->>B: POST /deliveries (Assign driver)
    B->>DB: Save delivery
    B->>D: Push notification
    
    D->>B: POST /deliveries/{id}/accept
    B->>DB: Update status = accepted
    B->>C: Send notification
    
    D->>B: POST /deliveries/{id}/start
    B->>DB: Update status = in_progress
    B->>C: Send notification
    
    loop Every 10 seconds
        D->>B: POST /deliveries/{id}/track (GPS)
        B->>DB: Save GPS track
        B->>C: Real-time update
    end
    
    D->>B: POST /stops/{id}/arrive
    B->>DB: Update stop status
    B->>C: Notification
    
    D->>B: POST /stops/{id}/complete (Photos)
    B->>DB: Save completion + photos
    B->>C: Notification
    
    D->>B: POST /deliveries/{id}/complete
    B->>DB: Update status = completed
    B->>C: Notification
    B->>R: Notification (help received)
```

---

## 🎭 4. USER JOURNEY

### Journey Map: Reporter

```
📱 REPORTER JOURNEY

Emotion: 😰 Stress (Bencana terjadi)
Phase 1: Awareness
"Butuh bantuan cepat!"
↓
Action: Buka app / Search "lapor bencana"
↓
Emotion: 😊 Relief (Ada sistem pelaporan)
Phase 2: Report
- GPS auto-detect ✅ Easy!
- Form simple ✅ Cepat!
- Upload foto ✅ Bukti jelas!
- Dapat reference number ✅ Bisa tracking!
↓
Emotion: 😌 Hopeful
Phase 3: Wait
- Track status kapan saja
- Dapat notifikasi progress
- Lihat bantuan on the way
↓
Emotion: 😄 Happy
Phase 4: Receive Help
- Bantuan datang!
- Complete dengan bukti foto
↓
Emotion: 🙏 Grateful
Phase 5: Closure
- Lihat report lengkap
- Terima kasih ke tim

Pain Points yang Diatasi:
✅ No registration needed (cepat!)
✅ GPS auto-detect (mudah!)
✅ Real-time tracking (transparan!)
✅ Notifications (always informed!)
```

---

### Journey Map: Coordinator

```
👔 COORDINATOR JOURNEY

Emotion: 😟 Concerned (Dapat laporan)
Phase 1: Review
- Dashboard clear ✅
- Filter & sort mudah ✅
- Map view helpful ✅
↓
Emotion: 🤔 Analytical
Phase 2: Assessment
- Form terstruktur ✅
- AI auto-calculate ✅ Magic!
- Priority jelas ✅ No guessing!
↓
Emotion: 💡 Confident
Phase 3: Planning
- Multi-select disaster ✅
- AI optimize route ✅ Automatic!
- Visual map ✅ Clear!
↓
Emotion: 👍 Satisfied
Phase 4: Execution
- Driver assignment smooth ✅
- Real-time tracking ✅ Control!
- Communication easy ✅
↓
Emotion: ✅ Accomplished
Phase 5: Completion
- Review photos ✅ Evidence!
- Generate report ✅ Documentation!
- Impact measured ✅ Success!

Pain Points yang Diatasi:
✅ Manual prioritization → AI automatic!
✅ Manual routing → AI optimized!
✅ Lost track → Real-time GPS!
✅ No evidence → Photo required!
```

---

### Journey Map: Driver

```
🚗 DRIVER JOURNEY

Emotion: 📱 Notified
Phase 1: Assignment
- Push notification ✅ Immediate!
- Route clear on map ✅ Visual!
- Can accept/reject ✅ Choice!
↓
Emotion: 🗺️ Ready
Phase 2: Navigation
- Google Maps integration ✅ Familiar!
- Clear sequence ✅ No confusion!
- ETA accurate ✅ Predictable!
↓
Emotion: 📍 Focused
Phase 3: Delivery
- Checklist clear ✅ Organized!
- Photo required ✅ Accountability!
- Status update easy ✅ One tap!
↓
Emotion: ✅ Productive
Phase 4: Completion
- All stops done ✅ Clear end!
- Performance shown ✅ Recognition!
- Impact visible ✅ Meaningful!

Pain Points yang Diatasi:
✅ Unclear route → Optimized sequence!
✅ Paper-based → Digital checklist!
✅ No proof → Photo required!
✅ Manual reporting → Auto-status!
```

---

## 📱 5. SCREEN FLOW DIAGRAMS

### Reporter Flow:
```
[Splash Screen]
        ↓
[Landing/Home]
        ↓
[Report Disaster Form] ←→ [GPS Picker]
        ↓               ←→ [Photo Upload]
[Confirmation]
        ↓
[Reference Number Screen]
        ↓
[Track Status Screen] ←→ [Timeline View]
```

### Coordinator Flow:
```
[Login]
        ↓
[Dashboard]
        ├→ [Disaster List] ←→ [Disaster Map]
        │       ↓
        │   [Disaster Detail]
        │       ├→ [Approve/Reject]
        │       └→ [Assessment Form]
        │               ↓
        │           [Priority Result]
        │
        ├→ [Route Planning]
        │       ├→ [Multi-Select Disasters]
        │       ├→ [Configuration]
        │       └→ [Optimized Route View]
        │               ↓
        │           [Driver Selection]
        │
        └→ [Monitoring]
                ├→ [Active Deliveries]
                ├→ [Live Tracking Map]
                └→ [Completion Review]
```

### Driver Flow:
```
[Login]
        ↓
[Dashboard]
        ↓
[Assignment Notification]
        ↓
[Assignment Detail] ←→ [Map View]
        ↓
[Accept/Reject]
        ↓
[Delivery Screen]
        ├→ [Navigate (External Maps)]
        ├→ [Arrival Confirmation]
        └→ [Distribution Screen]
                ├→ [Photo Upload]
                ├→ [Checklist]
                └→ [Complete Stop]
                        ↓
                [Next Stop or Complete]
```

---

## 🎯 KESIMPULAN

### Alur Sistem = 6 Fase Utama:

1. **📢 Report** - Masyarakat lapor bencana (no login)
2. **✅ Review & Assess** - Coordinator approve & asses needs
3. **🤖 AI Calculate** - Priority score & route optimization
4. **👤 Assign** - Coordinator assign ke driver
5. **🚗 Execute** - Driver deliver dengan GPS tracking
6. **📊 Complete** - Review photos & generate report

### Key Success Factors:

✅ **Simple untuk Reporter** - No login, GPS auto, quick submit
✅ **Smart untuk Coordinator** - AI priority & routing, real-time monitoring
✅ **Clear untuk Driver** - Visual route, digital checklist, one-tap status
✅ **Transparent untuk Semua** - Real-time tracking, notifications, photo evidence

---

**File ini melengkapi SPEC_LENGKAP_100_PERSEN_EXECUTABLE.md dengan visualisasi tambahan!**

Lihat juga:
- Detail fitur per role: SPEC Section 4
- API endpoints: API_ENDPOINTS_COMPLETE.md
- Database: SPEC Section 7

**Last Updated**: 29 Desember 2026
