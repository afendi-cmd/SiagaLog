# 🔀 GIT WORKFLOW STRATEGY - Menghindari Konflik

> **Purpose:** Strategi Git untuk 3 developers (Fikrul, Terik, Ronal) working parallel tanpa bentrok
> **Goal:** No merge conflicts, smooth collaboration, organized commits
> **Date:** 29 Desember 2026

---

## 🎯 TLDR: Strategi Utama

### ✅ PARALLEL WORK (Recommended)

**Semua tim kerja BERSAMAAN, tapi di folder berbeda:**

```
Tamobile/
├── backend/           ← FIKRUL (Laravel)
├── frontend/          ← TERIK (Expo)
├── ai-service/        ← RONAL (Python)
└── docs/              ← Shared documentation
```

**Keuntungan:**
- ✅ **NO merge conflicts** (folder berbeda)
- ✅ **Faster development** (parallel, bukan sequential)
- ✅ **Independent testing** (masing-masing bisa test sendiri)
- ✅ **Realistic workflow** (seperti team real-world)

**Timeline:**
- Week 1-12: **Semua kerja bersamaan**
- Integration: Week 4, 8, 12 (sync points)

---

## 🚫 BUKAN Sequential (Tidak Efisien)

```
❌ BAD:
Week 1-4: Fikrul selesai backend 100%
Week 5-8: Terik mulai frontend (tunggu backend)
Week 9-12: Ronal mulai AI (tunggu semua)

Total: 12 minggu
```

**Masalah:**
- Terik idle 4 minggu (tunggu Fikrul)
- Ronal idle 8 minggu (tunggu semua)
- Tidak realistic (team real gak gini)
- Waste time!

---

## ✅ BEST: Parallel + Sync Points

```
✅ GOOD:
Week 1-12: SEMUA kerja parallel di folder masing-masing

Sync Points (Integration):
- Week 1 End: Setup semua environment + first commit
- Week 4: Backend Auth + Frontend Login + AI Priority (integration test)
- Week 8: Backend Delivery + Frontend GPS + AI Route (integration test)
- Week 12: Final integration + testing

Total: 12 minggu, tapi 3x output!
```

---

## 📂 Folder Structure & Ownership

### Repository Structure:

```
Tamobile/
├── .git/                              # Git repository
├── .gitignore                         # Ignore rules
├── README.md                          # Project overview
│
├── backend/                           # 🔵 FIKRUL ZONE
│   ├── app/
│   ├── database/
│   ├── routes/
│   ├── .env.example
│   ├── composer.json
│   └── ...
│
├── frontend/                          # 🟢 TERIK ZONE
│   ├── src/
│   ├── App.tsx
│   ├── package.json
│   ├── .env.example
│   └── ...
│
├── ai-service/                        # 🟡 RONAL ZONE
│   ├── app/
│   ├── requirements.txt
│   ├── Dockerfile
│   ├── .env.example
│   └── ...
│
├── Paket_Dokumen_Logistik_Bencana_AI/ # 📚 SHARED (Read-only after Week 1)
│   ├── MULAI_DARI_SINI.md
│   ├── API_ENDPOINTS_COMPLETE.md
│   └── ...
│
└── .kiro/                             # 🤖 SHARED (Kiro settings)
    └── steering/
```

### Ownership Rules:

| Folder | Owner | Others Can |
|--------|-------|------------|
| `backend/` | **Fikrul** | Read-only (don't edit!) |
| `frontend/` | **Terik** | Read-only (don't edit!) |
| `ai-service/` | **Ronal** | Read-only (don't edit!) |
| `Paket_Dokumen_*/` | **Shared** | Read-only (reference) |
| `README.md` | **Shared** | Edit with coordination |

**Rule #1:** Jangan edit folder orang lain! → No conflicts! ✅

---

## 🌿 Branch Strategy

### Main Branches:

```
main (or master)
├── dev                    # Development branch (integrate here first)
│   ├── backend-dev        # Fikrul's branch
│   ├── frontend-dev       # Terik's branch
│   └── ai-service-dev     # Ronal's branch
```

### Workflow:

```
1. Fikrul:
   - Create branch: backend-dev (from dev)
   - Work on backend/
   - Commit & push to backend-dev
   - Merge to dev when stable

2. Terik:
   - Create branch: frontend-dev (from dev)
   - Work on frontend/
   - Commit & push to frontend-dev
   - Merge to dev when stable

3. Ronal:
   - Create branch: ai-service-dev (from dev)
   - Work on ai-service/
   - Commit & push to ai-service-dev
   - Merge to dev when stable

4. Integration Points (Week 4, 8, 12):
   - All merge to dev
   - Test integration
   - Fix conflicts (should be minimal!)
   - Merge dev to main
```

---

## 🔄 Git Commands - Step by Step

### Initial Setup (Week 1, Day 1 - Semua Team)

```bash
# 1. Clone repository
git clone https://github.com/YOUR_USERNAME/Tamobile.git
cd Tamobile

# 2. Create dev branch (jika belum ada)
git checkout -b dev

# 3. Push dev branch
git push -u origin dev
```

---

### Fikrul (Backend Developer)

#### Setup Branch:
```bash
# From dev branch
git checkout dev
git pull origin dev

# Create backend-dev branch
git checkout -b backend-dev

# Push branch to remote
git push -u origin backend-dev
```

#### Daily Workflow:
```bash
# Start of day: Get latest from dev
git checkout dev
git pull origin dev
git checkout backend-dev
git merge dev  # Merge latest dev to your branch

# Work on backend/ folder
# ... make changes ...

# Check status
git status

# Add changes (ONLY backend/ folder)
git add backend/

# Commit with clear message
git commit -m "feat(backend): implement auth register endpoint

- Add RegisterController with validation
- Add Sanctum token generation
- Add unit tests for register
- Closes #1"

# Push to your branch
git push origin backend-dev
```

#### Integration Day (Week 4, 8, 12):
```bash
# 1. Make sure your branch is clean
git status

# 2. Get latest dev
git checkout dev
git pull origin dev

# 3. Merge your branch to dev
git merge backend-dev

# 4. Test integration locally
php artisan serve
# ... test with frontend & AI ...

# 5. Push dev if all good
git push origin dev

# 6. Back to your branch
git checkout backend-dev
```

---

### Terik (Frontend Developer)

#### Setup Branch:
```bash
git checkout dev
git pull origin dev
git checkout -b frontend-dev
git push -u origin frontend-dev
```

#### Daily Workflow:
```bash
# Start of day
git checkout dev
git pull origin dev
git checkout frontend-dev
git merge dev

# Work on frontend/ folder
# ... make changes ...

# Add & commit (ONLY frontend/)
git add frontend/
git commit -m "feat(frontend): implement login screen

- Add LoginScreen with React Native Paper
- Integrate with auth API
- Add form validation
- Add loading states
- Closes #2"

# Push
git push origin frontend-dev
```

#### Integration Day:
```bash
# Same as Fikrul, but for frontend-dev branch
git checkout dev
git pull origin dev
git merge frontend-dev
# Test integration
git push origin dev
git checkout frontend-dev
```

---

### Ronal (AI Service Developer)

#### Setup Branch:
```bash
git checkout dev
git pull origin dev
git checkout -b ai-service-dev
git push -u origin ai-service-dev
```

#### Daily Workflow:
```bash
# Start of day
git checkout dev
git pull origin dev
git checkout ai-service-dev
git merge dev

# Work on ai-service/ folder
# ... make changes ...

# Add & commit (ONLY ai-service/)
git add ai-service/
git commit -m "feat(ai): implement priority scoring algorithm

- Add priority_scorer.py with weighted formula
- Add unit tests for edge cases
- Performance: <100ms for 1000 calculations
- Closes #3"

# Push
git push origin ai-service-dev
```

#### Integration Day:
```bash
# Same workflow
git checkout dev
git pull origin dev
git merge ai-service-dev
# Test integration
git push origin dev
git checkout ai-service-dev
```

---

## 📅 Timeline dengan Sync Points

### Week 1: Initial Setup
**All Teams (Parallel):**
- Day 1: Clone repo, create branches
- Day 2-7: Setup environments (Laravel/Expo/Python)
- **Sync Point (Day 7):**
  - Fikrul: Merge backend setup to dev
  - Terik: Merge frontend setup to dev
  - Ronal: Merge AI service setup to dev
  - Test: All services can run locally
  - Merge dev → main

### Week 2-3: Foundation Features
**Fikrul (backend-dev):**
- Week 2: Auth API (register, login, logout, me)
- Week 3: User Management API

**Terik (frontend-dev):**
- Week 2: Login/Register screens
- Week 3: Dashboard layout

**Ronal (ai-service-dev):**
- Week 2-3: Priority Scoring algorithm + API

**Sync Point (Week 3 End):**
- Integration test: Login from mobile → Backend → Return token
- Merge all to dev → main

### Week 4-6: Core Features
**Fikrul:**
- Week 4: Disaster Management API
- Week 5: Warehouse API
- Week 6: Delivery API (basic)

**Terik:**
- Week 4: Disaster list & detail screens
- Week 5: Maps integration
- Week 6: Driver delivery screens

**Ronal:**
- Week 4-6: Route Optimization (OR-Tools VRP)

**Sync Point (Week 6 End):**
- Integration test: Full disaster flow (report → approve → assign → deliver)
- Merge all to dev → main

### Week 7-9: Advanced Features
**Fikrul:**
- Week 7: Delivery status updates + GPS tracking
- Week 8: Notifications API
- Week 9: Analytics & reports

**Terik:**
- Week 7: Real-time GPS tracking UI
- Week 8: Notifications UI
- Week 9: Dashboard analytics

**Ronal:**
- Week 7-8: Demand Forecasting
- Week 9: Performance optimization

**Sync Point (Week 9 End):**
- Integration test: All features working end-to-end
- Merge all to dev → main

### Week 10-12: Testing & Polish
**All Teams (Parallel):**
- Week 10: Bug fixes & edge cases
- Week 11: UI/UX polish & performance
- Week 12: Final testing & deployment prep

**Final Sync (Week 12):**
- Full system integration test
- Fix all bugs
- Merge dev → main (production release)

---

## 🛡️ Menghindari Konflik

### Rule 1: Stay in Your Folder
```bash
✅ GOOD (Fikrul):
git add backend/
git commit -m "..."

❌ BAD (Fikrul):
git add .  # DON'T! This adds ALL folders including frontend/ai-service
```

### Rule 2: Descriptive Commit Messages
```bash
✅ GOOD:
git commit -m "feat(backend): implement disaster CRUD endpoints

- Add DisasterController with index, store, show, update, destroy
- Add DisasterRequest for validation
- Add unit tests for all methods
- API docs: API_ENDPOINTS_COMPLETE.md lines 120-250
- Closes #15"

❌ BAD:
git commit -m "update"  # What? Where? Why?
git commit -m "fix bug"  # Which bug?
```

**Format:**
```
<type>(<scope>): <subject>

<body (optional)>

<footer (optional)>
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation
- `style`: Formatting (no code change)
- `refactor`: Code refactor
- `test`: Adding tests
- `chore`: Maintenance

**Scopes:**
- `backend`, `frontend`, `ai`, `docs`

### Rule 3: Pull Before Push
```bash
# Always pull latest before push
git pull origin backend-dev
# Resolve conflicts if any
git push origin backend-dev
```

### Rule 4: Communicate Before Big Changes
If you need to edit shared files (README.md, .gitignore), coordinate:
```
# In group chat:
"Fikrul: Mau update README.md tambah setup instructions backend. 
Terik/Ronal ada yang lagi edit README?"

# Wait for confirmation
# Then edit & push
```

---

## 🚨 Handling Merge Conflicts (Jika Terjadi)

### Scenario: Conflict di Shared File

```bash
# Example: Both edit README.md
git pull origin dev

# Git says: CONFLICT in README.md

# 1. Open README.md, cari markers:
<<<<<<< HEAD
Your changes
=======
Their changes
>>>>>>> origin/dev

# 2. Resolve manually (keep both atau choose one)
# 3. Remove markers (<<<, ===, >>>)

# 4. Add resolved file
git add README.md

# 5. Commit
git commit -m "merge: resolve README.md conflict"

# 6. Push
git push origin dev
```

### Prevention:
- ✅ Each team stays in own folder
- ✅ Coordinate before editing shared files
- ✅ Sync points scheduled (Week 4, 8, 12)

---

## 📊 Commit Frequency Guidelines

### Fikrul (Backend):
```
Day 1: Setup Laravel + migrations → Commit
Day 2: Auth register endpoint → Commit
Day 3: Auth login endpoint → Commit
Day 4: Auth logout + me → Commit
Day 5: Unit tests → Commit
```

**Frequency:** 1-2 commits per day (per feature/endpoint)

### Terik (Frontend):
```
Day 1: Setup Expo + theme → Commit
Day 2: Login screen UI → Commit
Day 3: Login API integration → Commit
Day 4: Register screen → Commit
Day 5: Navigation setup → Commit
```

**Frequency:** 1-2 commits per day (per screen/feature)

### Ronal (AI Service):
```
Day 1-2: Setup FastAPI + structure → Commit
Day 3-4: Priority scoring algorithm → Commit
Day 5: API endpoint + tests → Commit
Day 6-7: Optimization & docs → Commit
```

**Frequency:** 1 commit per 1-2 days (per algorithm milestone)

---

## ✅ Integration Testing Schedule

### Week 4 Integration Test (First Big Test):

**Before Integration Day:**
- Fikrul: Backend Auth + Disasters API ready
- Terik: Frontend Login + Dashboard ready
- Ronal: AI Priority Scoring ready

**Integration Day Steps:**

```bash
# 1. All merge to dev (each in their branch)
# Fikrul:
git checkout dev
git pull origin dev
git merge backend-dev
git push origin dev

# Terik:
git checkout dev
git pull origin dev
git merge frontend-dev
git push origin dev

# Ronal:
git checkout dev
git pull origin dev
git merge ai-service-dev
git push origin dev

# 2. All pull latest dev
git checkout dev
git pull origin dev

# 3. Run all services locally
# Terminal 1 (Fikrul): 
cd backend && php artisan serve

# Terminal 2 (Ronal):
cd ai-service && uvicorn app.main:app --reload --port 8001

# Terminal 3 (Terik):
cd frontend && npx expo start

# 4. Test end-to-end flow:
# - Register user
# - Login
# - View dashboard
# - Create disaster
# - Calculate priority (AI)
# - Verify priority score displayed

# 5. If all pass:
git checkout main
git merge dev
git push origin main

# 6. Celebrate! 🎉
```

---

## 🎯 Daily Standup (Recommended)

**Time:** Every day, 15 minutes (morning atau sore)

**Format:**
```
Fikrul:
- Yesterday: Implemented auth register endpoint
- Today: Will implement login endpoint
- Blockers: None

Terik:
- Yesterday: Setup Expo project + theme
- Today: Will implement login screen UI
- Blockers: Waiting for auth API (Fikrul Day 3)

Ronal:
- Yesterday: Setup FastAPI structure
- Today: Will implement priority scoring formula
- Blockers: None
```

**Purpose:**
- Share progress
- Identify blockers early
- Coordinate integration points
- Keep everyone aligned

---

## 🔧 Tools untuk Collaboration

### 1. GitHub Issues (Task Management)
```
Issue #1: Implement Auth Register Endpoint
Assignee: Fikrul
Labels: backend, auth, week-1
Description: Implement POST /auth/register sesuai spec...

Issue #2: Implement Login Screen
Assignee: Terik
Labels: frontend, auth, week-1
Description: Implement login screen sesuai UI_UX_DESIGN_SYSTEM.md...

Issue #3: Implement Priority Scoring
Assignee: Ronal
Labels: ai, algorithm, week-1
Description: Implement priority scoring sesuai SPEC...
```

### 2. GitHub Projects (Kanban Board)
```
Columns:
- To Do (Week plan)
- In Progress (Currently working)
- Review (Need testing)
- Done (Completed)

Cards:
- Drag Issue #1 from "To Do" to "In Progress" when start
- Drag to "Done" when complete
```

### 3. GitHub Pull Requests (Code Review)
```bash
# Instead of direct merge to dev, use PR:

# 1. Push to your branch
git push origin backend-dev

# 2. Create PR on GitHub:
Title: feat(backend): implement auth endpoints
Description:
- Implemented register, login, logout, me
- All tests passing
- Ready for integration

Reviewers: @terik @ronal

# 3. Wait for approval
# 4. Merge PR to dev
```

---

## 📋 Checklist Sebelum Push

### Before Every Push:

- [ ] Code compiles/runs without errors
- [ ] Tests passing (jika ada)
- [ ] Only add files from your folder (backend/ or frontend/ or ai-service/)
- [ ] Commit message descriptive
- [ ] Pull latest from dev branch
- [ ] No conflicts

### Before Integration (Week 4, 8, 12):

- [ ] All features completed for this milestone
- [ ] Local testing passed
- [ ] API contracts verified (request/response match spec)
- [ ] No hardcoded values (use .env)
- [ ] Code documented (comments untuk complex logic)
- [ ] Ready to demo

---

## ✅ Summary: Strategi Git

### Work Style: **PARALLEL** ✅
- Fikrul, Terik, Ronal work **bersamaan**
- Each in **own folder** (no conflicts)
- **Sync points** Week 4, 8, 12 (integration)

### Branch Strategy:
```
main
└── dev
    ├── backend-dev (Fikrul)
    ├── frontend-dev (Terik)
    └── ai-service-dev (Ronal)
```

### Daily Workflow:
1. Pull latest dev
2. Work on own folder
3. Commit & push to own branch
4. Integration days: merge to dev

### Commit Format:
```
<type>(<scope>): <subject>

feat(backend): implement auth register
fix(frontend): fix login validation error
docs(ai): add priority scoring algorithm docs
```

### Avoid Conflicts:
- ✅ Stay in your folder
- ✅ Descriptive commits
- ✅ Pull before push
- ✅ Communicate for shared files

---

**Result: Smooth collaboration, no conflicts, faster development! 🚀**

---

**Last Updated:** 29 Desember 2026  
**Status:** ✅ Ready for Team Collaboration  
**Next:** Follow this workflow from Week 1!

