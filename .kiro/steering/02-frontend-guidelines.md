---
inclusion: auto
name: frontend-guidelines
description: Panduan development frontend Expo untuk proyek Logistik Bencana AI
---

# 📱 Frontend Development Guidelines - Expo React Native

## 📖 Referensi Utama

**Dokumen PRD**: `Paket_Dokumen_Logistik_Bencana_AI/03_PRD_Frontend_Expo.docx`

**Prompt Range**: F1 - F10 (lihat dokumen 05_Paket_Prompt_Eksekusi.docx)

## 🎯 Tanggung Jawab Frontend Team

Frontend bertanggung jawab untuk:
1. User Interface sesuai wireframe
2. User Experience & navigasi
3. Integration dengan Backend API
4. Map visualization (Mapbox/Google Maps)
5. Offline capability
6. Push notifications
7. State management

## 🏗️ Stack Teknologi

- **Framework**: Expo (React Native)
- **Navigation**: React Navigation
- **State Management**: Redux Toolkit / Zustand
- **API Client**: Axios / React Query
- **Maps**: Mapbox atau Google Maps
- **UI Components**: React Native Paper / Native Base
- **Forms**: React Hook Form

## 📋 Checklist Sebelum Coding

Sebelum implement screen/feature:

1. ✅ Baca wireframe di **PRD Induk Section 9**
2. ✅ Check user flows & navigation
3. ✅ Review API contracts yang akan digunakan
4. ✅ Pastikan UI/UX guidelines
5. ✅ Check accessibility requirements

## 🎨 UI/UX Standards

### Design Principles

1. **Consistency** - gunakan design system yang konsisten
2. **Clarity** - informasi harus jelas dan mudah dipahami
3. **Efficiency** - minimize steps untuk complete task
4. **Accessibility** - support untuk berbagai users
5. **Responsiveness** - handle berbagai screen sizes

### Color Scheme

Sesuaikan dengan branding disaster management:
- Primary: Emergency/urgent colors (reds, oranges)
- Secondary: Trust & reliability (blues)
- Success: Green
- Warning: Yellow/Orange
- Error: Red

### Typography

- Gunakan system fonts atau fonts yang mudah dibaca
- Hierarchy yang jelas (H1, H2, body, caption)
- Minimum font size: 14px untuk body text

## 📱 Screen Structure

Setiap screen harus memiliki:

1. **Header** dengan navigation & context
2. **Content area** dengan proper spacing
3. **Loading states** - skeleton/spinner
4. **Error states** - user-friendly error messages
5. **Empty states** - helpful empty data messages

## 🔌 API Integration

### Request Handling

```javascript
// Always handle loading, success, and error states
const [loading, setLoading] = useState(false);
const [error, setError] = useState(null);
const [data, setData] = useState(null);

// Use try-catch for API calls
try {
  setLoading(true);
  const response = await api.getData();
  setData(response.data);
} catch (err) {
  setError(err.message);
  // Show user-friendly error
} finally {
  setLoading(false);
}
```

### Error Handling

- Network errors: "Koneksi internet bermasalah"
- Server errors: "Server sedang bermasalah, coba lagi nanti"
- Validation errors: Show specific field errors
- Authentication errors: Redirect to login

### Authentication

- Store token securely (SecureStore)
- Auto-refresh token jika expired
- Handle unauthorized responses (401)
- Clear session on logout

## 🗺️ Map Integration

### Requirements

1. Display multiple markers (disaster locations, warehouses)
2. Route visualization
3. Real-time location tracking
4. Clustering untuk banyak markers
5. Custom marker icons

### Best Practices

- Lazy load map untuk performance
- Cache map tiles untuk offline
- Debounce map movements
- Optimize marker rendering

## 💾 Offline Support

### Strategy

1. **Cache critical data** - last known state
2. **Queue actions** - sync when online
3. **Indicate offline status** - visual feedback
4. **Graceful degradation** - limited features offline

### Implementation

- Use AsyncStorage untuk persistence
- Implement sync mechanism
- Handle conflicts saat sync
- Clear indicators untuk offline mode

## 🧪 Testing Requirements

Setiap component/screen harus memiliki:

1. **Component Tests** - React Testing Library
2. **Integration Tests** - full user flows
3. **Snapshot Tests** - prevent UI regressions
4. **E2E Tests** - critical paths (optional)

## ♿ Accessibility

Wajib implement:

1. Screen reader support
2. Sufficient color contrast
3. Touch target sizes (minimum 44x44)
4. Keyboard navigation (web)
5. Alternative text untuk images

## 📊 Performance Guidelines

### Optimization

- Lazy load screens & components
- Memoize expensive computations
- Virtualize long lists (FlatList)
- Optimize images (resize, compress)
- Avoid unnecessary re-renders

### Monitoring

- Track app launch time
- Monitor memory usage
- Check API response times
- Log slow renders

## 🔔 Push Notifications

Implement untuk:
- New disaster alerts
- Route updates
- Delivery confirmations
- System announcements

Handle:
- Permission requests
- Notification actions
- Background updates
- Badge counts

## 📝 Code Standards

### Component Structure

```javascript
// 1. Imports
import React, { useState, useEffect } from 'react';

// 2. Types/Interfaces (TypeScript)
interface Props { ... }

// 3. Component
const MyComponent = ({ prop1, prop2 }: Props) => {
  // 3.1. State
  const [state, setState] = useState();
  
  // 3.2. Effects
  useEffect(() => { ... }, []);
  
  // 3.3. Handlers
  const handleAction = () => { ... };
  
  // 3.4. Render
  return ( ... );
};

// 4. Export
export default MyComponent;
```

### Naming Convention

- **Components**: PascalCase (`DisasterList`, `MapView`)
- **Files**: PascalCase untuk components, kebab-case untuk utils
- **Functions**: camelCase (`handleSubmit`, `fetchData`)
- **Constants**: UPPER_SNAKE_CASE (`API_BASE_URL`)

## ⚠️ Common Pitfalls

Hindari:

- ❌ Inline styles everywhere (gunakan StyleSheet)
- ❌ Missing key props di lists
- ❌ Blocking main thread
- ❌ Unhandled promises
- ❌ Memory leaks (cleanup effects)
- ❌ Hardcoded strings (gunakan i18n)

## 🚀 Build & Deployment

### Pre-deployment

- [ ] All tests passing
- [ ] No console warnings/errors
- [ ] Performance tested on low-end devices
- [ ] Tested on iOS & Android
- [ ] Icons & splash screen configured
- [ ] App permissions documented
- [ ] Environment variables configured

### Build Process

- Development: `expo start`
- Preview: `expo build:android/ios`
- Production: EAS Build

## 📞 Reference ke PRD

Saat implement feature, selalu reference:

1. **Wireframes**: PRD Induk Section 9
2. **User Flows**: PRD Frontend (03)
3. **API Contracts**: PRD Induk Section 8
4. **Business Rules**: PRD Induk Section 5
5. **Test Cases**: PRD Induk Section 11

---

**Remember**: Frontend adalah wajah aplikasi. User experience adalah prioritas utama!
