# 🚀 BACKEND SETUP GUIDE - Python FastAPI

> **Status:** ✅ Backend structure READY!
> **Tech Stack:** Python 3.10+ + FastAPI + SQLAlchemy
> **For:** Fikrul & Ronal

---

## ✅ APA YANG SUDAH DIBUAT?

Backend Python FastAPI sudah **FULLY SETUP** dan siap digunakan!

### **Struktur Folder:**
```
backend/
├── app/
│   ├── main.py              ✅ FastAPI app entry point
│   ├── config.py            ✅ Settings & env vars
│   ├── database.py          ✅ Database connection
│   ├── dependencies.py      ✅ Auth dependencies
│   │
│   ├── models/
│   │   ├── base.py          ✅ Base model
│   │   └── user.py          ✅ User model (complete!)
│   │
│   ├── schemas/
│   │   └── user.py          ✅ User validation schemas
│   │
│   ├── routers/
│   │   └── auth.py          ✅ Auth endpoints (4 endpoints ready!)
│   │
│   ├── services/
│   │   └── auth_service.py  ✅ JWT & password hashing
│   │
│   ├── ai/                  ✅ Folder untuk AI algorithms
│   └── utils/               ✅ Utilities
│
├── tests/
│   └── test_auth.py         ✅ Auth tests
│
├── requirements.txt         ✅ Dependencies
├── .env.example            ✅ Environment template
├── .gitignore              ✅ Git ignore rules
└── README.md               ✅ Documentation
```

### **API Endpoints yang Sudah Jalan:**
1. ✅ `POST /api/auth/register` - Register user
2. ✅ `POST /api/auth/login` - Login & get JWT token
3. ✅ `POST /api/auth/logout` - Logout
4. ✅ `GET /api/auth/me` - Get current user info

---

## 🚀 CARA MENJALANKAN (Week 1 Day 2-3)

### **Step 1: Install Python 3.10+**

Check Python version:
```bash
python --version
```

Jika belum ada atau versi < 3.10, download dari: https://www.python.org/downloads/

### **Step 2: Create Virtual Environment**

```bash
# Masuk ke folder backend
cd backend

# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate
```

You should see `(venv)` di terminal prompt.

### **Step 3: Install Dependencies**

```bash
# Install semua dependencies dari requirements.txt
pip install -r requirements.txt
```

Tunggu proses install (5-10 menit tergantung internet).

### **Step 4: Setup Environment Variables**

```bash
# Copy .env.example ke .env
copy .env.example .env  # Windows
cp .env.example .env    # Linux/Mac
```

Edit `.env` file (optional untuk development, default sudah OK):
```
DATABASE_URL=sqlite:///./disaster_logistics.db
SECRET_KEY=your-secret-key-change-this
DEBUG=True
```

### **Step 5: Run Development Server**

```bash
# Method 1: Using uvicorn (recommended)
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Method 2: Using python
python -m app.main

# Method 3: Direct run
python app/main.py
```

Jika berhasil, akan muncul:
```
INFO:     Uvicorn running on http://0.0.0.0:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
INFO:     Started server process
INFO:     Waiting for application startup.
INFO:     Application startup complete.
```

### **Step 6: Test API**

Buka browser:
- **API Docs (Swagger):** http://localhost:8000/docs
- **API Docs (ReDoc):** http://localhost:8000/redoc
- **Health Check:** http://localhost:8000/health

---

## 🧪 TEST ENDPOINTS

### **1. Register User**

**Swagger UI:**
1. Buka http://localhost:8000/docs
2. Expand `POST /api/auth/register`
3. Click "Try it out"
4. Fill in:
   ```json
   {
     "name": "Fikrul Test",
     "email": "fikrul@example.com",
     "password": "password123",
     "role": "coordinator"
   }
   ```
5. Click "Execute"
6. Response 201 = SUCCESS!

**Curl:**
```bash
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Fikrul Test",
    "email": "fikrul@example.com",
    "password": "password123",
    "role": "coordinator"
  }'
```

### **2. Login**

**Swagger UI:**
1. Expand `POST /api/auth/login`
2. Click "Try it out"
3. Fill in:
   - username: `fikrul@example.com`
   - password: `password123`
4. Click "Execute"
5. Copy `access_token` dari response

**Curl:**
```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=fikrul@example.com&password=password123"
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### **3. Get Current User (with token)**

**Swagger UI:**
1. Click "Authorize" button (top right)
2. Paste token ke field `Value`
3. Click "Authorize"
4. Expand `GET /api/auth/me`
5. Click "Try it out" → "Execute"

**Curl:**
```bash
curl -X GET "http://localhost:8000/api/auth/me" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

---

## 📂 DATABASE

### **SQLite (Default for Development)**

Database file: `disaster_logistics.db` (akan auto-create saat first run)

Location: `backend/disaster_logistics.db`

**View database:**
- Download DB Browser for SQLite: https://sqlitebrowser.org/
- Open `disaster_logistics.db` file
- See tables: `users` (dan table lainnya nanti)

### **MySQL (For Production)**

Edit `.env`:
```
DATABASE_URL=mysql+pymysql://user:password@localhost:3306/disaster_logistics
```

Install MySQL driver:
```bash
pip install pymysql
```

---

## 🎯 NEXT STEPS (Week 1-2)

### **Fikrul:**

**Week 1 (Day 3-7):**
- [x] Setup backend structure ✅ (DONE!)
- [ ] Understand project structure (1 hari)
- [ ] Learn FastAPI basics dari official tutorial (1 hari)
- [ ] Run & test auth endpoints (1 hari)
- [ ] Modify auth endpoints jika perlu (optional)

**Week 2:**
- [ ] Create User CRUD endpoints (`/api/users`)
- [ ] Learn SQLAlchemy queries
- [ ] Test dengan Swagger UI

### **Ronal:**

**Week 1 (Day 2-7):**
- [x] Setup backend structure ✅ (DONE!)
- [ ] Help Fikrul understand structure
- [ ] Create Disaster model (`app/models/disaster.py`)
- [ ] Create Disaster schema (`app/schemas/disaster.py`)
- [ ] Start AI Priority Scorer (`app/ai/priority_scorer.py`)

**Week 2:**
- [ ] Implement Priority Scoring algorithm
- [ ] Create AI router (`app/routers/ai.py`)
- [ ] Test priority calculation
- [ ] Integrate dengan Disaster endpoints

---

## 📚 LEARNING RESOURCES

### **For Fikrul (FastAPI Basics):**

**Day 1: FastAPI Tutorial**
- Official tutorial: https://fastapi.tiangolo.com/tutorial/
- Focus pada:
  - Path operations (`@app.get`, `@app.post`)
  - Request body (Pydantic models)
  - Response models
  - Dependencies (`Depends`)

**Day 2: SQLAlchemy**
- Tutorial: https://docs.sqlalchemy.org/en/20/tutorial/
- Focus pada:
  - Defining models
  - Querying (`.filter()`, `.all()`, `.first()`)
  - Relationships

**Practice:**
```python
# Simple query examples
from app.database import SessionLocal
from app.models.user import User

db = SessionLocal()

# Get all users
users = db.query(User).all()

# Filter by email
user = db.query(User).filter(User.email == "test@example.com").first()

# Create user
new_user = User(name="Test", email="test@example.com", password="hashed")
db.add(new_user)
db.commit()
```

### **For Ronal (Advanced FastAPI + AI):**

**FastAPI Advanced:**
- Background tasks
- WebSockets (for real-time GPS)
- File uploads

**OR-Tools VRP:**
- Official guide: https://developers.google.com/optimization/routing
- Vehicle Routing Problem examples
- Constraint solver

---

## ⚠️ TROUBLESHOOTING

### **Problem: `uvicorn` command not found**

**Solution:**
```bash
# Make sure venv is activated
venv\Scripts\activate  # Windows

# Then install again
pip install uvicorn[standard]
```

### **Problem: Import error `app.xxx`**

**Solution:**
```bash
# Make sure you're in backend/ folder
cd backend

# Run from backend/ folder (not from app/)
uvicorn app.main:app --reload
```

### **Problem: Database error**

**Solution:**
```bash
# Delete database and recreate
rm disaster_logistics.db  # Linux/Mac
del disaster_logistics.db  # Windows

# Run app again (will auto-create)
uvicorn app.main:app --reload
```

### **Problem: Port 8000 already in use**

**Solution:**
```bash
# Use different port
uvicorn app.main:app --reload --port 8001
```

---

## ✅ CHECKLIST SETUP

Pastikan semua ini DONE sebelum mulai coding:

**Environment:**
- [ ] Python 3.10+ installed
- [ ] Virtual environment created & activated
- [ ] All dependencies installed (`pip install -r requirements.txt`)
- [ ] `.env` file created

**Testing:**
- [ ] Server bisa jalan (`uvicorn app.main:app --reload`)
- [ ] Swagger UI bisa dibuka (http://localhost:8000/docs)
- [ ] Register user berhasil
- [ ] Login berhasil & dapat token
- [ ] `/api/auth/me` dengan token berhasil

**Understanding:**
- [ ] Understand folder structure
- [ ] Understand FastAPI basics (router, schema, model)
- [ ] Understand SQLAlchemy model
- [ ] Know how to add new endpoint

---

## 🎉 DONE!

**Backend Python FastAPI sudah READY!** ✅

**4 Auth endpoints sudah jalan!** ✅

**Fikrul bisa langsung mulai learn & develop!** ✅

**Next:** Week 2 - Add more endpoints (Users, Disasters, etc)

---

**Status:** 🟢 READY TO DEVELOP  
**Setup By:** Ronal (automated setup)  
**For:** Fikrul + Ronal collaboration  
**Date:** 29 Desember 2026

**LET'S CODE! 🚀🐍**
