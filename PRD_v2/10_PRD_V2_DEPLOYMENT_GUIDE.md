# 🚀 PRD v2.0 - DEPLOYMENT GUIDE

> **Version:** 2.0  
> **Date:** 29 Desember 2026  
> **Purpose:** Production deployment step-by-step

---

## 🎯 DEPLOYMENT OPTIONS

### Recommended: Railway.app

**Pros:**
- ✅ Free tier available
- ✅ Auto-deploy from GitHub
- ✅ Includes PostgreSQL database
- ✅ Easy environment variables
- ✅ Automatic HTTPS
- ✅ Good for university projects

**Alternatives:**
- Render.com (similar to Railway)
- Heroku (paid only now)
- AWS EC2 (more complex)
- DigitalOcean App Platform

---

## 📋 PRE-DEPLOYMENT CHECKLIST

### 1. Code Preparation

- [ ] All tests passing (`pytest`)
- [ ] No sensitive data in code
- [ ] `.env` file not in git (check `.gitignore`)
- [ ] `requirements.txt` up to date
- [ ] Database migrations ready
- [ ] Debug mode OFF for production

### 2. Environment Variables Needed

```bash
# Production .env template
SECRET_KEY=generate-new-secret-key-here
DATABASE_URL=postgresql://user:pass@host:5432/dbname
ALLOWED_ORIGINS=https://yourapp.com
DEBUG=False
```

---

## 🚂 DEPLOYMENT TO RAILWAY

### Step 1: Prepare Repository

**1.1 Create Procfile:**
```bash
# Procfile (at project root)
web: uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

**1.2 Create runtime.txt:**
```
python-3.11.0
```

**1.3 Update requirements.txt:**
```bash
cd backend
pip freeze > requirements.txt
```

**1.4 Push to GitHub:**
```bash
git add .
git commit -m "Prepare for deployment"
git push origin main
```

---

### Step 2: Setup Railway

**2.1 Create Account:**
1. Go to [railway.app](https://railway.app)
2. Sign up with GitHub
3. Free tier: $5 credit/month

**2.2 Create New Project:**
1. Click "New Project"
2. Select "Deploy from GitHub repo"
3. Choose your repository
4. Railway auto-detects Python

**2.3 Add PostgreSQL:**
1. Click "New" → "Database" → "PostgreSQL"
2. Wait for provisioning (~1 minute)
3. Copy `DATABASE_URL` from variables

---

### Step 3: Configure Environment

**3.1 Set Environment Variables:**

Go to: Project → Variables → Add Variables

```bash
SECRET_KEY=your-secret-key-here
DATABASE_URL=${{Postgres.DATABASE_URL}}
ALLOWED_ORIGINS=https://yourapp.railway.app
DEBUG=False
PORT=8000
```

**Generate SECRET_KEY:**
```bash
python -c "import secrets; print(secrets.token_hex(32))"
```

**3.2 Configure Build:**

Railway → Settings → Build Command:
```bash
pip install -r requirements.txt
```

Railway → Settings → Start Command:
```bash
uvicorn app.main:app --host 0.0.0.0 --port $PORT
```

---

### Step 4: Database Migration

**4.1 Connect to Railway CLI:**
```bash
# Install Railway CLI
npm install -g @railway/cli

# Login
railway login

# Link to project
railway link
```

**4.2 Run Migrations:**
```bash
# Run migrations on Railway database
railway run alembic upgrade head
```

**4.3 Seed Initial Data (Optional):**
```python
# seed.py
from app.database import SessionLocal
from app.models.user import User
from app.services.auth_service import get_password_hash

db = SessionLocal()

# Create admin user
admin = User(
    name="Super Admin",
    email="admin@logistikbencana.id",
    password=get_password_hash("SecureAdminPass123!"),
    role="super_admin",
    is_active=True
)
db.add(admin)
db.commit()
print("Admin user created!")
```

```bash
railway run python seed.py
```

---

### Step 5: Deploy

**5.1 Automatic Deployment:**
- Railway auto-deploys on every push to `main`
- Monitor build logs in Railway dashboard

**5.2 Manual Trigger:**
```bash
railway up
```

**5.3 Check Deployment:**
1. Wait for build to complete (~2-5 minutes)
2. Railway provides URL: `https://yourapp.railway.app`
3. Test: `https://yourapp.railway.app/docs`

---

## 🔧 POST-DEPLOYMENT

### 1. Verify API

**Test Health Endpoint:**
```bash
curl https://yourapp.railway.app/health

# Expected: {"status": "healthy"}
```

**Test Docs:**
```
Open: https://yourapp.railway.app/docs
```

**Test Login:**
```bash
curl -X POST https://yourapp.railway.app/api/auth/login \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin@logistikbencana.id&password=SecureAdminPass123!"
```

---

### 2. Setup Monitoring

**2.1 Railway Metrics (Built-in):**
- CPU usage
- Memory usage
- Network traffic
- Request logs

**2.2 Sentry (Error Tracking):**

```bash
pip install sentry-sdk[fastapi]
```

```python
# app/main.py
import sentry_sdk
from sentry_sdk.integrations.fastapi import FastApiIntegration

if not DEBUG:
    sentry_sdk.init(
        dsn="https://your-sentry-dsn@sentry.io/project",
        integrations=[FastApiIntegration()],
        traces_sample_rate=0.1
    )
```

**2.3 Uptime Monitoring:**

Use [UptimeRobot](https://uptimerobot.com/) (free):
1. Create account
2. Add HTTP(s) monitor
3. URL: `https://yourapp.railway.app/health`
4. Interval: 5 minutes
5. Alert: Email/SMS

---

### 3. Setup Custom Domain (Optional)

**3.1 Get Domain:**
- Register domain (e.g., Namecheap, GoDaddy)
- Example: `api.logistikbencana.id`

**3.2 Configure DNS:**
```
Type: CNAME
Name: api
Value: yourapp.railway.app
TTL: 3600
```

**3.3 Add to Railway:**
1. Railway → Settings → Domains
2. Add custom domain
3. Wait for SSL certificate (~5 minutes)

---

## 🔐 PRODUCTION SECURITY

### 1. Environment Security

```python
# app/config.py
from pydantic import BaseSettings

class Settings(BaseSettings):
    SECRET_KEY: str
    DATABASE_URL: str
    ALLOWED_ORIGINS: str
    DEBUG: bool = False
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()

# Validate in production
if not settings.DEBUG:
    assert len(settings.SECRET_KEY) >= 32, "SECRET_KEY too short!"
    assert settings.SECRET_KEY != "your-secret-key-here", "Change SECRET_KEY!"
```

### 2. HTTPS Only

```python
# Force HTTPS in production
if not settings.DEBUG:
    from fastapi.middleware.httpsredirect import HTTPSRedirectMiddleware
    app.add_middleware(HTTPSRedirectMiddleware)
```

### 3. Rate Limiting

```python
# Stricter in production
if not settings.DEBUG:
    @limiter.limit("50/minute")  # Reduced from 100
    async def rate_limited_endpoint():
        pass
```

---

## 🔄 CI/CD PIPELINE

### GitHub Actions (Optional)

```yaml
# .github/workflows/deploy.yml
name: Deploy to Railway

on:
  push:
    branches: [main]

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v2
      
      - name: Set up Python
        uses: actions/setup-python@v2
        with:
          python-version: 3.11
      
      - name: Install dependencies
        run: |
          cd backend
          pip install -r requirements.txt
      
      - name: Run tests
        run: |
          cd backend
          pytest --cov=app
      
      - name: Check coverage
        run: |
          cd backend
          pytest --cov=app --cov-fail-under=80
  
  deploy:
    needs: test
    runs-on: ubuntu-latest
    if: github.ref == 'refs/heads/main'
    steps:
      - name: Deploy to Railway
        run: |
          # Railway auto-deploys on push to main
          echo "Deployment triggered"
```

---

## 📊 MONITORING DASHBOARD

### Key Metrics to Monitor

**1. Performance:**
- Response time (p50, p95, p99)
- Request throughput (req/sec)
- Error rate (%)

**2. Resources:**
- CPU usage (target: <70%)
- Memory usage (target: <80%)
- Database connections

**3. Business:**
- Total users
- Active deliveries
- Disasters reported today
- API calls per endpoint

### Setup Dashboard

```python
# app/routers/metrics.py (admin only)
@router.get("/metrics")
async def get_metrics(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    if current_user.role != "super_admin":
        raise HTTPException(403)
    
    return {
        "users": {
            "total": db.query(User).count(),
            "active": db.query(User).filter(User.is_active == True).count()
        },
        "disasters": {
            "total": db.query(Disaster).count(),
            "today": db.query(Disaster).filter(
                Disaster.created_at >= datetime.now().date()
            ).count()
        },
        "deliveries": {
            "total": db.query(Delivery).count(),
            "in_transit": db.query(Delivery).filter(
                Delivery.status == "in_transit"
            ).count()
        }
    }
```

---

## 🔙 BACKUP STRATEGY

### Database Backups

**1. Automatic (Railway):**
- Railway Pro: Daily automatic backups
- Free tier: Manual backups recommended

**2. Manual Backup:**
```bash
# Backup production database
railway run pg_dump $DATABASE_URL > backup_$(date +%Y%m%d).sql

# Restore from backup
railway run psql $DATABASE_URL < backup_20240115.sql
```

**3. Backup Schedule:**
- Daily: Automated (if Pro)
- Weekly: Manual to external storage
- Before major changes: Always

---

## 🚨 ROLLBACK PLAN

### If Deployment Fails

**1. Check Logs:**
```bash
railway logs
```

**2. Rollback to Previous Version:**

Railway → Deployments → Previous Deployment → Redeploy

**3. Git Revert:**
```bash
git revert HEAD
git push origin main
# Railway auto-deploys reverted version
```

---

## 📝 DEPLOYMENT CHECKLIST

### Pre-Deployment:
- [ ] All tests passing
- [ ] Environment variables configured
- [ ] Database migrations ready
- [ ] Debug mode OFF
- [ ] Secrets rotated (new SECRET_KEY)

### Deployment:
- [ ] Railway project created
- [ ] PostgreSQL provisioned
- [ ] Environment variables set
- [ ] Code deployed successfully
- [ ] Database migrated

### Post-Deployment:
- [ ] API responding (test /health)
- [ ] Docs accessible (/docs)
- [ ] Login working
- [ ] Create test data
- [ ] Monitoring active (Sentry)
- [ ] Uptime monitor configured
- [ ] Team notified

### Documentation:
- [ ] Update README with production URL
- [ ] Document deployment process
- [ ] Record admin credentials (secure!)
- [ ] Share API docs with frontend team

---

## 🎓 UNIVERSITY PROJECT TIPS

### Demo Preparation

**1. Prepare Demo Data:**
```python
# demo_seed.py
# Create realistic demo data for presentation
# - 10 disasters (various types)
# - 5 warehouses (different locations)
# - 20 deliveries (various statuses)
# - 15 users (different roles)
```

**2. Demo Script:**
```
1. Show disaster reporting (mobile)
2. Coordinator verifies disaster
3. AI calculates priority (show score)
4. Create delivery with route optimization
5. Driver starts delivery (GPS tracking)
6. Complete delivery (proof photo)
7. Show analytics dashboard
```

**3. Backup Plan:**
- Record video demo (if live demo fails)
- Have screenshots ready
- Prepare Postman collection for API demo

---

## 🏆 SUCCESS CRITERIA

### Deployment Successful If:
- ✅ API accessible via HTTPS
- ✅ All endpoints working
- ✅ Database connected
- ✅ No errors in logs
- ✅ Response time <200ms
- ✅ Uptime monitoring active
- ✅ Can create/login/CRUD successfully

---

## 📞 SUPPORT

### If Issues:

**Railway Support:**
- [Discord](https://discord.gg/railway)
- [Docs](https://docs.railway.app)

**FastAPI:**
- [Docs](https://fastapi.tiangolo.com)
- [Discord](https://discord.com/invite/VQjSZaeJmf)

**SQLAlchemy:**
- [Docs](https://docs.sqlalchemy.org)

---

## ✅ FINAL CHECKLIST

Before Presentation:
- [ ] Production URL works
- [ ] Demo data seeded
- [ ] Video demo recorded (backup)
- [ ] Postman collection exported
- [ ] Screenshots prepared
- [ ] Team tested all features
- [ ] Admin credentials documented
- [ ] Presentation slides ready

---

🎉 **CONGRATULATIONS!** Your backend is now live in production!

---

**Version:** 2.0  
**Last Updated:** 29 Desember 2026  
**Status:** ✅ READY FOR DEPLOYMENT
