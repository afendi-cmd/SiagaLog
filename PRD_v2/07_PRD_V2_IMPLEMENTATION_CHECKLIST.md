# ✅ PRD v2.0 - IMPLEMENTATION CHECKLIST

> **Version:** 2.0  
> **Date:** 29 Desember 2026  
> **Purpose:** Complete task breakdown for team execution

---

## 📊 PROGRESS TRACKER

### Overall Progress: 40% → 100%

**Current Status (v1.0):**
- ✅ Backend Structure: 100%
- ✅ Auth Endpoints: 4/4 (100%)
- ✅ Disasters Endpoints: 13/13 (100%)
- ✅ Warehouses Endpoints: 5/5 (100%)
- ✅ Deliveries Endpoints: 15/15 (100%)
- ⏳ Users Endpoints: 0/5 (0%)
- ⏳ Notifications Endpoints: 0/3 (0%)
- ⏳ Config Endpoints: 0/2 (0%)
- ⏳ AI Endpoints: 1/3 (33%)

**Target (v2.0):**
- ✅ All 43 endpoints (100%)
- ✅ All 13 tables (100%)
- ✅ Production patterns (Concurrency, Idempotency, Audit)
- ✅ Security hardening
- ✅ Testing (80% coverage)

---

## 🎯 PHASE 1: FINISH CORE FEATURES (Week 1)

### Estimated: 20-25 hours

### Task 1.1: Users Management Module (5-6 hours)

**Owner:** Fikrul  
**Priority:** HIGH

- [ ] **1.1.1** Create user service (`app/services/user_service.py`) - 1h
  - [ ] `get_users()` with filters (role, search)
  - [ ] `get_user_by_id()`
  - [ ] `update_user()` with authorization
  - [ ] `update_user_role()` (admin only)
  - [ ] `delete_user()` (soft delete)
  - [ ] `get_user_stats()`

- [ ] **1.1.2** Create user schemas (update `app/schemas/user.py`) - 30min
  - [ ] `UserUpdate` schema
  - [ ] `UserRoleUpdate` schema
  - [ ] `UserStatsResponse` schema

- [ ] **1.1.3** Create user router (`app/routers/users.py`) - 2h
  - [ ] `GET /api/users/` - List users with filters
  - [ ] `GET /api/users/{id}` - Get user by ID
  - [ ] `PUT /api/users/{id}` - Update user
  - [ ] `PUT /api/users/{id}/role` - Update role (admin only)
  - [ ] `DELETE /api/users/{id}` - Soft delete

- [ ] **1.1.4** Add router to main.py - 5min

- [ ] **1.1.5** Test all 5 endpoints - 1.5h
  - [ ] Test list with filters
  - [ ] Test authorization (self vs admin)
  - [ ] Test role update (permissions)
  - [ ] Test delete (permissions)

**Deliverable:** 5 working endpoints, tested ✅

---

### Task 1.2: Notifications Module (4-5 hours)

**Owner:** Fikrul  
**Priority:** MEDIUM

- [ ] **1.2.1** Create notification model (already exists) - 0h

- [ ] **1.2.2** Create notification service - 1h
  - [ ] `create_notification()`
  - [ ] `get_user_notifications()` with filters
  - [ ] `mark_as_read()`
  - [ ] `delete_notification()`

- [ ] **1.2.3** Create notification schemas - 30min
  - [ ] `NotificationCreate`
  - [ ] `NotificationResponse`

- [ ] **1.2.4** Create notification router - 1.5h
  - [ ] `POST /api/notifications/` - Create (admin only)
  - [ ] `GET /api/notifications/` - Get my notifications
  - [ ] `PUT /api/notifications/{id}/read` - Mark as read

- [ ] **1.2.5** Add router to main.py - 5min

- [ ] **1.2.6** Test all 3 endpoints - 1h

**Deliverable:** 3 working endpoints ✅

---

### Task 1.3: System Config Module (3-4 hours)

**Owner:** Fikrul  
**Priority:** LOW

- [ ] **1.3.1** Create system_configs model (already defined in schema) - 0h

- [ ] **1.3.2** Create config service - 1h
  - [ ] `get_configs()` with public filter
  - [ ] `get_config_by_key()`
  - [ ] `update_config()` (admin only)
  - [ ] `create_config()` (admin only)

- [ ] **1.3.3** Create config schemas - 30min
  - [ ] `ConfigCreate`
  - [ ] `ConfigUpdate`
  - [ ] `ConfigResponse`

- [ ] **1.3.4** Create config router - 1h
  - [ ] `GET /api/config/` - List configs
  - [ ] `PUT /api/config/{key}` - Update config (admin only)

- [ ] **1.3.5** Seed initial configs - 30min
  ```python
  initial_configs = [
      {"key": "app_name", "value": "Logistik Bencana AI", "is_public": True},
      {"key": "version", "value": "2.0.0", "is_public": True},
      {"key": "gps_tracking_interval_seconds", "value": "30", "is_public": True}
  ]
  ```

- [ ] **1.3.6** Test endpoints - 1h

**Deliverable:** 2 working endpoints ✅

---

### Task 1.4: AI Route Optimization (6-8 hours)

**Owner:** Ronal  
**Priority:** HIGH

- [ ] **1.4.1** Install OR-Tools - 10min
  ```bash
  pip install ortools
  ```

- [ ] **1.4.2** Implement distance calculation (Haversine) - 1h
  - [ ] Create `app/utils/geo.py`
  - [ ] `calculate_distance(lat1, lon1, lat2, lon2)`
  - [ ] Test with known coordinates

- [ ] **1.4.3** Implement VRP solver - 3h
  - [ ] Create `app/services/route_optimizer.py`
  - [ ] `create_distance_matrix()`
  - [ ] `optimize_route(warehouse, destinations)`
  - [ ] Handle edge cases (1 destination, all same location)

- [ ] **1.4.4** Create API endpoint - 1h
  - [ ] `POST /api/ai/optimize-route`
  - [ ] Request validation
  - [ ] Response formatting

- [ ] **1.4.5** Test with sample data - 2h
  - [ ] Test 2 destinations
  - [ ] Test 5 destinations
  - [ ] Test 10 destinations
  - [ ] Benchmark performance (<1s for 10 destinations)

**Deliverable:** Route optimization working ✅

---

### Task 1.5: AI Demand Forecasting (2-3 hours)

**Owner:** Ronal  
**Priority:** MEDIUM

- [ ] **1.5.1** Implement forecast logic - 1h
  - [ ] Add to `app/services/ai_service.py`
  - [ ] `forecast_demand(type, people, days)`
  - [ ] Disaster-specific multipliers

- [ ] **1.5.2** Create API endpoint - 30min
  - [ ] `POST /api/ai/forecast-demand`

- [ ] **1.5.3** Test calculations - 1h
  - [ ] Test all disaster types
  - [ ] Validate results manually

**Deliverable:** Demand forecasting working ✅

---

## 🔒 PHASE 2: PRODUCTION PATTERNS (Week 2-3)

### Estimated: 25-30 hours

### Task 2.1: Database Schema Updates (3-4 hours)

**Owner:** Ronal  
**Priority:** HIGH

- [ ] **2.1.1** Create Alembic migration - 1h
  - [ ] Add `client_request_id` to deliveries
  - [ ] Add `request_hash` to deliveries
  - [ ] Add `items_sent` to delivery_stops
  - [ ] Add `items_received` to delivery_stops
  - [ ] Add unique constraint (created_by, client_request_id)

- [ ] **2.1.2** Create audit_logs table - 1h
  ```sql
  CREATE TABLE audit_logs (...)
  ```

- [ ] **2.1.3** Create stock_movements table - 1h
  ```sql
  CREATE TABLE stock_movements (...)
  ```

- [ ] **2.1.4** Run migration - 10min
  ```bash
  alembic upgrade head
  ```

- [ ] **2.1.5** Verify tables created - 20min

**Deliverable:** 2 new tables, 4 new columns ✅

---

### Task 2.2: Concurrency Handling (4-5 hours)

**Owner:** Fikrul  
**Priority:** HIGH

- [ ] **2.2.1** Configure isolation level - 30min
  ```python
  engine = create_engine(url, isolation_level="READ COMMITTED")
  ```

- [ ] **2.2.2** Add locking to delivery creation - 2h
  - [ ] Lock warehouse with `.with_for_update()`
  - [ ] Implement locking order (sorted IDs)
  - [ ] Test with concurrent requests

- [ ] **2.2.3** Add locking to stock updates - 1h
  - [ ] Lock warehouse rows
  - [ ] Lock delivery rows

- [ ] **2.2.4** Document locking strategy - 30min
  - [ ] Add comments in code
  - [ ] Update README

- [ ] **2.2.5** Test concurrency - 2h
  - [ ] Simulate 10 concurrent users
  - [ ] Verify no negative stock
  - [ ] Verify no double allocation

**Deliverable:** Race condition free ✅

---

### Task 2.3: Idempotency Implementation (5-6 hours)

**Owner:** Fikrul  
**Priority:** HIGH

- [ ] **2.3.1** Create hash calculation utility - 1h
  ```python
  def calculate_request_hash(data: dict) -> str:
      canonical = json.dumps(data, sort_keys=True)
      return hashlib.sha256(canonical.encode()).hexdigest()
  ```

- [ ] **2.3.2** Update delivery service - 2h
  - [ ] Add idempotency check in `create_delivery()`
  - [ ] Handle duplicate detection
  - [ ] Return existing record or 409 Conflict

- [ ] **2.3.3** Update delivery router - 1h
  - [ ] Extract `X-Idempotency-Key` from headers
  - [ ] Pass to service layer

- [ ] **2.3.4** Add to other critical endpoints - 1h
  - [ ] `POST /api/disasters/`
  - [ ] `POST /api/deliveries/{id}/start`
  - [ ] `POST /api/deliveries/stops/{id}/complete`

- [ ] **2.3.5** Test idempotency - 1h
  - [ ] Test retry with same key (should return existing)
  - [ ] Test same key different data (should return 409)
  - [ ] Test different keys (should create new)

**Deliverable:** Idempotent critical endpoints ✅

---

### Task 2.4: Audit Trail (5-6 hours)

**Owner:** Ronal  
**Priority:** MEDIUM

- [ ] **2.4.1** Create audit log models - 30min
  - [ ] `AuditLog` model in `app/models/audit.py`
  - [ ] `StockMovement` model

- [ ] **2.4.2** Create logging utility - 2h
  ```python
  def log_audit(db, user, action, table, record_id, old, new, request)
  def log_stock_movement(db, warehouse, item, type, qty, ref)
  ```

- [ ] **2.4.3** Add logging to services - 2h
  - [ ] User role changes
  - [ ] Delivery status changes
  - [ ] Disaster verification
  - [ ] Stock movements

- [ ] **2.4.4** Create audit query endpoints (optional) - 1h
  - [ ] `GET /api/audit/logs` (admin only)
  - [ ] `GET /api/audit/stock-movements` (admin only)

- [ ] **2.4.5** Test logging - 1h
  - [ ] Verify logs created
  - [ ] Query recent logs
  - [ ] Check data completeness

**Deliverable:** Audit trail working ✅

---

### Task 2.5: State Machine Validation (3-4 hours)

**Owner:** Fikrul  
**Priority:** MEDIUM

- [ ] **2.5.1** Define transition rules - 1h
  ```python
  DELIVERY_TRANSITIONS = {
      'pending': ['in_transit', 'cancelled'],
      'in_transit': ['delivered', 'cancelled'],
      ...
  }
  ```

- [ ] **2.5.2** Create validation function - 1h
  ```python
  def validate_status_transition(current, new, allowed_map):
      if new not in allowed_map[current]:
          raise HTTPException(409, ...)
  ```

- [ ] **2.5.3** Add to delivery service - 1h
  - [ ] Validate in `start_delivery()`
  - [ ] Validate in `complete_delivery()`
  - [ ] Return 409 on invalid transition

- [ ] **2.5.4** Test all transitions - 1h
  - [ ] Test valid transitions (should succeed)
  - [ ] Test invalid transitions (should return 409)

**Deliverable:** State validation enforced ✅

---

### Task 2.6: Partial Delivery Tracking (4-5 hours)

**Owner:** Fikrul  
**Priority:** MEDIUM

- [ ] **2.6.1** Update stop completion logic - 2h
  - [ ] Accept `items_received` in request
  - [ ] Store in `delivery_stops.items_received`
  - [ ] Calculate discrepancy

- [ ] **2.6.2** Create discrepancy calculation - 1h
  ```python
  def calculate_discrepancy(items_sent, items_received):
      # Compare and return differences
  ```

- [ ] **2.6.3** Auto-update stop status - 1h
  - [ ] `delivered_full` if all received
  - [ ] `delivered_partial` if some missing

- [ ] **2.6.4** Log discrepancies - 1h
  - [ ] Log to stock_movements as 'discrepancy'

- [ ] **2.6.5** Test partial delivery - 1h
  - [ ] Send 100kg, receive 95kg
  - [ ] Verify discrepancy logged
  - [ ] Verify status updated

**Deliverable:** Partial delivery tracked ✅

---

## 🔐 PHASE 3: SECURITY & POLISH (Week 4)

### Estimated: 15-20 hours

### Task 3.1: Rate Limiting (3-4 hours)

**Owner:** Ronal  
**Priority:** MEDIUM

- [ ] **3.1.1** Install slowapi - 10min
  ```bash
  pip install slowapi
  ```

- [ ] **3.1.2** Configure rate limiter - 1h
  ```python
  from slowapi import Limiter
  limiter = Limiter(key_func=get_remote_address)
  app.state.limiter = limiter
  ```

- [ ] **3.1.3** Add limits to endpoints - 1h
  - [ ] Auth: 5/minute for login
  - [ ] Others: 100/minute per user

- [ ] **3.1.4** Test rate limiting - 1h
  - [ ] Exceed limit
  - [ ] Verify 429 response
  - [ ] Check Retry-After header

**Deliverable:** Rate limiting active ✅

---

### Task 3.2: Enhanced Error Handling (2-3 hours)

**Owner:** Fikrul  
**Priority:** LOW

- [ ] **3.2.1** Create error response formatter - 1h
  ```python
  def format_error_response(status, message, **kwargs):
      return {
          "detail": message,
          "error_code": kwargs.get("error_code"),
          "field": kwargs.get("field"),
          ...
      }
  ```

- [ ] **3.2.2** Add 409 Conflict responses - 1h
  - [ ] Invalid state transitions
  - [ ] Idempotency key reused
  - [ ] Already verified/completed

- [ ] **3.2.3** Add 503 Service Unavailable (optional) - 30min
  - [ ] External service failures (if any)

**Deliverable:** Better error responses ✅

---

### Task 3.3: Input Validation Enhancement (2-3 hours)

**Owner:** Fikrul  
**Priority:** LOW

- [ ] **3.3.1** Add custom validators to schemas - 1h
  - [ ] Email format
  - [ ] Phone format (regex)
  - [ ] Password strength
  - [ ] Name (no special chars)

- [ ] **3.3.2** Add sanitization utility - 1h
  ```python
  def sanitize_text(text: str) -> str:
      # Remove HTML, escape entities
  ```

- [ ] **3.3.3** Apply to all text inputs - 30min

**Deliverable:** Stronger validation ✅

---

### Task 3.4: Security Headers (1-2 hours)

**Owner:** Ronal  
**Priority:** MEDIUM

- [ ] **3.4.1** Add security middleware - 30min
  ```python
  @app.middleware("http")
  async def add_security_headers(request, call_next):
      response = await call_next(request)
      response.headers["X-Content-Type-Options"] = "nosniff"
      ...
  ```

- [ ] **3.4.2** Configure CORS properly - 30min
  - [ ] Whitelist specific origins
  - [ ] Remove wildcard in production

- [ ] **3.4.3** Add HTTPS redirect (production) - 30min

**Deliverable:** Security headers configured ✅

---

## 🧪 PHASE 4: TESTING (Week 5-6)

### Estimated: 20-25 hours

### Task 4.1: Unit Tests (10-12 hours)

**Owner:** All team  
**Priority:** HIGH

- [ ] **4.1.1** Setup pytest - 30min
  ```bash
  pip install pytest pytest-asyncio pytest-cov
  ```

- [ ] **4.1.2** Write service tests - 8h
  - [ ] `test_auth_service.py` (2h)
  - [ ] `test_disaster_service.py` (2h)
  - [ ] `test_delivery_service.py` (2h)
  - [ ] `test_user_service.py` (1h)
  - [ ] `test_ai_service.py` (1h)

- [ ] **4.1.3** Write model tests - 2h
  - [ ] Test relationships
  - [ ] Test constraints

- [ ] **4.1.4** Run tests with coverage - 30min
  ```bash
  pytest --cov=app --cov-report=html
  ```

**Target:** 80% coverage ✅

---

### Task 4.2: Integration Tests (6-8 hours)

**Owner:** All team  
**Priority:** MEDIUM

- [ ] **4.2.1** Write API tests - 5h
  - [ ] Test full delivery lifecycle
  - [ ] Test disaster reporting flow
  - [ ] Test user management flow

- [ ] **4.2.2** Test concurrency - 2h
  - [ ] Simulate 10 concurrent requests
  - [ ] Verify data consistency

- [ ] **4.2.3** Test idempotency - 1h
  - [ ] Test retry scenarios

**Deliverable:** Integration tests passing ✅

---

### Task 4.3: Performance Tests (4-5 hours)

**Owner:** Ronal  
**Priority:** LOW

- [ ] **4.3.1** Install locust - 10min
  ```bash
  pip install locust
  ```

- [ ] **4.3.2** Write load test scenarios - 2h
  ```python
  # Load test for 100 concurrent users
  ```

- [ ] **4.3.3** Run performance tests - 1h
  - [ ] 100 req/s for 5 minutes
  - [ ] Monitor response times

- [ ] **4.3.4** Optimize slow endpoints - 1h
  - [ ] Add indexes
  - [ ] Optimize queries

**Target:** <200ms p95 response time ✅

---

## 🚀 PHASE 5: DEPLOYMENT (Week 7)

### Estimated: 10-15 hours

### Task 5.1: Environment Setup (2-3 hours)

**Owner:** Ronal  
**Priority:** HIGH

- [ ] **5.1.1** Choose hosting platform - 30min
  - [ ] Options: Railway, Render, Heroku, AWS
  - [ ] Decision: Railway (recommended)

- [ ] **5.1.2** Setup production database - 1h
  - [ ] PostgreSQL instance
  - [ ] Configure connection

- [ ] **5.1.3** Configure environment variables - 1h
  - [ ] SECRET_KEY (generate new!)
  - [ ] DATABASE_URL
  - [ ] ALLOWED_ORIGINS
  - [ ] Debug=False

**Deliverable:** Production environment ready ✅

---

### Task 5.2: Database Migration (1-2 hours)

**Owner:** Ronal  
**Priority:** HIGH

- [ ] **5.2.1** Backup local database - 10min

- [ ] **5.2.2** Run migrations on production - 30min
  ```bash
  alembic upgrade head
  ```

- [ ] **5.2.3** Seed initial data - 30min
  - [ ] Create admin user
  - [ ] Create system configs

- [ ] **5.2.4** Verify data - 30min

**Deliverable:** Production database ready ✅

---

### Task 5.3: Deployment (2-3 hours)

**Owner:** Ronal  
**Priority:** HIGH

- [ ] **5.3.1** Create deployment config - 1h
  ```yaml
  # railway.toml or Dockerfile
  ```

- [ ] **5.3.2** Deploy backend - 1h
  ```bash
  git push railway main
  ```

- [ ] **5.3.3** Verify deployment - 30min
  - [ ] Test endpoints
  - [ ] Check logs

- [ ] **5.3.4** Configure custom domain (optional) - 30min

**Deliverable:** Backend live! ✅

---

### Task 5.4: Monitoring Setup (2-3 hours)

**Owner:** Ronal  
**Priority:** MEDIUM

- [ ] **5.4.1** Setup Sentry for error tracking - 1h
  ```bash
  pip install sentry-sdk
  ```

- [ ] **5.4.2** Setup logging - 1h
  ```python
  import logging
  logging.basicConfig(...)
  ```

- [ ] **5.4.3** Setup uptime monitoring - 30min
  - [ ] UptimeRobot or similar

**Deliverable:** Monitoring active ✅

---

### Task 5.5: Documentation (3-4 hours)

**Owner:** All team  
**Priority:** MEDIUM

- [ ] **5.5.1** Generate API docs - 1h
  - [ ] Swagger/OpenAPI (auto-generated)
  - [ ] Postman collection export

- [ ] **5.5.2** Write deployment docs - 1h
  - [ ] README.md
  - [ ] DEPLOYMENT.md

- [ ] **5.5.3** Create video demo - 1h
  - [ ] Show all features
  - [ ] 5-10 minutes

- [ ] **5.5.4** Write final report - 1h
  - [ ] Technical summary
  - [ ] Challenges & solutions
  - [ ] Future improvements

**Deliverable:** Complete documentation ✅

---

## 📊 WEEKLY BREAKDOWN

### Week 1: Finish Core
- Users (5 endpoints)
- Notifications (3 endpoints)
- Config (2 endpoints)
- AI Route (1 endpoint)
- AI Forecast (1 endpoint)

**Result:** 43/43 endpoints (100%) ✅

---

### Week 2-3: Production Patterns
- Database updates (2 tables)
- Concurrency handling
- Idempotency
- Audit trail
- State validation
- Partial delivery

**Result:** Production-ready backend ✅

---

### Week 4: Security & Polish
- Rate limiting
- Enhanced errors
- Input validation
- Security headers

**Result:** Secure & polished ✅

---

### Week 5-6: Testing
- Unit tests (80% coverage)
- Integration tests
- Performance tests

**Result:** Fully tested ✅

---

### Week 7: Deployment
- Environment setup
- Database migration
- Deployment
- Monitoring
- Documentation

**Result:** Live in production! ✅

---

## 🎯 SUCCESS CRITERIA

### Minimum (MVP):
- ✅ 43/43 endpoints working
- ✅ All database tables
- ✅ Basic authentication
- ✅ AI features working

**Score: 85/100**

---

### Production-Ready:
- ✅ All MVP features
- ✅ Concurrency handling
- ✅ Idempotency
- ✅ Audit trail
- ✅ 70% test coverage

**Score: 93/100**

---

### Excellent:
- ✅ All Production-Ready features
- ✅ 80%+ test coverage
- ✅ Live deployment
- ✅ Monitoring active
- ✅ Complete documentation

**Score: 95/100**

---

**Next Document:** [08_PRD_V2_CODE_EXAMPLES.md](08_PRD_V2_CODE_EXAMPLES.md) 🚀

---

**Version:** 2.0  
**Last Updated:** 29 Desember 2026  
**Status:** ✅ READY FOR EXECUTION
