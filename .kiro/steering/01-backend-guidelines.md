---
inclusion: auto
name: backend-guidelines
description: Panduan development backend Laravel untuk proyek Logistik Bencana AI
---

# 🔧 Backend Development Guidelines - Laravel 13

## 📖 Referensi Utama

**Dokumen PRD**: `Paket_Dokumen_Logistik_Bencana_AI/02_PRD_Backend_Laravel13.docx`

**Prompt Range**: B1 - B10 (lihat dokumen 05_Paket_Prompt_Eksekusi.docx)

## 🎯 Tanggung Jawab Backend Team

Backend bertanggung jawab untuk:
1. RESTful API sesuai kontrak di PRD Induk
2. Database schema implementation
3. Authentication & Authorization (Sanctum)
4. Integration dengan AI Service
5. Data validation & business logic
6. API documentation

## 🏗️ Stack Teknologi

- **Framework**: Laravel 13
- **Database**: SQLite (development), PostgreSQL (production)
- **Authentication**: Laravel Sanctum
- **API Format**: REST JSON
- **Validation**: Form Request classes

## 📋 Checklist Sebelum Coding

Sebelum implement endpoint/feature:

1. ✅ Baca kontrak API di **PRD Induk Section 8**
2. ✅ Check database schema di **PRD Induk Section 7**
3. ✅ Review business rules & rumus algoritma
4. ✅ Check test cases yang relevan
5. ✅ Pastikan naming convention sesuai

## 🔐 API Standards

### Response Format

Semua API response harus mengikuti format standard:

```json
{
  "success": true,
  "message": "Operation successful",
  "data": { ... }
}
```

Untuk error:

```json
{
  "success": false,
  "message": "Error description",
  "errors": { ... }
}
```

### Naming Convention

- **Endpoints**: kebab-case (`/calculate-route`, `/disaster-reports`)
- **Parameters**: snake_case (`disaster_id`, `location_lat`)
- **Response fields**: snake_case sesuai PRD

### Authentication

- Gunakan Laravel Sanctum
- Protected routes harus menggunakan `auth:sanctum` middleware
- Token expiration sesuai security requirements

## 🗃️ Database Guidelines

### Migration Rules

1. File migration harus descriptive
2. Foreign keys harus didefinisikan dengan proper constraints
3. Indexes untuk kolom yang sering di-query
4. Timestamps (`created_at`, `updated_at`) wajib ada
5. Soft deletes jika diperlukan

### Model Rules

1. Fillable/guarded harus didefinisikan
2. Relationships harus jelas
3. Accessors/Mutators untuk data transformation
4. Casting untuk data types

## 🧪 Testing Requirements

Setiap endpoint harus memiliki:

1. **Feature Test** - test endpoint secara keseluruhan
2. **Unit Test** - test business logic
3. **Validation Test** - test request validation
4. **Authorization Test** - test access control

Minimum coverage: 80%

## 🔗 Integration dengan AI Service

Backend akan berkomunikasi dengan Python AI Service untuk:

- Route optimization
- Priority calculation
- Demand forecasting

**Penting**: 
- Implementasi HTTP client dengan timeout
- Handle AI service unavailability gracefully
- Cache results jika memungkinkan

## 📝 Dokumentasi API

Setiap endpoint yang dibuat harus didokumentasikan:

1. Endpoint URL & method
2. Request parameters/body
3. Response format
4. Error scenarios
5. Example request/response

Format: Gunakan PHPDoc atau tools seperti Swagger/OpenAPI

## ⚠️ Common Pitfalls

Hindari kesalahan umum:

- ❌ Hardcode values yang seharusnya di config
- ❌ Direct DB query di controller (gunakan Repository/Service)
- ❌ Missing validation
- ❌ Expose sensitive data di response
- ❌ N+1 query problem
- ❌ Missing error handling

## 🚀 Deployment Checklist

Sebelum deploy:

- [ ] All tests passing
- [ ] Database migrations tested
- [ ] Environment variables documented
- [ ] API endpoints tested dengan real data
- [ ] Error logging configured
- [ ] Performance optimization done

## 📞 Reference ke PRD

Saat implement feature, selalu reference:

1. **API Contract**: PRD Induk Section 8
2. **Database Schema**: PRD Induk Section 7
3. **Business Rules**: PRD Induk Section 5
4. **Test Cases**: PRD Induk Section 11
5. **Backend Details**: PRD Backend (02)

---

**Remember**: Backend adalah bridge antara Frontend dan AI Service. Pastikan semua kontrak API diikuti dengan ketat!
