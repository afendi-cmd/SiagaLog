# ⚡ Quick Reference Guide

> Cheat sheet untuk akses cepat info penting proyek

---

## 🗂️ Struktur Dokumentasi

```
📁 Paket_Dokumen_Logistik_Bencana_AI/
│
├── 📄 BACA_DULU.txt                    ⭐ START HERE
├── 📄 00_Panduan_Mulai_Eksekusi.docx   📅 Daily tasks
├── 📄 01_PRD_Induk.docx                📖 MASTER DOC
├── 📄 02_PRD_Backend_Laravel13.docx    🔧 Backend specs
├── 📄 03_PRD_Frontend_Expo.docx        📱 Frontend specs
├── 📄 04_PRD_AI_Service_Python.docx    🤖 AI specs
├── 📄 05_Paket_Prompt_Eksekusi.docx    🎯 Workflow
├── 📄 ANALISIS_KEKURANGAN.md           ⚠️ Gaps & risks
└── 📄 QUICK_REFERENCE.md               ⚡ This file
```

---

## 🎯 Mencari Informasi Spesifik

### "Saya perlu tahu tentang..."

| Pertanyaan | Lihat Dokumen | Section |
|------------|---------------|---------|
| **API endpoint format & contracts** | PRD Induk (01) | Section 8 |
| **Database tables & columns** | PRD Induk (01) | Section 7 |
| **Rumus algoritma AI** | PRD Induk (01) | Section 6 |
| **Wireframe UI screens** | PRD Induk (01) | Section 9 |
| **Test cases** | PRD Induk (01) | Section 11 |
| **Business rules** | PRD Induk (01) | Section 5 |
| **Laravel best practices** | PRD Backend (02) | All |
| **Expo implementation** | PRD Frontend (03) | All |
| **Python AI algorithms** | PRD AI Service (04) | All |
| **Workflow & aturan kerja** | Paket Prompt (05) | All |
| **Gaps & recommendations** | ANALISIS_KEKURANGAN.md | All |

---

## 🔐 Hirarki Kebenaran (Jika Ada Konflik)

```
┌─────────────────────────────────────┐
│   1. PRD INDUK (01)                 │  ⬅️ HIGHEST AUTHORITY
│   - API Contracts                   │
│   - Database Schema                 │
│   - Algorithms & Formulas           │
│   - Wireframes                      │
│   - Test Cases                      │
├─────────────────────────────────────┤
│   2. PRD PER-TIM (02, 03, 04)      │
│   - Tech stack details              │
│   - Implementation approaches       │
│   - Best practices                  │
├─────────────────────────────────────┤
│   3. STEERING FILES (.kiro/)        │
│   - AI assistant guidelines         │
│   - Code standards                  │
└─────────────────────────────────────┘
```

**Rule**: Jika ada pertentangan, yang di atas menang!

---

## 👥 Tim & Tanggung Jawab

### 🔧 Backend Team (Laravel)
**Prompt**: B1-B10  
**Focus**:
- RESTful API
- Database
- Auth (Sanctum)
- Business logic
- AI Service integration

**Key Files**:
- `backend/routes/api.php`
- `backend/app/Http/Controllers/`
- `backend/database/migrations/`

---

### 📱 Frontend Team (Expo)
**Prompt**: F1-F10  
**Focus**:
- Mobile UI/UX
- Maps & visualization
- State management
- API integration
- Offline mode

**Key Files**:
- `frontend/app/`
- `frontend/components/`
- `frontend/services/`

---

### 🤖 AI Service Team (Python)
**Prompt**: A1-A6  
**Focus**:
- Route optimization
- Priority scoring
- ML models
- FastAPI endpoints
- Performance

**Key Files**:
- `ai-service/app/algorithms/`
- `ai-service/app/routers/`
- `ai-service/app/models/`

---

## 🚦 Before You Code - Checklist

```bash
WAJIB CHECKLIST SEBELUM MULAI:

[ ] 📖 Baca PRD Induk section yang relevan
[ ] 🔍 Check API contract (jika endpoint)
[ ] 🗃️ Check database schema (jika data)
[ ] 🧮 Pahami business rules & formulas
[ ] ✅ Review test cases yang harus pass
[ ] 🎨 Check wireframe (jika UI)
[ ] 💬 Tanya jika ada yang tidak jelas

JANGAN MULAI CODING JIKA ADA YANG TIDAK JELAS!
```

---

## ⚠️ JANGAN LAKUKAN INI!

```diff
❌ NEVER:
- Ubah API contract tanpa koordinasi
- Ubah database schema tanpa approval
- Hardcode values yang seharusnya config
- Skip validation & error handling
- Skip tests ("nanti aja")
- Commit secrets (.env, API keys)
- Push directly ke main branch
- Ignore PRD specifications

✅ ALWAYS:
- Follow PRD specifications
- Write tests bersamaan
- Handle errors gracefully
- Validate inputs
- Use environment variables
- Create feature branches
- Write clear commit messages
- Update documentation
```

---

## 🔄 Git Workflow

```bash
# 1. Create feature branch
git checkout -b feature/nama-feature

# 2. Work on feature
# ... code code code ...

# 3. Commit dengan format jelas
git add <files>
git commit -m "feat(backend): implement disaster priority API"

# Format:
# feat(scope): description     - New feature
# fix(scope): description      - Bug fix
# docs(scope): description     - Documentation
# test(scope): description     - Tests
# refactor(scope): description - Refactoring

# 4. Push & create PR
git push origin feature/nama-feature

# 5. NEVER:
# ❌ git push --force
# ❌ git push origin main (direct push)
# ❌ git commit --no-verify (skip hooks)
```

---

## 🧪 Testing Quick Commands

### Backend (Laravel)
```bash
# Run all tests
php artisan test

# Run specific test
php artisan test --filter=DisasterTest

# With coverage
php artisan test --coverage

# Specific directory
php artisan test tests/Feature/
```

### Frontend (Expo)
```bash
# Run all tests
npm test

# Watch mode
npm test -- --watch

# Coverage
npm test -- --coverage

# Specific file
npm test DisasterList.test.js
```

### AI Service (Python)
```bash
# Run all tests
pytest

# With coverage
pytest --cov=app tests/

# Specific file
pytest tests/test_optimizer.py

# Verbose
pytest -v
```

---

## 🔧 Development Server Commands

### Backend
```bash
cd backend

# Install dependencies
composer install

# Setup
cp .env.example .env
php artisan key:generate
php artisan migrate

# Start server
php artisan serve
# → http://localhost:8000
```

### Frontend
```bash
cd frontend

# Install
npm install

# Start
npx expo start

# Platforms
npx expo start --android
npx expo start --ios
npx expo start --web
```

### AI Service
```bash
cd ai-service

# Virtual env
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install
pip install -r requirements.txt

# Start
uvicorn app.main:app --reload
# → http://localhost:8000
```

---

## 📡 API Endpoints (Quick Reference)

### Backend API Base URL
- **Dev**: `http://localhost:8000/api`
- **Staging**: TBD
- **Production**: TBD

### Key Endpoints (from PRD Induk Section 8)

```
Auth:
POST   /auth/login
POST   /auth/register
POST   /auth/logout

Disasters:
GET    /disasters
POST   /disasters
GET    /disasters/{id}
PUT    /disasters/{id}
DELETE /disasters/{id}

Warehouses:
GET    /warehouses
POST   /warehouses

Routes:
POST   /routes/calculate
GET    /routes/{id}

Priority:
POST   /calculate-priority
```

**Detail lengkap**: Lihat PRD Induk Section 8!

---

## 🗃️ Database Tables (Quick Reference)

```sql
users                    -- User accounts
├── id
├── name
├── email
├── password
└── role

disasters               -- Disaster reports
├── id
├── location_lat
├── location_lng
├── severity
├── population_affected
├── created_at
└── ...

warehouses             -- Supply warehouses
├── id
├── name
├── location_lat
├── location_lng
└── ...

routes                 -- Optimized routes
├── id
├── warehouse_id
├── optimized_sequence
├── total_distance
└── ...

disaster_route         -- Many-to-many
├── disaster_id
├── route_id
└── sequence_order
```

**Schema lengkap**: Lihat PRD Induk Section 7!

---

## 🧮 Algoritma AI (Quick Reference)

### Priority Score Formula
```
Priority Score = (Severity × W1) + (Urgency × W2) + (Population × W3)

Default Weights (pending approval):
- W1 (Severity): 0.4
- W2 (Urgency): 0.35
- W3 (Population): 0.25
```

### Route Optimization
- **Method**: Genetic Algorithm / OR-Tools VRP
- **Objective**: Minimize time, maximize priority coverage
- **Constraints**: Vehicle capacity, time windows

**Detail lengkap**: Lihat PRD Induk Section 6!

---

## 🎨 UI Screens (Quick Reference)

### Main Screens
1. **Login Screen** - Authentication
2. **Dashboard** - Overview & stats
3. **Map View** - Visualisasi disasters & routes
4. **Disaster List** - Browse all disasters
5. **Disaster Detail** - Single disaster info
6. **Route Optimization** - Configure & optimize
7. **Route Detail** - Optimized route view
8. **Profile** - User settings

**Wireframes lengkap**: Lihat PRD Induk Section 9!

---

## 🐛 Debugging Tips

### Backend Issues
```bash
# Check logs
tail -f storage/logs/laravel.log

# Clear cache
php artisan cache:clear
php artisan config:clear
php artisan route:clear

# DB issues
php artisan migrate:fresh
php artisan db:seed
```

### Frontend Issues
```bash
# Clear cache
npx expo start -c

# Reset metro bundler
rm -rf node_modules
npm install
npx expo start --clear
```

### AI Service Issues
```bash
# Check logs
tail -f logs/app.log

# Reinstall dependencies
pip install -r requirements.txt --force-reinstall

# Check health
curl http://localhost:8000/health
```

---

## 📞 Ketika Ada Masalah

### Decision Tree

```
Ada masalah? 🤔
├── Bingung dengan requirement?
│   └── ✅ Baca PRD Induk yang relevan
│       └── Masih bingung?
│           └── ✅ Tanya team lead / group chat
│
├── Technical issue?
│   └── ✅ Check documentation & Google
│       └── Masih stuck > 30 menit?
│           └── ✅ Ask for help (jangan malu!)
│
├── API tidak sesuai?
│   └── ⚠️ STOP! Jangan asal ubah
│       └── ✅ Diskusi dengan team lain dulu
│
└── Schema database kurang?
    └── ⚠️ STOP! Jangan asal tambah
        └── ✅ Proposal ke semua team dulu
```

### Communication Channels
- **Urgent**: [Group Chat / Discord]
- **Daily**: [Standup time]
- **Questions**: [Slack / Teams channel]
- **Documents**: [Google Drive / Notion]

---

## ✅ Definition of DONE

Feature dianggap DONE jika:

```
✅ Code implemented sesuai PRD
✅ Unit tests written & passing
✅ Integration tests passing
✅ Manual testing completed
✅ Code reviewed (if applicable)
✅ Documentation updated
✅ No warnings/errors
✅ API contract followed
✅ Performance acceptable
✅ Ready to merge
```

---

## 🚀 Launch Checklist

Before going to production:

```
Infrastructure:
[ ] Environment configs set
[ ] Database migrations ready
[ ] Backups configured
[ ] Monitoring setup
[ ] Alerting configured

Code Quality:
[ ] All tests passing
[ ] Code coverage > 80%
[ ] No critical bugs
[ ] Security audit done
[ ] Performance benchmarked

Documentation:
[ ] API docs complete
[ ] User guide ready
[ ] Deployment guide ready
[ ] Rollback plan documented

UAT:
[ ] User acceptance testing done
[ ] Feedback incorporated
[ ] Approval obtained
```

---

## 📚 External Resources

### Laravel
- Docs: https://laravel.com/docs
- Sanctum: https://laravel.com/docs/sanctum
- Testing: https://laravel.com/docs/testing

### Expo
- Docs: https://docs.expo.dev
- React Native: https://reactnative.dev
- Navigation: https://reactnavigation.org

### Python
- FastAPI: https://fastapi.tiangolo.com
- OR-Tools: https://developers.google.com/optimization
- pytest: https://docs.pytest.org

### Tools
- Git: https://git-scm.com/doc
- OpenAPI: https://swagger.io/specification
- Docker: https://docs.docker.com

---

## 💡 Pro Tips

1. **Read PRD first, code second** - Saves time!
2. **Test as you go** - Don't leave it for later
3. **Commit frequently** - Small commits are good
4. **Ask early** - Don't waste hours stuck
5. **Document decisions** - Future you will thank you
6. **Review others' code** - Learn together
7. **Keep it simple** - Don't over-engineer
8. **User first** - Think about UX always

---

## 🎯 Key Mantras

```
📖 "If in doubt, check the PRD"

🤝 "When in conflict, talk to team"

🧪 "No code without tests"

📝 "Document as you go"

⚡ "Make it work, make it right, make it fast"
      (in that order!)

🚀 "Done is better than perfect"
      (but good enough is not good enough!)
```

---

**Keep this document handy! Bookmark it! 🔖**

**Last Updated**: 29 Desember 2026
