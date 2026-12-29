# 🔐 PRD v2.0 - SECURITY PATTERNS

> **Version:** 2.0  
> **Date:** 29 Desember 2026  
> **Purpose:** Security best practices & implementation

---

## 🎯 SECURITY PRINCIPLES

### Defense in Depth
Multiple layers of security:
1. ✅ Authentication (JWT)
2. ✅ Authorization (RBAC)
3. ✅ Input Validation (Pydantic)
4. ✅ SQL Injection Prevention (ORM)
5. ✅ Rate Limiting
6. ✅ HTTPS Only
7. ✅ Audit Logging

---

## 🔑 AUTHENTICATION

### JWT Implementation

**Token Generation:**
```python
from datetime import datetime, timedelta
from jose import jwt
import os

SECRET_KEY = os.getenv("SECRET_KEY")  # From .env
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_DAYS = 30

def create_access_token(data: dict):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(days=ACCESS_TOKEN_EXPIRE_DAYS)
    to_encode.update({"exp": expire})
    
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt
```

**Token Verification:**
```python
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials

security = HTTPBearer()

def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    db: Session = Depends(get_db)
) -> User:
    token = credentials.credentials
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email: str = payload.get("sub")
        
        if email is None:
            raise HTTPException(401, "Invalid token")
            
    except jwt.JWTError:
        raise HTTPException(401, "Invalid token")
    
    user = db.query(User).filter(User.email == email).first()
    
    if user is None:
        raise HTTPException(401, "User not found")
    
    if not user.is_active:
        raise HTTPException(403, "User account deactivated")
    
    return user
```

**Password Hashing:**
```python
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

def get_password_hash(password: str) -> str:
    return pwd_context.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pwd_context.verify(plain_password, hashed_password)
```

---

## 👥 AUTHORIZATION (RBAC)

### Role-Based Access Control

**Roles:**
- `super_admin` - Full access
- `coordinator` - Manage disasters, deliveries, users
- `driver` - Execute deliveries, update GPS
- `reporter` - Report disasters, view status

**Permission Decorator:**
```python
from functools import wraps
from fastapi import HTTPException

def require_roles(*allowed_roles):
    def decorator(func):
        @wraps(func)
        async def wrapper(*args, current_user: User, **kwargs):
            if current_user.role not in allowed_roles:
                raise HTTPException(
                    403,
                    detail=f"Access forbidden. Required roles: {', '.join(allowed_roles)}"
                )
            return await func(*args, current_user=current_user, **kwargs)
        return wrapper
    return decorator

# Usage
@router.post("/warehouses/")
@require_roles("super_admin", "coordinator")
async def create_warehouse(
    data: WarehouseCreate,
    current_user: User = Depends(get_current_user)
):
    # Only super_admin and coordinator can access
    pass
```

**RBAC Matrix:**

| Endpoint | Reporter | Driver | Coordinator | Super Admin |
|----------|----------|--------|-------------|-------------|
| POST /disasters/ | ✅ | ✅ | ✅ | ✅ |
| POST /disasters/{id}/verify | ❌ | ❌ | ✅ | ✅ |
| POST /deliveries/ | ❌ | ❌ | ✅ | ✅ |
| POST /deliveries/{id}/start | ❌ | ✅ (own) | ✅ | ✅ |
| POST /warehouses/ | ❌ | ❌ | ✅ | ✅ |
| PUT /users/{id}/role | ❌ | ❌ | ✅ | ✅ |
| DELETE /users/{id} | ❌ | ❌ | ✅ | ✅ |

---

## ✅ INPUT VALIDATION

### Pydantic Validation

**Strong Validation:**
```python
from pydantic import BaseModel, EmailStr, Field, validator
from typing import Optional

class UserCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=100)
    email: EmailStr  # Auto email validation
    password: str = Field(..., min_length=8, max_length=100)
    phone: Optional[str] = Field(None, regex=r'^\+?[0-9]{10,15}$')
    
    @validator('password')
    def password_strength(cls, v):
        # Must contain at least 1 uppercase, 1 lowercase, 1 digit
        if not any(c.isupper() for c in v):
            raise ValueError('Password must contain uppercase letter')
        if not any(c.islower() for c in v):
            raise ValueError('Password must contain lowercase letter')
        if not any(c.isdigit() for c in v):
            raise ValueError('Password must contain digit')
        return v
    
    @validator('name')
    def name_no_special_chars(cls, v):
        if not v.replace(' ', '').isalnum():
            raise ValueError('Name cannot contain special characters')
        return v
```

**Sanitization:**
```python
import bleach
from html import escape

def sanitize_text_input(text: str) -> str:
    # Remove HTML tags
    text = bleach.clean(text, strip=True)
    # Escape HTML entities
    text = escape(text)
    return text.strip()

# Usage in service
def create_disaster(data: DisasterCreate):
    disaster = Disaster(
        title=sanitize_text_input(data.title),
        description=sanitize_text_input(data.description),
        location=sanitize_text_input(data.location)
    )
```

---

## 🛡️ SQL INJECTION PREVENTION

### SQLAlchemy ORM (Safe)

**✅ SAFE (Parameterized):**
```python
# ORM automatically parameterizes
users = db.query(User).filter(User.email == email).all()

# Explicit parameterization
query = select(User).where(User.email == :email)
result = db.execute(query, {"email": email})
```

**❌ UNSAFE (Never Do This):**
```python
# NEVER use string formatting with user input!
query = f"SELECT * FROM users WHERE email = '{email}'"  # VULNERABLE!
db.execute(query)
```

---

## 🚦 RATE LIMITING

### Implementation

**Middleware:**
```python
from fastapi import Request
from slowapi import Limiter, _rate_limit_exceeded_handler
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded

limiter = Limiter(key_func=get_remote_address)

app = FastAPI()
app.state.limiter = limiter
app.add_exception_handler(RateLimitExceeded, _rate_limit_exceeded_handler)

# Per-endpoint limits
@router.post("/auth/login")
@limiter.limit("5/minute")  # Max 5 login attempts per minute
async def login(request: Request, ...):
    pass

@router.post("/deliveries/")
@limiter.limit("100/minute")  # Max 100 deliveries per minute
async def create_delivery(request: Request, ...):
    pass
```

**User-based Limits:**
```python
def get_user_rate_limit(user: User) -> str:
    limits = {
        'reporter': '60/minute',
        'driver': '100/minute',
        'coordinator': '100/minute',
        'super_admin': '200/minute'
    }
    return limits.get(user.role, '20/minute')

@router.post("/disasters/")
async def create_disaster(
    request: Request,
    current_user: User = Depends(get_current_user)
):
    # Apply rate limit based on user role
    limit = get_user_rate_limit(current_user)
    # ... (apply limit)
```

---

## 🌐 CORS Configuration

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://localhost:19006",  # Expo dev
        "https://app.logistikbencana.id"  # Production
    ],
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
    max_age=3600
)
```

---

## 🔒 HTTPS & Security Headers

**Force HTTPS:**
```python
from fastapi.middleware.httpsredirect import HTTPSRedirectMiddleware

# Production only
if not DEBUG:
    app.add_middleware(HTTPSRedirectMiddleware)
```

**Security Headers:**
```python
from fastapi.middleware.trustedhost import TrustedHostMiddleware

app.add_middleware(
    TrustedHostMiddleware,
    allowed_hosts=["api.logistikbencana.id", "localhost"]
)

@app.middleware("http")
async def add_security_headers(request: Request, call_next):
    response = await call_next(request)
    response.headers["X-Content-Type-Options"] = "nosniff"
    response.headers["X-Frame-Options"] = "DENY"
    response.headers["X-XSS-Protection"] = "1; mode=block"
    response.headers["Strict-Transport-Security"] = "max-age=31536000"
    return response
```

---

## 🔐 SECRETS MANAGEMENT

**Environment Variables:**
```bash
# .env file (NEVER commit to git!)
SECRET_KEY=your-secret-key-here-use-openssl-rand-hex-32
DATABASE_URL=postgresql://user:pass@localhost/dbname
JWT_SECRET=another-secret-key-here
AWS_ACCESS_KEY=your-aws-key
AWS_SECRET_KEY=your-aws-secret
```

**Configuration:**
```python
from pydantic import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY: str
    DATABASE_URL: str
    JWT_SECRET: str
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
```

**Generate Secure Keys:**
```bash
# Generate SECRET_KEY
openssl rand -hex 32

# Or in Python
python -c "import secrets; print(secrets.token_hex(32))"
```

---

## 🚨 BRUTE FORCE PROTECTION

### Login Attempt Tracking

```python
from datetime import datetime, timedelta
from collections import defaultdict

# In-memory tracking (use Redis in production)
login_attempts = defaultdict(list)
MAX_ATTEMPTS = 5
LOCKOUT_DURATION = timedelta(minutes=15)

def check_login_attempts(email: str):
    now = datetime.now()
    attempts = login_attempts[email]
    
    # Remove old attempts
    attempts = [a for a in attempts if now - a < LOCKOUT_DURATION]
    login_attempts[email] = attempts
    
    if len(attempts) >= MAX_ATTEMPTS:
        raise HTTPException(
            429,
            detail="Too many login attempts. Try again in 15 minutes."
        )

def record_failed_login(email: str):
    login_attempts[email].append(datetime.now())

def clear_login_attempts(email: str):
    login_attempts[email] = []

# Usage
@router.post("/auth/login")
async def login(credentials: LoginCredentials):
    check_login_attempts(credentials.email)
    
    user = authenticate(credentials.email, credentials.password)
    
    if not user:
        record_failed_login(credentials.email)
        raise HTTPException(401, "Invalid credentials")
    
    clear_login_attempts(credentials.email)
    return {"access_token": create_access_token({"sub": user.email})}
```

---

## 📸 FILE UPLOAD SECURITY

**Validation:**
```python
from fastapi import UploadFile, File
import magic  # python-magic library
import os

ALLOWED_EXTENSIONS = {'.jpg', '.jpeg', '.png', '.gif', '.webp'}
MAX_FILE_SIZE = 10 * 1024 * 1024  # 10MB

async def validate_image_upload(file: UploadFile):
    # Check extension
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in ALLOWED_EXTENSIONS:
        raise HTTPException(400, f"Invalid file type. Allowed: {ALLOWED_EXTENSIONS}")
    
    # Check file size
    contents = await file.read()
    if len(contents) > MAX_FILE_SIZE:
        raise HTTPException(400, f"File too large. Max: {MAX_FILE_SIZE / 1024 / 1024}MB")
    
    # Check MIME type (verify it's actually an image)
    mime = magic.from_buffer(contents, mime=True)
    if not mime.startswith('image/'):
        raise HTTPException(400, "File is not a valid image")
    
    # Reset file pointer
    await file.seek(0)
    
    return True
```

**Safe Storage:**
```python
import uuid
from pathlib import Path

UPLOAD_DIR = Path("./uploads")

async def save_upload_file(file: UploadFile) -> str:
    # Generate unique filename (avoid path traversal)
    file_ext = os.path.splitext(file.filename)[1].lower()
    unique_filename = f"{uuid.uuid4()}{file_ext}"
    file_path = UPLOAD_DIR / unique_filename
    
    # Ensure upload directory exists
    UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
    
    # Save file
    with open(file_path, "wb") as buffer:
        buffer.write(await file.read())
    
    return str(file_path)
```

---

## ✅ SECURITY CHECKLIST

### Authentication & Authorization:
- [ ] JWT implementation with strong secret
- [ ] Token expiration (30 days)
- [ ] Password hashing (bcrypt)
- [ ] Role-based access control (RBAC)
- [ ] Permission checks on all endpoints

### Input Validation:
- [ ] Pydantic validation on all inputs
- [ ] Email format validation
- [ ] Password strength validation
- [ ] Text sanitization (remove HTML)
- [ ] File upload validation

### Infrastructure:
- [ ] HTTPS only (force redirect in production)
- [ ] CORS configuration (whitelist origins)
- [ ] Security headers (X-Frame-Options, etc.)
- [ ] Rate limiting (per user/IP)
- [ ] Brute force protection (login attempts)

### Data Protection:
- [ ] SQL injection prevention (ORM)
- [ ] Environment variables for secrets
- [ ] Never commit .env to git
- [ ] Audit logging enabled
- [ ] Database backups configured

### Testing:
- [ ] Security test suite (OWASP Top 10)
- [ ] Penetration testing
- [ ] Rate limit testing
- [ ] Authentication bypass attempts
- [ ] SQL injection attempts

---

**Next Document:** [06_PRD_V2_AI_FEATURES.md](06_PRD_V2_AI_FEATURES.md) 🚀

---

**Version:** 2.0  
**Last Updated:** 29 Desember 2026  
**Status:** ✅ READY FOR IMPLEMENTATION
