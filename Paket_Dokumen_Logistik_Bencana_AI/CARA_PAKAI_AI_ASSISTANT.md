# 🤖 CARA PAKAI AI ASSISTANT UNTUK EKSEKUSI PROYEK

> **Purpose:** Panduan menggunakan AI (Kiro, Claude, ChatGPT, Cursor, dll) untuk mengeksekusi dokumentasi ini dengan efektif
> **Target:** Fikrul (Backend), Terik (Frontend), Ronal (AI Service)
> **Result:** AI akan baca dokumentasi dan generate code yang sesuai spec

---

## 🎯 Konsep: AI Assistant Sebagai Co-Developer

**AI Assistant BUKAN menggantikan kamu, tapi membantu:**
- ✅ Generate boilerplate code cepat
- ✅ Implementasi sesuai spec dokumentasi
- ✅ Fix bugs dan error
- ✅ Refactor code
- ✅ Write tests

**TAPI kamu tetap harus:**
- ✅ Understand logic sistem
- ✅ Review code yang di-generate AI
- ✅ Test & verify fitur jalan
- ✅ Make architectural decisions

---

## 📋 AI Assistant yang Direkomendasikan

### 1. **Kiro AI** (Recommended - Best for this project)
**Kenapa:**
- Sudah ada steering files di `.kiro/steering/`
- Context window besar (200K tokens)
- Bisa baca multiple files sekaligus
- Integrated dengan VS Code

**Setup:**
1. Buka Kiro IDE (atau VS Code + Kiro extension)
2. Steering files akan auto-load:
   - `00-project-prd.md`
   - `01-backend-guidelines.md` (untuk Fikrul)
   - `02-frontend-guidelines.md` (untuk Terik)
   - `03-ai-service-guidelines.md` (untuk Ronal)

**Cara Pakai:**
```
# Di Kiro chat:
"Baca file Paket_Dokumen_Logistik_Bencana_AI/API_ENDPOINTS_COMPLETE.md 
dan implementasikan endpoint POST /auth/register sesuai spec"

# Kiro akan:
1. Baca file API_ENDPOINTS_COMPLETE.md
2. Lihat spec endpoint register (request/response/validation)
3. Generate Laravel controller code
4. Create migration jika perlu
5. Add routes
```

---

### 2. **Cursor AI** (Good alternative)
**Kenapa:**
- Built-in to IDE
- Quick edits
- Context aware

**Cara Pakai:**
```
# Cmd+K atau Ctrl+K, lalu:
"@docs Paket_Dokumen_Logistik_Bencana_AI/API_ENDPOINTS_COMPLETE.md
Implement POST /auth/register endpoint"
```

---

### 3. **Claude.ai / ChatGPT** (Web-based)
**Kenapa:**
- Accessible dari browser
- Large context window (Claude 200K)
- Good for planning & troubleshooting

**Cara Pakai:**
1. Upload file dokumentasi (PDF atau copy-paste markdown)
2. Ask specific questions
3. Copy-paste code results

---

## 🚀 WORKFLOW: AI-ASSISTED DEVELOPMENT

### For Fikrul (Backend - Laravel)

#### Week 1 Task 1: Implement Auth Endpoints

**Step 1: Provide Context to AI**

```
Halo, saya sedang develop backend Laravel untuk sistem logistik bencana AI.

Saya punya dokumentasi lengkap di:
- API_ENDPOINTS_COMPLETE.md (berisi 43 endpoints dengan spec lengkap)
- SPEC_LENGKAP_100_PERSEN_EXECUTABLE.md (database schema, business logic)

Tolong baca file API_ENDPOINTS_COMPLETE.md section "Authentication Endpoints".

Saya mau implement endpoint POST /auth/register sesuai spec yang ada di dokumentasi tersebut.

Tech stack:
- Laravel 13
- Laravel Sanctum untuk authentication
- MySQL database

Tolong generate:
1. Migration untuk users table (jika belum ada)
2. User model dengan relationships
3. AuthController dengan method register
4. Validation rules sesuai spec
5. Routes untuk API
6. Response format sesuai spec dokumentasi
```

**Step 2: Review Generated Code**

AI akan generate code, **REVIEW DULU:**
- ✅ Apakah sesuai spec di dokumentasi?
- ✅ Apakah validation rules lengkap?
- ✅ Apakah response format sesuai?
- ✅ Apakah error handling ada?

**Step 3: Test**

```bash
# Start server
php artisan serve

# Test dengan Postman atau curl
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test User",
    "email": "test@example.com",
    "password": "password123",
    "password_confirmation": "password123"
  }'
```

**Step 4: Iterate jika ada error**

```
AI, ada error saat test endpoint register:
[paste error message]

Tolong fix berdasarkan error ini dan pastikan sesuai spec di API_ENDPOINTS_COMPLETE.md
```

---

#### Week 1 Task 2: Implement Login Endpoint

**Prompt untuk AI:**

```
Sekarang implement endpoint POST /auth/login.

Referensi spec di API_ENDPOINTS_COMPLETE.md section "POST /auth/login".

Requirements:
- Validate email & password
- Check credentials dengan bcrypt
- Generate Sanctum token
- Return user data + token sesuai spec
- Handle error "Invalid credentials" dengan status 401

Generate code untuk AuthController method login() dan test cases.
```

---

#### Week 2 Task: Implement Disaster Management

**Prompt untuk AI:**

```
Saya mau implement CRUD untuk Disasters.

Context:
1. Baca SPEC_LENGKAP_100_PERSEN_EXECUTABLE.md section "Database Schema" untuk tabel disasters
2. Baca API_ENDPOINTS_COMPLETE.md section "Disaster Management Endpoints" untuk semua API spec

Generate:
1. Migration untuk disasters table (dengan semua kolom sesuai spec)
2. Disaster model dengan:
   - Fillable fields
   - Casts untuk JSON fields
   - Relationships (hasMany photos, hasOne assessment)
3. DisasterController dengan methods:
   - index() - list dengan pagination & filter
   - store() - create disaster
   - show() - detail disaster
   - update() - update disaster
   - destroy() - soft delete
4. Routes untuk semua endpoints
5. Request validation classes (StoreDisasterRequest, UpdateDisasterRequest)

Pastikan semua sesuai spec dokumentasi!
```

---

### For Terik (Frontend - Expo)

#### Week 1 Task 1: Setup Project & Theme

**Prompt untuk AI:**

```
Saya mau setup Expo project untuk sistem logistik bencana AI.

Context:
1. Baca UI_UX_DESIGN_SYSTEM.md untuk design system lengkap (colors, typography, components)
2. Tech stack: Expo SDK 51, React Native Paper, TypeScript

Generate:
1. Project structure folder:
   src/
   ├── screens/
   ├── components/
   ├── services/
   ├── theme/
   ├── types/
   └── navigation/

2. theme/index.ts dengan:
   - Color palette dari UI_UX_DESIGN_SYSTEM.md
   - Typography settings
   - React Native Paper theme config

3. App.tsx dengan PaperProvider setup

Pastikan theme sesuai dengan spec di UI_UX_DESIGN_SYSTEM.md!
```

---

#### Week 1 Task 2: Implement Login Screen

**Prompt untuk AI:**

```
Implement Login Screen untuk mobile app.

Referensi:
1. UI_UX_DESIGN_SYSTEM.md section "Screen Layouts > 1. Login Screen" untuk design mockup
2. API_ENDPOINTS_COMPLETE.md section "POST /auth/login" untuk API integration

Generate:
1. screens/LoginScreen.tsx dengan:
   - Layout sesuai mockup di UI_UX_DESIGN_SYSTEM.md
   - Input fields: email, password
   - Password visibility toggle
   - Login button (primary)
   - Register button (secondary)
   - Guest access option
   - Error handling & loading states

2. services/authService.ts dengan:
   - login() function yang call API POST /auth/login
   - Store token ke AsyncStorage
   - Return user data

3. Navigation setup ke Dashboard setelah login success

Style harus sesuai design system: colors, typography, spacing dari UI_UX_DESIGN_SYSTEM.md!
```

---

#### Week 2 Task: Implement Dashboard

**Prompt untuk AI:**

```
Implement Dashboard Screen untuk role Coordinator.

Referensi:
1. UI_UX_DESIGN_SYSTEM.md section "2. Dashboard (Coordinator)" untuk layout mockup
2. API_ENDPOINTS_COMPLETE.md untuk API calls
3. PENJELASAN_SISTEM_NARRATIVE.md untuk understand coordinator workflow

Generate:
1. screens/DashboardScreen.tsx dengan:
   - Header: greeting, role, region
   - Stats cards (4 metrics: Pending, Active, Complete, New)
   - Priority Disasters section (sorted by AI score)
   - Active Deliveries section
   - Bottom navigation

2. components/DisasterCard.tsx:
   - Gunakan code example dari UI_UX_DESIGN_SYSTEM.md
   - Display: priority score, type icon, metadata, actions
   - Sesuai design system (colors, typography)

3. API integration:
   - GET /disasters (fetch disasters sorted by priority)
   - GET /deliveries/active (fetch active deliveries)
   - GET /dashboard/stats (fetch metrics)

Design HARUS match mockup di UI_UX_DESIGN_SYSTEM.md!
```

---

### For Ronal (AI Service - Python)

#### Week 1 Task 1: Setup FastAPI Project

**Prompt untuk AI:**

```
Setup FastAPI project untuk AI Service.

Context:
1. Baca SPEC_LENGKAP_100_PERSEN_EXECUTABLE.md section "Fitur AI Detail" untuk 3 algorithms
2. Baca API_ENDPOINTS_COMPLETE.md section "AI Service Endpoints"

Generate:
1. Project structure:
   app/
   ├── main.py
   ├── routers/
   │   ├── priority.py
   │   └── optimization.py
   ├── algorithms/
   │   ├── priority_scorer.py
   │   └── route_optimizer.py
   ├── models/
   │   └── schemas.py
   └── config.py

2. main.py dengan:
   - FastAPI app initialization
   - CORS middleware
   - Router registration
   - Health check endpoint

3. requirements.txt dengan semua dependencies

4. Dockerfile untuk deployment
```

---

#### Week 1 Task 2: Implement Priority Scoring

**Prompt untuk AI:**

```
Implement Priority Scoring algorithm.

Referensi LENGKAP:
Baca SPEC_LENGKAP_100_PERSEN_EXECUTABLE.md section "5.1 Priority Scoring" yang berisi:
- Formula lengkap
- Pseudocode
- Input/output format
- Performance requirements (<100ms)

Generate:
1. algorithms/priority_scorer.py dengan:
   - Implementasi formula sesuai spec dokumentasi
   - Normalization functions
   - Adjustments untuk casualties, access difficulty
   - Return format: score (0-100), rank, breakdown

2. routers/priority.py dengan:
   - POST endpoint /ai/calculate-priority
   - Request/response sesuai spec di API_ENDPOINTS_COMPLETE.md
   - Validation dengan Pydantic
   - Error handling

3. Unit tests untuk algorithm (pytest)

PENTING: Ikuti EXACT formula dan logic dari dokumentasi!
```

---

## 📚 BEST PRACTICES: WORKING WITH AI

### ✅ DO's:

1. **Be Specific dengan References**
   ```
   ❌ BAD: "Buatin endpoint register"
   
   ✅ GOOD: "Implement endpoint POST /auth/register sesuai spec di 
   file API_ENDPOINTS_COMPLETE.md baris 20-80. Include validation, 
   error handling, dan response format yang exact seperti di spec."
   ```

2. **Provide Complete Context**
   - Mention file names yang relevan
   - Copy-paste spec jika perlu
   - Explain tech stack
   - Share error messages lengkap

3. **Review & Test Generated Code**
   - Jangan langsung copy-paste tanpa baca
   - Understand logicnya
   - Test di local
   - Check sesuai spec

4. **Iterate & Refine**
   ```
   "AI, code yang tadi generate punya issue:
   1. Validation untuk phone number kurang
   2. Response format tidak sesuai spec (missing 'success' field)
   
   Tolong fix berdasarkan spec di API_ENDPOINTS_COMPLETE.md"
   ```

5. **Ask for Explanation**
   ```
   "Explain kenapa kamu pakai Sanctum token di-return sebagai plain text, 
   bukan di-hash. Apakah ini sesuai best practice?"
   ```

---

### ❌ DON'Ts:

1. **Jangan Vague**
   ```
   ❌ "Buatin backend"
   ❌ "Implementasikan fitur disaster"
   ❌ "Fix error"
   ```

2. **Jangan Skip Documentation**
   - AI perlu context dari dokumentasi
   - Tanpa dokumentasi, AI akan generate generic code (AI slop)
   - **ALWAYS reference documentation files**

3. **Jangan Blind Trust**
   - AI bisa salah
   - AI bisa miss details
   - AI bisa generate insecure code
   - **ALWAYS review & test**

4. **Jangan Skip Testing**
   - Generated code perlu di-test
   - Edge cases perlu di-verify
   - Performance perlu di-measure

---

## 🎯 TEMPLATE PROMPTS

### Template 1: Implement Feature

```
Task: Implement [feature name]

Context:
1. Project: [Backend Laravel / Frontend Expo / AI Service Python]
2. Documentation: 
   - [File 1]: Section [section name] - [what it contains]
   - [File 2]: Section [section name] - [what it contains]

Requirements from Documentation:
- [Requirement 1 from spec]
- [Requirement 2 from spec]
- [Requirement 3 from spec]

Tech Stack:
- [Framework & version]
- [Libraries]
- [Database]

Generate:
1. [Component/Controller/Service] with [methods]
2. [Tests] for [scenarios]
3. [Additional files needed]

Acceptance Criteria:
- Must follow spec exactly in [file name]
- Must handle [error cases]
- Must return [response format]
- Performance: [requirement]
```

---

### Template 2: Debug & Fix

```
Issue: [Describe the problem]

Code:
```[language]
[paste problematic code]
```

Error Message:
```
[paste exact error]
```

Expected Behavior (from spec):
[paste spec from documentation]

Context:
- File: [filename]
- Documentation reference: [file and section]

Please:
1. Identify root cause
2. Explain why error occurs
3. Provide fixed code
4. Ensure fix aligns with spec in [documentation file]
```

---

### Template 3: Review & Refactor

```
Please review this code for:
1. Compliance with spec in [documentation file, section]
2. Best practices for [Laravel/React Native/Python]
3. Security issues
4. Performance optimizations
5. Code readability

Code:
```[language]
[paste code]
```

Specification:
[paste relevant spec from documentation]

Provide:
1. Issues found
2. Recommended changes
3. Refactored code
```

---

## 📋 CHECKLIST: AI-ASSISTED DEVELOPMENT

### Before Coding
- [ ] Identify file dokumentasi yang relevan
- [ ] Read spec untuk fitur yang mau dibuat
- [ ] Understand business logic & requirements
- [ ] Prepare prompt dengan context lengkap

### During Coding
- [ ] Provide AI dengan reference ke dokumentasi
- [ ] Review generated code line by line
- [ ] Verify sesuai spec dokumentasi
- [ ] Test di local environment
- [ ] Ask AI to explain unclear parts

### After Coding
- [ ] Run all tests
- [ ] Check performance requirements
- [ ] Verify API contracts (request/response)
- [ ] Review security implications
- [ ] Commit dengan clear message

---

## 🎓 CONTOH REAL: Fikrul Implement Auth

### Conversation dengan Kiro AI:

**Fikrul:**
```
Halo Kiro, saya Fikrul yang handle backend Laravel untuk proyek logistik bencana.

Saya mau mulai implement authentication endpoints. 

Tolong baca file:
Paket_Dokumen_Logistik_Bencana_AI/API_ENDPOINTS_COMPLETE.md

Dan implement endpoint POST /auth/register sesuai spec yang ada di file tersebut.

Tech stack:
- Laravel 13
- Laravel Sanctum
- SQLite untuk dev

Generate migration, model, controller, routes, dan validation.
```

**Kiro AI:**
```
Baik Fikrul, saya sudah baca API_ENDPOINTS_COMPLETE.md.

Saya lihat spec untuk POST /auth/register di baris 20-65:
- Request: name, email, password, password_confirmation, phone (optional), role (optional), region (optional)
- Validation: email unique, password min 8 chars, confirmed
- Response: user object + token

Saya akan generate:
1. Migration untuk users table
2. User model
3. AuthController dengan register method
4. Routes
5. RegisterRequest untuk validation

[... Kiro generates code ...]

Code sudah sesuai spec. Silakan test dengan:
php artisan migrate
php artisan serve

Lalu POST ke http://localhost:8000/api/auth/register
```

**Fikrul test, ada error:**
```
Kiro, waktu test ada error:
"SQLSTATE[42S02]: Base table or view not found: 'personal_access_tokens'"

Sepertinya Sanctum table belum ada.
```

**Kiro AI:**
```
Ah iya, Sanctum perlu setup dulu. Run:
php artisan vendor:publish --provider="Laravel\Sanctum\SanctumServiceProvider"
php artisan migrate

Ini akan create personal_access_tokens table untuk Sanctum tokens.
```

**Fikrul:**
```
OK sudah jalan! Sekarang implement POST /auth/login sesuai spec di file yang sama.
```

**Kiro AI:**
```
Baik, saya implement login endpoint sesuai spec baris 68-95...
[... generates login code ...]
```

---

## ✅ KESIMPULAN

### Dengan AI Assistant + Dokumentasi Lengkap = Fast Development! 🚀

**Workflow:**
1. 📖 Baca dokumentasi (understand requirements)
2. 🤖 Provide context ke AI (reference files)
3. 💻 AI generate code (sesuai spec)
4. 👀 Review code (verify correctness)
5. 🧪 Test & iterate (fix issues)
6. ✅ Commit (merge to repo)

**Expected Speed:**
- Tanpa AI: 1 endpoint = 2-3 jam
- Dengan AI: 1 endpoint = 30-60 menit
- **3-4x faster!**

**Tapi ingat:**
- AI adalah **tool**, bukan pengganti otak
- Dokumentasi adalah **source of truth**
- Kamu tetap **owner** dari code quality

---

## 📞 UNTUK PERTANYAAN

Jika AI generate code yang:
- ❓ Tidak sesuai spec → Point AI ke dokumentasi yang benar
- ❓ Ada bug → Provide error message, ask to fix
- ❓ Tidak optimal → Ask for refactor with explanation
- ❓ Tidak jelas → Ask for explanation & better comments

**AI Assistant siap membantu 24/7, manfaatkan sebaik-baiknya!** 🤖✨

---

**Last Updated:** 29 Desember 2026  
**Status:** ✅ Ready untuk AI-Assisted Development  
**Next:** Start coding dengan AI sebagai co-developer! 🚀
