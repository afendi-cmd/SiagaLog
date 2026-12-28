---
inclusion: auto
name: project-prd
description: Product Requirements Document dan panduan eksekusi proyek Logistik Bencana AI
---

# 📋 PRD & Dokumentasi Proyek - Logistik Bencana AI

## ⚠️ WAJIB DIBACA SEBELUM MULAI CODING

Proyek ini memiliki **dokumentasi lengkap** yang harus menjadi **sumber kebenaran** (source of truth) untuk semua keputusan development.

## 📁 Lokasi Dokumentasi

Semua dokumen PRD berada di: `Paket_Dokumen_Logistik_Bencana_AI/`

## 🎯 Urutan Baca Dokumen

1. **BACA_DULU.txt** - Overview dan urutan pembacaan
2. **00_Panduan_Mulai_Eksekusi.docx** - Langkah konkrit per anggota tim
3. **01_PRD_Induk_Logistik_Bencana_AI.docx** - **MASTER DOCUMENT**
   - Functional Requirements
   - Rumus algoritma AI
   - Skema database
   - Kontrak API
   - Wireframe UI
   - Test Cases
4. **02_PRD_Backend_Laravel13.docx** - Spesifikasi Backend
5. **03_PRD_Frontend_Expo.docx** - Spesifikasi Frontend
6. **04_PRD_AI_Service_Python.docx** - Spesifikasi AI Service
7. **05_Paket_Prompt_Eksekusi.docx** - Aturan kerja & prompt map

## 🔐 Hirarki Kebenaran (Truth Hierarchy)

Jika ada pertentangan/konflik, ikuti urutan prioritas ini:

1. **PRD Induk (01)** - untuk:
   - Kontrak API
   - Skema database
   - Rumus algoritma
   - Wireframe UI
   - Test cases
   
2. **PRD Per-Tim (02-04)** - untuk:
   - Stack teknologi
   - Implementasi teknis
   - Library/package yang digunakan

## 🚨 Aturan Wajib untuk AI/Developer

### BEFORE Starting ANY Task:

1. ✅ **Baca dokumen terkait** di `Paket_Dokumen_Logistik_Bencana_AI/`
2. ✅ **Cross-check** dengan PRD Induk untuk memastikan alignment
3. ✅ **Verifikasi** API contract, schema, dan business rules
4. ✅ **Konfirmasi** jika ada ambiguitas SEBELUM coding

### DURING Development:

- ❌ **JANGAN** membuat asumsi sendiri
- ❌ **JANGAN** mengubah API contract tanpa update dokumen
- ❌ **JANGAN** mengubah skema database tanpa persetujuan
- ✅ **SELALU** ikuti naming convention di dokumen
- ✅ **SELALU** implementasikan rumus persis seperti di PRD
- ✅ **SELALU** pastikan response API sesuai kontrak

### AFTER Implementation:

- ✅ Validasi output sesuai test cases di PRD Induk
- ✅ Pastikan API response match dengan yang didokumentasikan
- ✅ Update dokumentasi jika ada perubahan yang disetujui

## 📊 Struktur Proyek

```
Tamobile/
├── backend/              # Laravel 13 API
├── frontend/             # Expo React Native
├── ai-service/           # Python AI Service (akan dibuat)
└── Paket_Dokumen_Logistik_Bencana_AI/
    ├── BACA_DULU.txt
    ├── 00_Panduan_Mulai_Eksekusi.docx
    ├── 01_PRD_Induk_Logistik_Bencana_AI.docx    ⭐ MASTER
    ├── 02_PRD_Backend_Laravel13.docx
    ├── 03_PRD_Frontend_Expo.docx
    ├── 04_PRD_AI_Service_Python.docx
    └── 05_Paket_Prompt_Eksekusi.docx
```

## 🎯 Definition of Ready Checklist

Sebelum mulai sprint/task, pastikan:

- [ ] Bobot skor algoritma AI sudah disetujui pembimbing
- [ ] Versi Expo SDK sudah dikunci
- [ ] Wireframe sudah disetujui
- [ ] Jadwal development sudah clear
- [ ] API contract sudah final
- [ ] Database schema sudah direview
- [ ] Test cases sudah lengkap

## 🤖 Instruksi untuk AI Assistant

Ketika diminta membuat/mengubah kode:

1. **WAJIB** reference dokumen PRD terkait
2. **WAJIB** sebutkan bagian dokumen mana yang dijadikan acuan
3. **WAJIB** konfirmasi jika menemukan inkonsistensi
4. **JANGAN** proceed jika menemukan conflict dengan PRD tanpa klarifikasi
5. **ALWAYS** cite document section saat memberikan solusi

Contoh response yang baik:
> "Berdasarkan PRD Induk bagian 8.2 (Kontrak API /calculate-route), endpoint ini harus mengembalikan field 'optimized_sequence' dengan tipe array of integers. Saya akan implementasikan sesuai spesifikasi tersebut..."

## 📞 Status Dokumen

**Status**: Siap review (belum final)

**Menunggu**:
- Persetujuan bobot skor dari pembimbing
- Penguncian versi Expo SDK
- Persetujuan wireframe
- Konfirmasi jadwal
- Centang Definition of Ready

## 🔄 Update Log

Jika ada perubahan pada PRD:
1. Update dokumen di folder `Paket_Dokumen_Logistik_Bencana_AI/`
2. Notify semua anggota tim
3. Update file steering ini jika ada perubahan fundamental
4. Commit dengan message jelas

---

**Remember**: Dokumentasi adalah sumber kebenaran. Jika code tidak sesuai dokumentasi, code-nya yang salah!
