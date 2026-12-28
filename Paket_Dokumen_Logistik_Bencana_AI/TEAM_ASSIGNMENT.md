# 👥 TEAM ASSIGNMENT & RESPONSIBILITIES

> **Project**: Sistem Logistik Bencana AI  
> **Duration**: 12 Weeks  
> **Last Updated**: 29 Desember 2026

---

## 🎯 Team Structure

### **Backend Team** 🔧
**Member**: Fikrul  
**Role**: Backend Developer  
**Tech Stack**: Laravel 13, MySQL, Sanctum  
**Prompt Range**: B1-B10

**Primary Responsibilities**:
- RESTful API Development (40+ endpoints)
- Database design & migrations (10 tables)
- Authentication & authorization (Laravel Sanctum)
- Business logic implementation
- Integration dengan AI Service
- API documentation & testing

**Weekly Time Commitment**: 20-25 hours

**Key Deliverables**:
- Week 2: Auth APIs working
- Week 4: Disaster management complete
- Week 6: Delivery management complete
- Week 8: All APIs tested & documented

---

### **Frontend Team** 📱
**Member**: Terik  
**Role**: Mobile Developer  
**Tech Stack**: Expo, React Native, TypeScript  
**Prompt Range**: F1-F10

**Primary Responsibilities**:
- Mobile app UI/UX (15+ screens)
- State management (Zustand)
- API integration dengan backend
- Map integration (React Native Maps)
- Real-time GPS tracking
- Photo upload functionality
- Offline capability

**Weekly Time Commitment**: 20-25 hours

**Key Deliverables**:
- Week 2: Auth screens working
- Week 4: Disaster reporting complete
- Week 6: Delivery tracking complete
- Week 8: All screens polished & tested

---

### **AI Service Team** 🤖
**Member**: Ronal  
**Role**: AI/ML Developer  
**Tech Stack**: Python, FastAPI, OR-Tools  
**Prompt Range**: A1-A6

**Primary Responsibilities**:
- Priority scoring algorithm
- Route optimization (VRP solver)
- Demand forecasting (optional)
- FastAPI endpoints
- Performance optimization
- Algorithm testing & benchmarking
- Docker containerization

**Weekly Time Commitment**: 15-20 hours

**Key Deliverables**:
- Week 2: Priority scoring working
- Week 4: Route optimization basic
- Week 6: Full optimization with constraints
- Week 8: Production-ready & optimized

---

## 📋 Detailed Task Assignment

### **Fikrul (Backend)**

#### Week 1-2: Foundation
```bash
✅ Setup Laravel 13 project
✅ Configure database (SQLite dev, MySQL prod)
✅ Create all 10 migrations
✅ Setup Laravel Sanctum
✅ Implement Auth APIs:
   - POST /auth/register
   - POST /auth/login
   - POST /auth/logout
   - GET /auth/me
✅ User management APIs (5 endpoints)
✅ Unit tests for auth (70%+ coverage)
```

#### Week 3-4: Core Features
```bash
✅ Disaster management APIs (10+ endpoints)
✅ Photo upload integration (Cloudinary)
✅ Warehouse APIs (4 endpoints)
✅ Integration dengan AI priority service
✅ Notification system setup (Expo Push)
✅ Feature tests
```

#### Week 5-6: Advanced Features
```bash
✅ Delivery management APIs (12+ endpoints)
✅ GPS tracking endpoints
✅ Driver assignment logic
✅ Real-time status updates
✅ Dashboard statistics
✅ Report generation (PDF)
```

#### Week 7-8: Testing & Polish
```bash
✅ Integration testing
✅ Performance testing
✅ Bug fixes
✅ API documentation (Postman/Swagger)
✅ Code refactoring
```

---

### **Terik (Frontend)**

#### Week 1-2: Foundation
```bash
✅ Setup Expo project (SDK 51)
✅ Configure TypeScript
✅ Setup navigation (React Navigation)
✅ Setup state management (Zustand)
✅ Configure Axios + React Query
✅ Implement Auth screens:
   - LoginScreen
   - RegisterScreen
   - RoleSelectionScreen
✅ Token management (SecureStore)
```

#### Week 3-4: Core Features
```bash
✅ Reporter screens:
   - ReportDisasterScreen (with GPS)
   - PhotoUploadScreen
   - TrackStatusScreen
✅ Coordinator screens:
   - DashboardScreen
   - DisasterListScreen
   - DisasterMapScreen
   - ApprovalScreen
   - AssessmentScreen
✅ Map integration (React Native Maps)
```

#### Week 5-6: Advanced Features
```bash
✅ Coordinator screens:
   - RouteOptimizationScreen
   - DriverAssignmentScreen
   - MonitoringScreen (real-time)
✅ Driver screens:
   - AssignmentScreen
   - NavigationScreen
   - DeliveryScreen
   - PhotoUploadScreen
✅ Real-time GPS tracking
✅ Push notifications setup
```

#### Week 7-8: Testing & Polish
```bash
✅ Component testing
✅ Integration testing
✅ UI/UX polish
✅ Performance optimization
✅ Offline mode implementation
✅ Build APK/IPA
```

---

### **Ronal (AI Service)**

#### Week 1-2: Foundation
```bash
✅ Setup Python project (FastAPI)
✅ Install dependencies:
   - ortools
   - scikit-learn
   - fastapi
   - uvicorn
✅ Project structure setup
✅ Implement Priority Scoring:
   - Algorithm implementation
   - API endpoint: POST /ai/calculate-priority
   - Unit tests
   - Performance benchmarking (< 100ms)
```

#### Week 3-4: Route Optimization Part 1
```bash
✅ Study OR-Tools VRP
✅ Implement basic VRP solver:
   - Distance matrix calculation
   - Capacity constraints
   - Basic optimization
✅ API endpoint: POST /ai/optimize-route
✅ Test with 10-20 locations
✅ Handle edge cases
```

#### Week 5-6: Route Optimization Part 2
```bash
✅ Priority-weighted optimization
✅ Time window constraints
✅ Real road network (OSRM integration)
✅ Performance optimization:
   - 50 locations < 15s
   - 100 locations < 30s
✅ Fallback algorithms
✅ Caching mechanism
```

#### Week 7-8: Testing & Deployment
```bash
✅ Comprehensive testing
✅ Performance benchmarking
✅ Docker containerization
✅ Deploy to Railway
✅ Integration testing with backend
✅ Documentation
```

---

## 🤝 Collaboration Points

### Backend ↔ Frontend (Fikrul ↔ Terik)
**Weekly Sync**: Monday & Thursday (30 min)

**Topics**:
- API contract verification
- Request/response format
- Error handling
- Authentication flow
- Real-time updates

**Shared Responsibility**:
- API documentation (Postman collection)
- Error message consistency
- Status code standards

---

### Backend ↔ AI Service (Fikrul ↔ Ronal)
**Weekly Sync**: Tuesday (30 min)

**Topics**:
- AI endpoint integration
- Input/output format
- Error handling
- Performance optimization
- Timeout handling

**Shared Responsibility**:
- AI API contracts
- Database schema for AI data
- Response format standards

---

### All Team Sync
**Daily Standup**: Every day 09:00 AM (15 min)
**Weekly Review**: Friday 15:00 PM (60 min)

---

## 📊 Responsibility Matrix

| Task | Fikrul (Backend) | Terik (Frontend) | Ronal (AI) |
|------|------------------|------------------|------------|
| **Database Schema** | 100% | - | - |
| **API Endpoints** | 100% | - | - |
| **API Integration** | 50% | 50% | - |
| **UI/UX Design** | - | 100% | - |
| **Maps Integration** | - | 100% | - |
| **Priority Algorithm** | - | - | 100% |
| **Route Optimization** | - | - | 100% |
| **AI Integration** | 50% | - | 50% |
| **GPS Tracking** | 50% | 50% | - |
| **Photo Upload** | 50% | 50% | - |
| **Notifications** | 50% | 50% | - |
| **Testing** | 100% | 100% | 100% |
| **Documentation** | 100% | 100% | 100% |
| **Deployment** | 100% | 100% | 100% |

---

## 🎯 Individual Success Criteria

### Fikrul (Backend)
- [ ] All 40+ endpoints working
- [ ] Test coverage > 70%
- [ ] API response time < 2s (p95)
- [ ] Zero critical bugs
- [ ] API fully documented
- [ ] Deployed to Railway

### Terik (Frontend)
- [ ] All screens implemented
- [ ] API integration complete
- [ ] Maps working smoothly
- [ ] GPS tracking accurate
- [ ] Component tests passing
- [ ] App works iOS & Android

### Ronal (AI Service)
- [ ] Priority scoring < 100ms
- [ ] Route optimization < 30s (100 locations)
- [ ] Algorithm accuracy > 95%
- [ ] API endpoints stable
- [ ] Docker deployed
- [ ] Performance benchmarked

---

## 💡 Tips per Team Member

### For Fikrul (Backend)
1. **Start with database schema** - It drives everything
2. **Use API Resources** - Consistent JSON transformation
3. **Write tests early** - Don't leave for later
4. **Document as you go** - Update Postman collection
5. **Handle errors gracefully** - Structured error responses

**Common Pitfalls to Avoid**:
- ❌ N+1 query problems
- ❌ Missing validation
- ❌ Hardcoded values
- ❌ Exposing sensitive data

---

### For Terik (Frontend)
1. **Follow wireframes** - Consistency matters
2. **Handle loading states** - Better UX
3. **Test on real devices** - Simulators miss issues
4. **Cache data** - Reduce API calls
5. **Use TypeScript** - Catch errors early

**Common Pitfalls to Avoid**:
- ❌ Forgetting to handle offline mode
- ❌ Not optimizing map rendering
- ❌ Missing error boundaries
- ❌ Poor photo upload UX

---

### For Ronal (AI Service)
1. **Start simple** - Get basic version working first
2. **Benchmark early** - Track performance from start
3. **Handle edge cases** - No solution, timeout, etc.
4. **Document algorithms** - Explain how they work
5. **Test with real data** - Don't just use mock data

**Common Pitfalls to Avoid**:
- ❌ Premature optimization
- ❌ Not handling infeasible solutions
- ❌ Ignoring performance requirements
- ❌ Poor error messages

---

## 📞 Communication Channels

### Primary Channel: **WhatsApp Group**
- Quick questions
- Daily updates
- Urgent issues
- Coordination

### Code Review: **GitHub Pull Requests**
- Peer review before merge
- Code quality checks
- Discussion threads

### Documentation: **Google Drive**
- Shared documents
- Meeting notes
- Weekly reports

### Project Tracking: **Trello / Notion**
- Task assignments
- Progress tracking
- Milestone tracking

---

## 🏆 Team Goals

### Sprint 1 (Week 1-4): **Foundation & Core**
- All environments setup
- Core features working
- Basic integration done

### Sprint 2 (Week 5-8): **Advanced & Integration**
- All features complete
- Full integration working
- Testing done

### Sprint 3 (Week 9-12): **Polish & Deploy**
- UAT completed
- All bugs fixed
- Production deployed

---

## 🎓 Learning Objectives

### Fikrul (Backend)
- Master Laravel 13 features
- RESTful API best practices
- Database optimization
- API security (Sanctum)
- Testing strategies

### Terik (Frontend)
- React Native/Expo mastery
- State management patterns
- Real-time data handling
- Maps integration
- Mobile performance optimization

### Ronal (AI Service)
- OR-Tools VRP solver
- Algorithm optimization
- FastAPI development
- Performance tuning
- Docker deployment

---

## 📅 Important Dates

| Date | Event | All Team |
|------|-------|----------|
| **Week 1** | Project Kickoff | ✅ |
| **Week 2** | Sprint 1 Review | ✅ |
| **Week 4** | Sprint 1 Complete | ✅ |
| **Week 6** | Sprint 2 Complete | ✅ |
| **Week 8** | Integration Testing | ✅ |
| **Week 10** | UAT Complete | ✅ |
| **Week 12** | Final Presentation | ✅ |

---

## 🎯 Contact Information

### Fikrul (Backend)
- **Role**: Backend Developer
- **Email**: [email]
- **Phone**: [phone]
- **GitHub**: [username]
- **Available**: [hours]

### Terik (Frontend)
- **Role**: Mobile Developer
- **Email**: [email]
- **Phone**: [phone]
- **GitHub**: [username]
- **Available**: [hours]

### Ronal (AI Service)
- **Role**: AI/ML Developer
- **Email**: [email]
- **Phone**: [phone]
- **GitHub**: [username]
- **Available**: [hours]

---

**Let's build something great together! 🚀**

**Remember**: Communication is key! Jangan ragu untuk bertanya atau meminta bantuan.

---

**Last Updated**: 29 Desember 2026
