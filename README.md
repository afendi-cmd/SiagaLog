# 🚨 Sistem Logistik Bencana AI

> Platform optimasi distribusi bantuan bencana menggunakan AI untuk routing dan prioritization

## 📋 Daftar Isi

- [Overview](#overview)
- [Struktur Proyek](#struktur-proyek)
- [Dokumentasi](#dokumentasi)
- [Quick Start](#quick-start)
- [Tim & Tanggung Jawab](#tim--tanggung-jawab)
- [Development Workflow](#development-workflow)
- [Tech Stack](#tech-stack)

## 🎯 Overview

Sistem ini dirancang untuk mengoptimalkan distribusi bantuan saat terjadi bencana dengan menggunakan AI untuk:

1. **Priority Scoring** - Menilai urgensi berdasarkan severity, waktu, dan populasi
2. **Route Optimization** - Mencari rute tercepat dengan mempertimbangkan kapasitas kendaraan
3. **Demand Forecasting** - Memprediksi kebutuhan bantuan berdasarkan data historis

## 📁 Struktur Proyek

```
Tamobile/
├── 📱 frontend/                    # Expo React Native App
│   └── [Mobile app untuk koordinator & driver]
│
├── 🔧 backend/                     # Laravel 13 API
│   └── [RESTful API & business logic]
│
├── 🤖 ai-service/                  # Python AI Service (TBD)
│   └── [ML algorithms & optimization]
│
├── 📚 Paket_Dokumen_Logistik_Bencana_AI/
│   ├── BACA_DULU.txt              # ⭐ Mulai dari sini
│   ├── 00_Panduan_Mulai_Eksekusi.docx
│   ├── 01_PRD_Induk_Logistik_Bencana_AI.docx    # 📖 MASTER DOC
│   ├── 02_PRD_Backend_Laravel13.docx
│   ├── 03_PRD_Frontend_Expo.docx
│   ├── 04_PRD_AI_Service_Python.docx
│   └── 05_Paket_Prompt_Eksekusi.docx
│
└── 🎯 .kiro/steering/             # Panduan untuk AI Assistant
    ├── 00-project-prd.md          # PRD & rules
    ├── 01-backend-guidelines.md   # Backend standards
    ├── 02-frontend-guidelines.md  # Frontend standards
    └── 03-ai-service-guidelines.md # AI Service standards
```

## 📚 Dokumentasi

### 🎯 Hirarki Kebenaran (Truth Hierarchy)

Jika ada konflik/pertentangan, ikuti urutan ini:

1. **PRD Induk** (`01_PRD_Induk_Logistik_Bencana_AI.docx`)
   - Kontrak API ✅
   - Skema Database ✅
   - Rumus Algoritma ✅
   - Wireframe UI ✅
   - Test Cases ✅

2. **PRD Per-Tim** (02, 03, 04)
   - Stack teknologi
   - Implementasi detail
   - Best practices

### 📖 Urutan Baca Dokumen

**WAJIB dibaca sebelum mulai coding:**

1. ✅ `BACA_DULU.txt` - Overview
2. ✅ `01_PRD_Induk` - Pahami SEMUA requirements
3. ✅ PRD tim Anda (02/03/04) - Detail implementasi
4. ✅ `05_Paket_Prompt_Eksekusi` - Workflow & aturan kerja

### 🔍 Lokasi Informasi Spesifik

| Butuh Info Tentang | Lihat Dokumen | Section |
|-------------------|---------------|---------|
| API Contracts | PRD Induk (01) | Section 8 |
| Database Schema | PRD Induk (01) | Section 7 |
| Algoritma AI | PRD Induk (01) | Section 6 |
| Wireframe UI | PRD Induk (01) | Section 9 |
| Test Cases | PRD Induk (01) | Section 11 |
| Backend Details | PRD Backend (02) | All |
| Frontend Details | PRD Frontend (03) | All |
| AI Service Details | PRD AI Service (04) | All |

## 🚀 Quick Start

### Prerequisites

- **Backend**: PHP 8.2+, Composer, SQLite/PostgreSQL
- **Frontend**: Node.js 18+, Expo CLI
- **AI Service**: Python 3.10+, pip

### Setup Backend (Laravel)

```bash
cd backend

# Install dependencies
composer install

# Setup environment
cp .env.example .env
php artisan key:generate

# Run migrations
php artisan migrate

# Start server
php artisan serve
```

### Setup Frontend (Expo)

```bash
cd frontend

# Install dependencies
npm install

# Start development server
npx expo start
```

### Setup AI Service (Python) - Coming Soon

```bash
cd ai-service

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Start service
uvicorn app.main:app --reload
```

## 👥 Tim & Tanggung Jawab

### Team 1: Backend (Laravel)
**Prompt Range**: B1-B10

**Responsibilities**:
- RESTful API development
- Database design & migrations
- Authentication & authorization
- Business logic implementation
- Integration dengan AI Service

**Key Deliverables**:
- ✅ API endpoints sesuai kontrak
- ✅ Database schema implemented
- ✅ API documentation
- ✅ Unit & integration tests

### Team 2: Frontend (Expo)
**Prompt Range**: F1-F10

**Responsibilities**:
- Mobile app UI/UX
- Map integration & visualization
- State management
- API integration
- Offline capability

**Key Deliverables**:
- ✅ Screens sesuai wireframe
- ✅ Navigation flows
- ✅ Map dengan markers & routes
- ✅ Component tests

### Team 3: AI Service (Python)
**Prompt Range**: A1-A6

**Responsibilities**:
- Route optimization algorithm
- Priority scoring system
- Demand forecasting
- ML model training & inference
- Performance optimization

**Key Deliverables**:
- ✅ Optimization algorithms
- ✅ FastAPI endpoints
- ✅ ML models
- ✅ Performance benchmarks

## 🔄 Development Workflow

### 1️⃣ Sebelum Coding

```bash
# WAJIB checklist:
[ ] Baca PRD Induk Section terkait
[ ] Review API contract (jika ada)
[ ] Check database schema (jika ada)
[ ] Pahami business rules
[ ] Review test cases
```

### 2️⃣ Saat Development

```bash
# DO:
✅ Follow coding standards dari steering files
✅ Write tests bersamaan dengan code
✅ Commit frequently dengan message jelas
✅ Update dokumentasi jika ada perubahan

# DON'T:
❌ Ubah API contract tanpa koordinasi
❌ Ubah database schema tanpa approval
❌ Hardcode values yang seharusnya configurable
❌ Skip validation & error handling
```

### 3️⃣ Setelah Implementation

```bash
[ ] All tests passing
[ ] Code review (jika ada rekan)
[ ] Manual testing dengan realistic data
[ ] Update documentation
[ ] Cross-check dengan PRD (apakah sesuai?)
```

### 4️⃣ Git Workflow

```bash
# Feature branch
git checkout -b feature/nama-feature

# Commit dengan format jelas
git commit -m "feat(backend): implement disaster priority API"
git commit -m "fix(frontend): map marker not showing"
git commit -m "docs: update API documentation"

# Push & create PR
git push origin feature/nama-feature
```

**Commit Message Format**:
- `feat(scope)`: New feature
- `fix(scope)`: Bug fix
- `docs(scope)`: Documentation
- `test(scope)`: Tests
- `refactor(scope)`: Code refactoring

## 🛠️ Tech Stack

### Backend
- **Framework**: Laravel 13
- **Database**: SQLite (dev), PostgreSQL (prod)
- **Auth**: Laravel Sanctum
- **Testing**: PHPUnit

### Frontend
- **Framework**: Expo (React Native)
- **Language**: JavaScript/TypeScript
- **Navigation**: React Navigation
- **State**: Redux Toolkit / Zustand
- **Maps**: Mapbox / Google Maps
- **HTTP**: Axios / React Query

### AI Service
- **Language**: Python 3.10+
- **Framework**: FastAPI
- **ML**: scikit-learn, pandas, numpy
- **Optimization**: OR-Tools
- **Task Queue**: Celery + Redis

## 📊 Status Proyek

**Current Phase**: Setup & Initial Development

**Status Dokumen**: ✅ Siap Review (belum final)

**Waiting For**:
- [ ] Approval bobot skor AI dari pembimbing
- [ ] Lock version Expo SDK
- [ ] Approval wireframe
- [ ] Konfirmasi jadwal development
- [ ] Centang Definition of Ready

## 🤖 Working with AI Assistant (Kiro)

AI Assistant Kiro sudah dikonfigurasi dengan steering files yang otomatis membaca dokumentasi proyek.

**Cara menggunakan**:

```
# Kiro akan otomatis reference PRD saat Anda bertanya:
"Buatkan API endpoint untuk calculate priority"

# Kiro akan:
1. Baca PRD Induk Section 8 (API Contract)
2. Baca PRD Induk Section 6 (Rumus algoritma)
3. Implementasikan sesuai spesifikasi
4. Include validation & tests
```

**Steering Files** (`.kiro/steering/`):
- `00-project-prd.md` - Overview & PRD rules
- `01-backend-guidelines.md` - Backend standards
- `02-frontend-guidelines.md` - Frontend standards  
- `03-ai-service-guidelines.md` - AI Service standards

## 📞 Kontak & Support

**Pembimbing**: [Nama Pembimbing]

**Team Members**:
- Backend Lead: [Nama]
- Frontend Lead: [Nama]
- AI Service Lead: [Nama]

**Communication**:
- Daily standup: [Waktu]
- Sprint planning: [Waktu]
- Code review: [Platform]

## 📝 Catatan Penting

1. **Dokumentasi adalah Source of Truth** - Jika code tidak sesuai dokumentasi, code-nya yang salah!

2. **API Contract adalah Sacred** - Jangan ubah tanpa koordinasi semua tim

3. **Test-Driven Development** - Write tests, bukan "nanti aja"

4. **Communication is Key** - Jika ada blocker/pertanyaan, tanya segera

5. **Quality over Speed** - Better slow & correct than fast & wrong

---

## 🎯 Definition of Done

Feature dianggap DONE jika:

- [ ] Code implemented sesuai PRD
- [ ] Unit tests written & passing
- [ ] Integration tests passing (jika applicable)
- [ ] Manual testing completed
- [ ] Code reviewed (jika ada reviewer)
- [ ] Documentation updated
- [ ] No compiler warnings/errors
- [ ] API contract followed (jika applicable)
- [ ] Performance acceptable

---

**Let's build something great! 🚀**

**Remember**: Ini bukan cuma project kuliah, ini sistem yang bisa menyelamatkan nyawa saat bencana terjadi. Quality matters! 💪
