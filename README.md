# 🚀 Logistik Bencana AI - Disaster Logistics Management System

> **Version:** 2.0  
> **Status:** 🟡 Backend 86% Complete | Frontend 0% | AI 33%  
> **Tech Stack:** Python FastAPI + Expo React Native + MySQL/SQLite

---

## 🎯 PROJECT OVERVIEW

Sistem manajemen logistik bencana berbasis AI untuk:

- 📍 Pelaporan & tracking bencana real-time
- 🚚 Manajemen pengiriman bantuan multi-stop
- 🤖 AI Priority Scoring & Route Optimization
- 📊 Dashboard monitoring & analytics
- 📱 Mobile app untuk 4 roles (Reporter, Driver, Coordinator, Admin)

**University Project:** Mobile Programming 2, Semester 7

---

## 📚 DOCUMENTATION

### 📖 For Stakeholders (Non-Technical)

Perfect untuk presentasi dosen, demo stakeholder, dan defense skripsi:

1. **[System Explanation](SYSTEM_EXPLANATION.md)** (60 halaman)
   - Story-based explanation untuk non-technical audience
   - Covering semua fitur dari user perspective
   - Use cases & benefits
   - Target: Dosen, stakeholder, presentation

2. **[System Workflow](SYSTEM_WORKFLOW.md)** (100+ halaman)
   - 15 workflow lengkap dengan **ASCII flowcharts**
   - End-to-end process dari disaster report sampai completion
   - Mobile UI mockups, Admin dashboard views
   - Code implementation examples (Python, JavaScript)
   - Error handling & recovery strategies
   - Security architecture (6 layers)
   - Target: Visual presentation, understanding system flow

**Total Stakeholder Docs: 160+ halaman**

---

### 🎨 For Designers & Frontend Team

3. **[UI/UX Design System v2.0](UI_UX_DESIGN_SYSTEM.md)** (Updated 30 Des 2024)
   - Complete design guidelines untuk prevent "AI slop"
   - Color palette, typography, component library
   - 11 screen layouts dengan ASCII mockups
   - React Native Paper implementation
   - Accessibility guidelines (WCAG AA)
   - Dark mode support
   - Testing checklist
   - Target: Frontend developers, UI/UX implementation

4. **[Frontend Implementation Guide](FRONTEND_IMPLEMENTATION_GUIDE.md)** ⭐ **NEW!** (30 Des 2024)
   - **50 tasks step-by-step** untuk Terik (Frontend Developer)
   - Beginner-friendly dengan detail code examples
   - 6 Phases: Setup → Auth → Core → Reporting → Delivery → Deploy
   - Time estimate: 48 hours (6 weeks × 8 hours/week)
   - Progress tracker included
   - Copy-paste ready code
   - Troubleshooting guide
   - Target: Frontend developer implementation dari 0 sampai production

**Total Design & Frontend Docs: 90+ halaman**

---

### ⭐ **[PRD v2.0 - Production-Ready Specification](./PRD_v2/)**

**Complete technical documentation (300+ pages):**

1. 📘 [Overview & Strategy](./PRD_v2/01_PRD_V2_OVERVIEW.md) - Executive summary, comparison, timeline
2. 📊 [Database Schema](./PRD_v2/02_PRD_V2_DATABASE_SCHEMA.md) - 13 tables, SQL DDL, migrations
3. 🌐 [API Specification](./PRD_v2/03_PRD_V2_API_SPECIFICATION.md) - 43 endpoints, request/response
4. 🧠 [Business Logic](./PRD_v2/04_PRD_V2_BUSINESS_LOGIC.md) - Concurrency, idempotency, state machines
5. 🔐 [Security Patterns](./PRD_v2/05_PRD_V2_SECURITY_PATTERNS.md) - Auth, RBAC, rate limiting
6. 🤖 [AI Features](./PRD_v2/06_PRD_V2_AI_FEATURES.md) - Priority, route, forecast algorithms
7. ✅ [Implementation Checklist](./PRD_v2/07_PRD_V2_IMPLEMENTATION_CHECKLIST.md) - Week-by-week tasks
8. 💻 [Code Examples](./PRD_v2/08_PRD_V2_CODE_EXAMPLES.md) - Copy-paste ready code
9. 🧪 [Testing Guide](./PRD_v2/09_PRD_V2_TESTING_GUIDE.md) - Unit, integration, performance tests
10. 🚀 [Deployment Guide](./PRD_v2/10_PRD_V2_DEPLOYMENT_GUIDE.md) - Railway deployment step-by-step

**Start Here:**

- **For Stakeholders/Presentation:** Read `SYSTEM_EXPLANATION.md` and `SYSTEM_WORKFLOW.md` first! 📖
- **For Frontend Development:** Read `UI_UX_DESIGN_SYSTEM.md` first! 🎨
- **For Backend Development:** Read `PRD_v2/01_PRD_V2_OVERVIEW.md` first! 💻

**📊 Total Documentation: 500+ pages production-grade**

---

## 🏗️ PROJECT STRUCTURE

```
Tamobile/
├── PRD_v2/                      # 📚 Complete documentation (10 docs)
│   ├── 01_PRD_V2_OVERVIEW.md
│   ├── 02_PRD_V2_DATABASE_SCHEMA.md
│   ├── ...
│   └── 10_PRD_V2_DEPLOYMENT_GUIDE.md
│
├── backend/                     # 🐍 Python FastAPI (86% complete)
│   ├── app/
│   │   ├── main.py             # FastAPI app
│   │   ├── config.py           # Settings
│   │   ├── database.py         # SQLAlchemy
│   │   ├── dependencies.py     # JWT auth
│   │   ├── models/             # 9/11 tables (82%)
│   │   ├── schemas/            # Pydantic validation
│   │   ├── routers/            # 37/43 endpoints (86%)
│   │   └── services/           # Business logic
│   ├── alembic/                # Database migrations
│   ├── tests/                  # Pytest tests
│   ├── requirements.txt
│   └── README.md
│
├── frontend/                    # 📱 Expo React Native (0% - planned)
│   └── (to be implemented)
│
├── .kiro/                       # Kiro AI configuration
│   └── steering/
│
└── README.md                    # This file
```

---

## 📊 PROGRESS STATUS

### Backend (86% Complete) ✅

**Working Endpoints (37/43):**

- ✅ Auth (4/4) - Register, Login, Logout, Get Me
- ✅ Disasters (13/13) - Full CRUD + Priority Scoring
- ✅ Warehouses (5/5) - Full CRUD
- ✅ Deliveries (15/15) - Full lifecycle + GPS tracking
- ⏳ Users (0/5) - Management endpoints
- ⏳ Notifications (0/3) - Push notifications
- ⏳ Config (0/2) - System configuration

**Database Tables (9/11 implemented):**

- ✅ users, disasters, disaster_assessments, disaster_photos
- ✅ warehouses, deliveries, delivery_stops, delivery_photos, gps_tracks
- ⏳ notifications, system_configs

**AI Features (1/3):**

- ✅ Priority Scoring (tested: 82.6/100)
- ⏳ Route Optimization (OR-Tools)
- ⏳ Demand Forecasting

---

## 🚀 QUICK START

### Prerequisites

- Python 3.11+
- Node.js 18+ (for frontend)
- MySQL 8.0 / PostgreSQL 14+ / SQLite 3

### Backend Setup

```bash
# 1. Clone repository
git clone <repo-url>
cd Tamobile/backend

# 2. Create virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Configure environment
cp .env.example .env
# Edit .env with your settings

# 5. Run migrations
alembic upgrade head

# 6. Start server
uvicorn app.main:app --reload

# 7. Open API docs
# http://localhost:8000/docs
```

### Test API

```bash
# Register user
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test User",
    "email": "test@example.com",
    "password": "TestPass123!",
    "role": "coordinator"
  }'

# Login
curl -X POST http://localhost:8000/api/auth/login \
  -d "username=test@example.com&password=TestPass123!"

# Get disasters (use token from login)
curl http://localhost:8000/api/disasters/ \
  -H "Authorization: Bearer <your-token>"
```

---

## 🎯 IMPLEMENTATION ROADMAP

### Phase 1: Finish Core (Week 1) - Current

- [ ] Users Management (5 endpoints)
- [ ] Notifications (3 endpoints)
- [ ] System Config (2 endpoints)
- [ ] AI Route Optimization
- [ ] AI Demand Forecasting

**Result:** 43/43 endpoints (100%) ✅

---

### Phase 2: Production Patterns (Week 2-3)

- [ ] Concurrency handling (database locking)
- [ ] Idempotency (duplicate prevention)
- [ ] Audit trail (change tracking)
- [ ] State machine validation
- [ ] Partial delivery tracking

**Result:** Production-grade backend (93/100) ✅

---

### Phase 3: Security & Polish (Week 4)

- [ ] Rate limiting
- [ ] Enhanced error handling
- [ ] Input validation
- [ ] Security headers

**Result:** Secure & polished (95/100) ✅

---

### Phase 4: Testing (Week 5-6)

- [ ] Unit tests (80% coverage)
- [ ] Integration tests
- [ ] Concurrency tests
- [ ] Performance tests

**Result:** Fully tested ✅

---

### Phase 5: Deployment (Week 7)

- [ ] Deploy to Railway.app
- [ ] Setup monitoring (Sentry)
- [ ] Configure custom domain
- [ ] Documentation & demo

**Result:** Live in production! 🎉

---

## 🤖 AI FEATURES

### 1. Priority Scoring (✅ Working)

**Formula:** `Priority = (Severity×40%) + (Impact×30%) + (Urgency×30%)`

**Example:**

- Gempa Cianjur M 5.6
- Severity: Berat (75)
- Impact: 500 people (26)
- Urgency: 12 hours (100)
- **Priority Score: 82.6/100** (High Priority)

### 2. Route Optimization (⏳ Planned)

**Algorithm:** Google OR-Tools Vehicle Routing Problem (VRP)

**Features:**

- Optimize multi-stop delivery routes
- Minimize total distance
- Respect time windows
- Handle vehicle capacity

### 3. Demand Forecasting (⏳ Planned)

**Approach:** Rule-based estimation

**Formula:** `Need = People × Daily_Rate × Duration × Disaster_Multiplier`

---

## 🔐 SECURITY

- ✅ JWT authentication (30-day expiration)
- ✅ Bcrypt password hashing
- ✅ Role-based access control (RBAC)
- ✅ Input validation (Pydantic)
- ✅ SQL injection prevention (ORM)
- ⏳ Rate limiting (planned)
- ⏳ HTTPS enforcement (production)

---

## 🧪 TESTING

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app --cov-report=html

# Run specific test
pytest tests/test_auth.py -v

# Run integration tests
pytest tests/test_deliveries.py -v
```

**Target:** 80% code coverage

---

## 📱 MOBILE APP (Planned)

### Tech Stack

- Expo SDK 51
- React Native
- TypeScript
- React Navigation
- Zustand (state management)
- Axios (API calls)

### Features

- 📍 Report disasters with GPS
- 🚚 Track deliveries real-time
- 📊 View analytics dashboard
- 📸 Upload proof photos
- 🔔 Push notifications

---

## 👥 TEAM

**Team Lead:** Ronal (AI + Backend Architect)  
**Backend Developer:** Fikrul  
**Frontend Developer:** Terik

---

## 📞 API DOCUMENTATION

**Local:** http://localhost:8000/docs  
**Production:** (TBD after deployment)

**Interactive API Docs:**

- Swagger UI: `/docs`
- ReDoc: `/redoc`
- OpenAPI JSON: `/openapi.json`

---

## 🏆 PROJECT GOALS

### Minimum (MVP) - 85/100

- ✅ All 43 endpoints working
- ✅ 11 database tables
- ✅ Basic authentication
- ✅ AI features working

### Production-Ready - 93/100

- ✅ All MVP features
- ✅ Concurrency handling
- ✅ Idempotency
- ✅ Audit trail
- ✅ 70% test coverage

### Excellent - 95/100

- ✅ All Production-Ready features
- ✅ 80%+ test coverage
- ✅ Live deployment
- ✅ Monitoring active
- ✅ Complete documentation

**Current Status:** Working towards 95/100! 🎯

---

## 🤝 CONTRIBUTING

### Development Workflow

1. **Create feature branch**

   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make changes & test**

   ```bash
   pytest
   ```

3. **Commit with clear message**

   ```bash
   git commit -m "feat: add user management endpoints"
   ```

4. **Push & create PR**
   ```bash
   git push origin feature/your-feature-name
   ```

### Commit Message Convention

- `feat:` New feature
- `fix:` Bug fix
- `docs:` Documentation
- `test:` Tests
- `refactor:` Code refactoring
- `chore:` Maintenance

---

## 📄 LICENSE

University Project - Mobile Programming 2, Semester 7

---

## 🎓 ACKNOWLEDGMENTS

- **FastAPI** - Modern Python web framework
- **SQLAlchemy** - Python SQL toolkit
- **Google OR-Tools** - Route optimization
- **Expo** - React Native framework
- **Railway** - Deployment platform

---

## 📧 CONTACT

**Questions?** Create an issue in the repository or contact team lead.

---

**Last Updated:** 29 Desember 2026  
**Version:** 2.0  
**Status:** 🟡 Active Development (86% Backend Complete)

---

🚀 **Let's build an amazing disaster logistics system!** 🚀
