# Disaster Logistics API - Python FastAPI Backend

Backend API untuk sistem manajemen logistik bencana dengan AI optimization.

## 🚀 Quick Start

### 1. Install Python 3.10+

Pastikan Python sudah terinstall:
```bash
python --version
# Should be 3.10 or higher
```

### 2. Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Linux/Mac
python -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables

```bash
# Copy .env.example to .env
copy .env.example .env  # Windows
cp .env.example .env    # Linux/Mac

# Edit .env file dengan text editor
# Set DATABASE_URL, SECRET_KEY, dll
```

### 5. Create Database Tables

```bash
# Using SQLAlchemy (auto-create on first run)
python -c "from app.database import engine; from app.models import base; base.Base.metadata.create_all(bind=engine)"

# Or just run the app (akan auto-create tables)
```

### 6. Run Development Server

```bash
# Method 1: Using uvicorn directly
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Method 2: Using python
python -m app.main

# Method 3: Using the main.py script
python app/main.py
```

Server akan berjalan di: **http://localhost:8000**

### 7. Access API Documentation

Buka browser:
- **Swagger UI:** http://localhost:8000/docs
- **ReDoc:** http://localhost:8000/redoc

## 📁 Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI app entry point
│   ├── config.py            # Configuration & settings
│   ├── database.py          # Database connection
│   ├── dependencies.py      # FastAPI dependencies (auth, etc)
│   │
│   ├── models/              # SQLAlchemy models (database tables)
│   │   ├── __init__.py
│   │   ├── base.py
│   │   └── user.py
│   │
│   ├── schemas/             # Pydantic schemas (validation)
│   │   ├── __init__.py
│   │   └── user.py
│   │
│   ├── routers/             # API endpoints
│   │   ├── __init__.py
│   │   └── auth.py          # Auth endpoints (register, login)
│   │
│   ├── services/            # Business logic
│   │   ├── __init__.py
│   │   └── auth_service.py  # JWT, password hashing
│   │
│   ├── ai/                  # AI algorithms
│   │   └── __init__.py
│   │
│   └── utils/               # Utility functions
│       └── __init__.py
│
├── tests/                   # Unit tests
├── requirements.txt         # Python dependencies
├── .env.example            # Environment variables template
├── .env                    # Environment variables (not in git)
└── README.md              # This file
```

## 🔑 API Endpoints

### Authentication

| Method | Endpoint | Description | Auth Required |
|--------|----------|-------------|---------------|
| POST | `/api/auth/register` | Register new user | No |
| POST | `/api/auth/login` | Login & get JWT token | No |
| POST | `/api/auth/logout` | Logout user | Yes |
| GET | `/api/auth/me` | Get current user info | Yes |

### Example: Register User

```bash
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "password123",
    "phone": "08123456789",
    "role": "coordinator"
  }'
```

### Example: Login

```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=john@example.com&password=password123"
```

Response:
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Example: Get Current User (with token)

```bash
curl -X GET "http://localhost:8000/api/auth/me" \
  -H "Authorization: Bearer YOUR_TOKEN_HERE"
```

## 🗄️ Database

### SQLite (Development)

Default database: `disaster_logistics.db` (SQLite file)

Sudah configured di `.env`:
```
DATABASE_URL=sqlite:///./disaster_logistics.db
```

### MySQL (Production)

Untuk production, gunakan MySQL:
```
DATABASE_URL=mysql+pymysql://user:password@localhost:3306/disaster_logistics
```

### Database Schema

**Tables:**
1. `users` - User accounts & authentication
2. `disasters` - Disaster reports (akan dibuat nanti)
3. `warehouses` - Supply warehouses (akan dibuat nanti)
4. `deliveries` - Delivery missions (akan dibuat nanti)
5. ... (11 tables total)

## 🧪 Testing

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=app

# Run specific test file
pytest tests/test_auth.py
```

## 🛠️ Development

### Add New Endpoint

1. Create schema in `app/schemas/`
2. Create model in `app/models/` (if database table needed)
3. Create router in `app/routers/`
4. Register router in `app/main.py`

### Database Migrations (dengan Alembic)

Install Alembic:
```bash
pip install alembic
alembic init alembic
```

Create migration:
```bash
alembic revision --autogenerate -m "Add new field"
alembic upgrade head
```

## 📝 Environment Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `DATABASE_URL` | Database connection string | `sqlite:///./disaster_logistics.db` |
| `SECRET_KEY` | JWT secret key | (must change in production!) |
| `DEBUG` | Debug mode | `True` |
| `ALLOWED_ORIGINS` | CORS allowed origins | `["http://localhost:3000"]` |

## 🚢 Deployment

### Railway (Free Tier)

```bash
# Install Railway CLI
npm install -g @railway/cli

# Login
railway login

# Deploy
railway up
```

### Docker

```bash
# Build image
docker build -t disaster-api .

# Run container
docker run -p 8000:8000 disaster-api
```

## 📚 Resources

- **FastAPI Docs:** https://fastapi.tiangolo.com/
- **SQLAlchemy Docs:** https://docs.sqlalchemy.org/
- **Pydantic Docs:** https://docs.pydantic.dev/

## 👥 Team

- **Fikrul:** Backend Developer (REST API & CRUD)
- **Ronal:** AI Developer & Backend Architect (AI algorithms & setup)

## 📄 License

This project is for college assignment (Mobile Programming 2, Semester 7)

---

**Status:** ✅ Authentication endpoints ready!  
**Next:** Implement Disaster, Warehouse, Delivery endpoints
