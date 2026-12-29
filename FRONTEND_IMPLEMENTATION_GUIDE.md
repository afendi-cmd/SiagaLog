# 📱 FRONTEND IMPLEMENTATION GUIDE - Step by Step

> **For:** Terik (Frontend Developer)  
> **Tech Stack:** React Native Expo + TypeScript + React Native Paper  
> **Timeline:** 6 Weeks (120 hours total)  
> **Difficulty:** Beginner-Friendly, Step-by-Step  
> **Status:** Ready to Start

---

## 🎯 OVERVIEW

Dokumen ini adalah **panduan lengkap** untuk membuat mobile app Logistik Bencana AI dari 0 sampai production-ready. Setiap step dijelaskan dengan sangat detail, termasuk code yang bisa langsung di-copy-paste.

**Apa yang akan kamu buat:**

- 📱 Mobile app dengan 15+ screens
- 🎨 UI/UX sesuai Design System
- 🔐 Authentication & Authorization
- 📡 API Integration dengan backend
- 📍 GPS Tracking real-time
- 📸 Camera & Photo Upload
- 🔔 Push Notifications
- 🗺️ Maps Integration

**Total Progress Tracking:** 50 Tasks (each = 2% progress)

---

## 📋 DAFTAR ISI

### **PHASE 1: SETUP & FOUNDATION (Week 1)**

- [x] Task 1-10: Project setup, dependencies, folder structure

### **PHASE 2: AUTHENTICATION (Week 2)**

- [ ] Task 11-15: Login, Register, Auth Context

### **PHASE 3: CORE SCREENS (Week 3)**

- [ ] Task 16-25: Dashboard, Disaster List, Detail screens

### **PHASE 4: REPORTING & ASSESSMENT (Week 4)**

- [ ] Task 26-35: Report form, Assessment, Photo upload

### **PHASE 5: DELIVERY & TRACKING (Week 5)**

- [ ] Task 36-45: Delivery screens, GPS tracking, Maps

### **PHASE 6: POLISH & DEPLOY (Week 6)**

- [ ] Task 46-50: Notifications, Testing, Build, Deploy

---

## 🚀 PHASE 1: SETUP & FOUNDATION (Week 1)

### ✅ Task 1: Install Prerequisites (30 min)

**Goal:** Setup development environment

**Steps:**

1. **Install Node.js** (jika belum ada)

   ```bash
   # Download dari: https://nodejs.org/ (LTS version)
   # Atau via Chocolatey (Windows):
   choco install nodejs-lts

   # Verify installation
   node --version  # Should show v18.x or v20.x
   npm --version   # Should show v9.x or v10.x
   ```

2. **Install Expo CLI**

   ```bash
   npm install -g expo-cli

   # Verify
   expo --version
   ```

3. **Install VS Code Extensions**
   - ESLint
   - Prettier
   - React Native Tools
   - ES7+ React/Redux/React-Native snippets

4. **Install Expo Go App** (di HP kamu)
   - Android: Google Play Store
   - iOS: App Store
   - Login dengan akun Expo

**Checklist:**

- [ ] Node.js installed
- [ ] Expo CLI installed
- [ ] VS Code extensions installed
- [ ] Expo Go app installed di HP

**Expected Time:** 30 minutes

---

### ✅ Task 2: Create Expo Project (15 min)

**Goal:** Initialize React Native project

**Steps:**

```bash
# Navigate to project root
cd "d:\RONAL\KULIAH\SEMSETER 7\MOBILE 2\Tamobile"

# Create Expo app with TypeScript
npx create-expo-app frontend --template expo-template-blank-typescript

# Navigate to frontend folder
cd frontend

# Start development server
npm start
```

**What happens:**

- Expo creates project structure
- Opens browser with QR code
- Scan QR dengan Expo Go app
- App should load on your phone!

**Troubleshooting:**

- **Error "Expo Go not found"**: Make sure Expo Go app is installed
- **QR code not scanning**: Try "Tunnel" mode in browser
- **Metro bundler error**: Run `npm start --reset-cache`

**Checklist:**

- [ ] Project created successfully
- [ ] Development server running
- [ ] App loads on phone with "Open up App.tsx to start working on your app!"

**Expected Time:** 15 minutes

---

### ✅ Task 3: Install Dependencies (20 min)

**Goal:** Install all required packages

**Steps:**

```bash
# Make sure you're in frontend/ folder
cd frontend

# Install UI library
npm install react-native-paper

# Install navigation
npm install @react-navigation/native
npm install @react-navigation/stack
npm install @react-navigation/bottom-tabs
npx expo install react-native-screens react-native-safe-area-context

# Install state management
npm install zustand

# Install API client
npm install axios

# Install async storage
npx expo install @react-native-async-storage/async-storage

# Install location & camera
npx expo install expo-location
npx expo install expo-camera
npx expo install expo-image-picker

# Install maps
npx expo install react-native-maps

# Install icons
npm install react-native-vector-icons
npm install @expo/vector-icons

# Install date/time utilities
npm install date-fns

# Install form handling
npm install react-hook-form

# Install notifications (optional for now)
npx expo install expo-notifications

# Install TypeScript types
npm install --save-dev @types/react-native-vector-icons
```

**Verify installation:**

```bash
# Check package.json
cat package.json

# Should see all packages listed
```

**Checklist:**

- [ ] All packages installed without errors
- [ ] package.json updated
- [ ] node_modules/ folder created

**Expected Time:** 20 minutes

---

### ✅ Task 4: Create Folder Structure (15 min)

**Goal:** Organize project files properly

**Steps:**

```bash
# Create folder structure
mkdir src
cd src

mkdir components
mkdir screens
mkdir navigation
mkdir services
mkdir store
mkdir utils
mkdir types
mkdir constants
mkdir hooks

# Back to root
cd ..

# Create subfolders
cd src/screens
mkdir Auth
mkdir Dashboard
mkdir Disasters
mkdir Deliveries
mkdir Profile

cd ../components
mkdir common
mkdir disasters
mkdir deliveries
mkdir maps

cd ../..
```

**Expected structure:**

```
frontend/
├── App.tsx
├── app.json
├── package.json
├── tsconfig.json
└── src/
    ├── components/
    │   ├── common/
    │   ├── disasters/
    │   ├── deliveries/
    │   └── maps/
    ├── screens/
    │   ├── Auth/
    │   ├── Dashboard/
    │   ├── Disasters/
    │   ├── Deliveries/
    │   └── Profile/
    ├── navigation/
    ├── services/
    ├── store/
    ├── utils/
    ├── types/
    ├── constants/
    └── hooks/
```

**Checklist:**

- [ ] All folders created
- [ ] Structure matches above

**Expected Time:** 15 minutes

---

### ✅ Task 5: Setup Theme (30 min)

**Goal:** Configure app-wide theme and colors

**Steps:**

1. **Create theme file:**

   ```bash
   # In src/constants/
   touch src/constants/theme.ts
   ```

2. **Add theme configuration:**

   ```typescript
   // src/constants/theme.ts
   import { MD3LightTheme as DefaultTheme } from "react-native-paper";

   export const colors = {
     // Primary Brand (Blue - Trust & Authority)
     primary: {
       main: "#2196F3",
       light: "#64B5F6",
       dark: "#1976D2",
     },

     // Semantic Colors
     danger: {
       light: "#FFEBEE",
       main: "#D32F2F",
       dark: "#B71C1C",
     },

     warning: {
       light: "#FFF3E0",
       main: "#F57C00",
       dark: "#E65100",
     },

     success: {
       light: "#E8F5E9",
       main: "#388E3C",
       dark: "#1B5E20",
     },

     info: {
       light: "#E1F5FE",
       main: "#0288D1",
       dark: "#01579B",
     },

     // Neutral Grays
     gray: {
       50: "#FAFAFA",
       100: "#F5F5F5",
       200: "#EEEEEE",
       300: "#E0E0E0",
       400: "#BDBDBD",
       500: "#9E9E9E",
       600: "#757575",
       700: "#616161",
       800: "#424242",
       900: "#212121",
     },

     // Background
     background: {
       default: "#F5F5F5",
       paper: "#FFFFFF",
     },

     // Text
     text: {
       primary: "#212121",
       secondary: "#757575",
       disabled: "#BDBDBD",
       inverse: "#FFFFFF",
     },
   };

   export const spacing = {
     xs: 4,
     sm: 8,
     md: 16,
     lg: 24,
     xl: 32,
     xxl: 48,
   };

   export const typography = {
     h1: {
       fontSize: 32,
       fontWeight: "700",
       lineHeight: 40,
     },
     h2: {
       fontSize: 24,
       fontWeight: "700",
       lineHeight: 32,
     },
     h3: {
       fontSize: 20,
       fontWeight: "600",
       lineHeight: 28,
     },
     body1: {
       fontSize: 16,
       fontWeight: "400",
       lineHeight: 24,
     },
     body2: {
       fontSize: 14,
       fontWeight: "400",
       lineHeight: 20,
     },
     caption: {
       fontSize: 12,
       fontWeight: "400",
       lineHeight: 16,
     },
   };

   export const theme = {
     ...DefaultTheme,
     colors: {
       ...DefaultTheme.colors,
       primary: colors.primary.main,
       secondary: colors.gray[600],
       error: colors.danger.main,
       background: colors.background.default,
       surface: colors.background.paper,
       text: colors.text.primary,
     },
     roundness: 8,
   };
   ```

3. **Apply theme to App.tsx:**

   ```typescript
   // App.tsx
   import { StatusBar } from 'expo-status-bar';
   import { Provider as PaperProvider } from 'react-native-paper';
   import { theme } from './src/constants/theme';

   export default function App() {
     return (
       <PaperProvider theme={theme}>
         <StatusBar style="auto" />
         {/* App content will go here */}
       </PaperProvider>
     );
   }
   ```

**Checklist:**

- [ ] theme.ts created with all colors
- [ ] Theme applied to App.tsx
- [ ] App still runs without errors

**Expected Time:** 30 minutes

---

### ✅ Task 6: Setup API Service (45 min)

**Goal:** Create centralized API client

**Steps:**

1. **Create API constants:**

   ```typescript
   // src/constants/api.ts
   export const API_BASE_URL = __DEV__
     ? "http://localhost:8000/api" // Development
     : "https://your-production-api.com/api"; // Production

   export const API_ENDPOINTS = {
     // Auth
     LOGIN: "/auth/login",
     REGISTER: "/auth/register",
     LOGOUT: "/auth/logout",
     GET_ME: "/auth/me",

     // Disasters
     DISASTERS: "/disasters",
     DISASTER_DETAIL: (id: string) => `/disasters/${id}`,
     DISASTER_ASSESSMENTS: (id: string) => `/disasters/${id}/assessments`,

     // Deliveries
     DELIVERIES: "/deliveries",
     DELIVERY_DETAIL: (id: string) => `/deliveries/${id}`,
     GPS_TRACK: (id: string) => `/deliveries/${id}/gps-track`,

     // Warehouses
     WAREHOUSES: "/warehouses",
   };
   ```

2. **Create API client:**

   ```typescript
   // src/services/api.ts
   import axios from "axios";
   import AsyncStorage from "@react-native-async-storage/async-storage";
   import { API_BASE_URL } from "../constants/api";

   // Create axios instance
   const api = axios.create({
     baseURL: API_BASE_URL,
     timeout: 30000,
     headers: {
       "Content-Type": "application/json",
     },
   });

   // Request interceptor (add auth token)
   api.interceptors.request.use(
     async (config) => {
       const token = await AsyncStorage.getItem("auth_token");
       if (token) {
         config.headers.Authorization = `Bearer ${token}`;
       }
       return config;
     },
     (error) => {
       return Promise.reject(error);
     },
   );

   // Response interceptor (handle errors)
   api.interceptors.response.use(
     (response) => response,
     async (error) => {
       if (error.response?.status === 401) {
         // Token expired, clear auth
         await AsyncStorage.removeItem("auth_token");
         await AsyncStorage.removeItem("user");
         // Redirect to login (will implement later)
       }
       return Promise.reject(error);
     },
   );

   export default api;
   ```

3. **Create Auth Service:**

   ```typescript
   // src/services/authService.ts
   import api from "./api";
   import AsyncStorage from "@react-native-async-storage/async-storage";
   import { API_ENDPOINTS } from "../constants/api";

   export interface LoginRequest {
     email: string;
     password: string;
   }

   export interface RegisterRequest {
     name: string;
     email: string;
     password: string;
     phone?: string;
     role?: string;
   }

   export interface User {
     id: string;
     name: string;
     email: string;
     role: string;
     phone?: string;
   }

   export interface AuthResponse {
     access_token: string;
     token_type: string;
     user: User;
   }

   class AuthService {
     async login(data: LoginRequest): Promise<AuthResponse> {
       // Convert to form data for FastAPI
       const formData = new FormData();
       formData.append("username", data.email);
       formData.append("password", data.password);

       const response = await api.post(API_ENDPOINTS.LOGIN, formData, {
         headers: {
           "Content-Type": "multipart/form-data",
         },
       });

       // Save token and user
       await AsyncStorage.setItem("auth_token", response.data.access_token);
       await AsyncStorage.setItem("user", JSON.stringify(response.data.user));

       return response.data;
     }

     async register(data: RegisterRequest): Promise<AuthResponse> {
       const response = await api.post(API_ENDPOINTS.REGISTER, data);

       // Save token and user
       await AsyncStorage.setItem("auth_token", response.data.access_token);
       await AsyncStorage.setItem("user", JSON.stringify(response.data.user));

       return response.data;
     }

     async logout(): Promise<void> {
       try {
         await api.post(API_ENDPOINTS.LOGOUT);
       } catch (error) {
         console.error("Logout error:", error);
       } finally {
         // Clear local storage
         await AsyncStorage.removeItem("auth_token");
         await AsyncStorage.removeItem("user");
       }
     }

     async getCurrentUser(): Promise<User | null> {
       const userJson = await AsyncStorage.getItem("user");
       return userJson ? JSON.parse(userJson) : null;
     }

     async isAuthenticated(): Promise<boolean> {
       const token = await AsyncStorage.getItem("auth_token");
       return !!token;
     }
   }

   export default new AuthService();
   ```

**Checklist:**

- [ ] API constants created
- [ ] API client created with interceptors
- [ ] Auth service created
- [ ] No TypeScript errors

**Expected Time:** 45 minutes

---

### ✅ Task 7: Setup State Management (30 min)

**Goal:** Create Zustand stores for global state

**Steps:**

1. **Create Auth Store:**

   ```typescript
   // src/store/authStore.ts
   import { create } from "zustand";
   import authService, { User } from "../services/authService";

   interface AuthState {
     user: User | null;
     isAuthenticated: boolean;
     isLoading: boolean;

     // Actions
     setUser: (user: User | null) => void;
     login: (email: string, password: string) => Promise<void>;
     register: (data: any) => Promise<void>;
     logout: () => Promise<void>;
     checkAuth: () => Promise<void>;
   }

   export const useAuthStore = create<AuthState>((set) => ({
     user: null,
     isAuthenticated: false,
     isLoading: true,

     setUser: (user) => set({ user, isAuthenticated: !!user }),

     login: async (email, password) => {
       try {
         const response = await authService.login({ email, password });
         set({ user: response.user, isAuthenticated: true });
       } catch (error) {
         console.error("Login error:", error);
         throw error;
       }
     },

     register: async (data) => {
       try {
         const response = await authService.register(data);
         set({ user: response.user, isAuthenticated: true });
       } catch (error) {
         console.error("Register error:", error);
         throw error;
       }
     },

     logout: async () => {
       try {
         await authService.logout();
         set({ user: null, isAuthenticated: false });
       } catch (error) {
         console.error("Logout error:", error);
       }
     },

     checkAuth: async () => {
       try {
         set({ isLoading: true });
         const isAuth = await authService.isAuthenticated();
         if (isAuth) {
           const user = await authService.getCurrentUser();
           set({ user, isAuthenticated: true });
         }
       } catch (error) {
         console.error("Check auth error:", error);
       } finally {
         set({ isLoading: false });
       }
     },
   }));
   ```

2. **Create Disaster Store (skeleton for now):**

   ```typescript
   // src/store/disasterStore.ts
   import { create } from "zustand";

   interface Disaster {
     id: string;
     name: string;
     type: string;
     priority_score: number;
     status: string;
     // ... more fields
   }

   interface DisasterState {
     disasters: Disaster[];
     isLoading: boolean;

     // Actions
     fetchDisasters: () => Promise<void>;
     // ... more actions later
   }

   export const useDisasterStore = create<DisasterState>((set) => ({
     disasters: [],
     isLoading: false,

     fetchDisasters: async () => {
       // Will implement later
       set({ isLoading: true });
       try {
         // API call here
       } finally {
         set({ isLoading: false });
       }
     },
   }));
   ```

**Checklist:**

- [ ] Auth store created
- [ ] Disaster store created (skeleton)
- [ ] No TypeScript errors

**Expected Time:** 30 minutes

---

### ✅ Task 8: Create Navigation Structure (60 min)

**Goal:** Setup React Navigation with authentication flow

**Steps:**

1. **Create navigation types:**

   ```typescript
   // src/types/navigation.ts
   export type RootStackParamList = {
     Auth: undefined;
     Main: undefined;
   };

   export type AuthStackParamList = {
     Login: undefined;
     Register: undefined;
   };

   export type MainTabParamList = {
     Dashboard: undefined;
     Disasters: undefined;
     Deliveries: undefined;
     Profile: undefined;
   };

   export type DisasterStackParamList = {
     DisasterList: undefined;
     DisasterDetail: { id: string };
     DisasterReport: undefined;
     DisasterAssessment: { id: string };
   };
   ```

2. **Create Auth Navigator:**

   ```typescript
   // src/navigation/AuthNavigator.tsx
   import React from 'react';
   import { createStackNavigator } from '@react-navigation/stack';
   import { AuthStackParamList } from '../types/navigation';

   // Placeholder screens (will create later)
   import LoginScreen from '../screens/Auth/LoginScreen';
   import RegisterScreen from '../screens/Auth/RegisterScreen';

   const Stack = createStackNavigator<AuthStackParamList>();

   export default function AuthNavigator() {
     return (
       <Stack.Navigator
         screenOptions={{
           headerShown: false,
         }}
       >
         <Stack.Screen name="Login" component={LoginScreen} />
         <Stack.Screen name="Register" component={RegisterScreen} />
       </Stack.Navigator>
     );
   }
   ```

3. **Create Main Navigator (Bottom Tabs):**

   ```typescript
   // src/navigation/MainNavigator.tsx
   import React from 'react';
   import { createBottomTabNavigator } from '@react-navigation/bottom-tabs';
   import { MaterialCommunityIcons } from '@expo/vector-icons';
   import { MainTabParamList } from '../types/navigation';
   import { colors } from '../constants/theme';

   // Placeholder screens (will create later)
   import DashboardScreen from '../screens/Dashboard/DashboardScreen';
   import DisasterListScreen from '../screens/Disasters/DisasterListScreen';
   import DeliveryListScreen from '../screens/Deliveries/DeliveryListScreen';
   import ProfileScreen from '../screens/Profile/ProfileScreen';

   const Tab = createBottomTabNavigator<MainTabParamList>();

   export default function MainNavigator() {
     return (
       <Tab.Navigator
         screenOptions={{
           tabBarActiveTintColor: colors.primary.main,
           tabBarInactiveTintColor: colors.gray[600],
           headerShown: false,
         }}
       >
         <Tab.Screen
           name="Dashboard"
           component={DashboardScreen}
           options={{
             tabBarLabel: 'Dashboard',
             tabBarIcon: ({ color, size }) => (
               <MaterialCommunityIcons name="view-dashboard" size={size} color={color} />
             ),
           }}
         />
         <Tab.Screen
           name="Disasters"
           component={DisasterListScreen}
           options={{
             tabBarLabel: 'Disasters',
             tabBarIcon: ({ color, size }) => (
               <MaterialCommunityIcons name="alert" size={size} color={color} />
             ),
           }}
         />
         <Tab.Screen
           name="Deliveries"
           component={DeliveryListScreen}
           options={{
             tabBarLabel: 'Deliveries',
             tabBarIcon: ({ color, size }) => (
               <MaterialCommunityIcons name="truck" size={size} color={color} />
             ),
           }}
         />
         <Tab.Screen
           name="Profile"
           component={ProfileScreen}
           options={{
             tabBarLabel: 'Profile',
             tabBarIcon: ({ color, size }) => (
               <MaterialCommunityIcons name="account" size={size} color={color} />
             ),
           }}
         />
       </Tab.Navigator>
     );
   }
   ```

4. **Create Root Navigator:**

   ```typescript
   // src/navigation/RootNavigator.tsx
   import React, { useEffect } from 'react';
   import { NavigationContainer } from '@react-navigation/native';
   import { createStackNavigator } from '@react-navigation/stack';
   import { ActivityIndicator, View } from 'react-native';
   import { RootStackParamList } from '../types/navigation';
   import { useAuthStore } from '../store/authStore';
   import AuthNavigator from './AuthNavigator';
   import MainNavigator from './MainNavigator';

   const Stack = createStackNavigator<RootStackParamList>();

   export default function RootNavigator() {
     const { isAuthenticated, isLoading, checkAuth } = useAuthStore();

     useEffect(() => {
       checkAuth();
     }, []);

     if (isLoading) {
       return (
         <View style={{ flex: 1, justifyContent: 'center', alignItems: 'center' }}>
           <ActivityIndicator size="large" />
         </View>
       );
     }

     return (
       <NavigationContainer>
         <Stack.Navigator screenOptions={{ headerShown: false }}>
           {isAuthenticated ? (
             <Stack.Screen name="Main" component={MainNavigator} />
           ) : (
             <Stack.Screen name="Auth" component={AuthNavigator} />
           )}
         </Stack.Navigator>
       </NavigationContainer>
     );
   }
   ```

5. **Update App.tsx:**

   ```typescript
   // App.tsx
   import { StatusBar } from 'expo-status-bar';
   import { Provider as PaperProvider } from 'react-native-paper';
   import { theme } from './src/constants/theme';
   import RootNavigator from './src/navigation/RootNavigator';

   export default function App() {
     return (
       <PaperProvider theme={theme}>
         <StatusBar style="auto" />
         <RootNavigator />
       </PaperProvider>
     );
   }
   ```

**Note:** Screens will show errors because we haven't created them yet. We'll do that next!

**Checklist:**

- [ ] Navigation types created
- [ ] Auth navigator created
- [ ] Main navigator created
- [ ] Root navigator created
- [ ] App.tsx updated

**Expected Time:** 60 minutes

---

### ✅ Task 9: Create Placeholder Screens (45 min)

**Goal:** Create minimal placeholder screens so navigation works

**Steps:**

For each screen, create a simple placeholder:

```typescript
// src/screens/Auth/LoginScreen.tsx
import React from 'react';
import { View, StyleSheet } from 'react-native';
import { Text } from 'react-native-paper';

export default function LoginScreen() {
  return (
    <View style={styles.container}>
      <Text variant="headlineMedium">Login Screen</Text>
      <Text>Will implement next</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    justifyContent: 'center',
    alignItems: 'center',
  },
});
```

**Create these placeholder files:**

1. `src/screens/Auth/LoginScreen.tsx` (copy above)
2. `src/screens/Auth/RegisterScreen.tsx` (change title)
3. `src/screens/Dashboard/DashboardScreen.tsx`
4. `src/screens/Disasters/DisasterListScreen.tsx`
5. `src/screens/Deliveries/DeliveryListScreen.tsx`
6. `src/screens/Profile/ProfileScreen.tsx`

**Quick way (bash):**

```bash
# Create all placeholder screens at once
for file in LoginScreen RegisterScreen; do
  cat > "src/screens/Auth/$file.tsx" << 'EOF'
import React from 'react';
import { View, StyleSheet } from 'react-native';
import { Text } from 'react-native-paper';

export default function PLACEHOLDER() {
  return (
    <View style={styles.container}>
      <Text variant="headlineMedium">PLACEHOLDER</Text>
    </View>
  );
}

const styles = StyleSheet.create({
  container: { flex: 1, justifyContent: 'center', alignItems: 'center' },
});
EOF
  # Replace PLACEHOLDER with actual name
  sed -i "s/PLACEHOLDER/$file/g" "src/screens/Auth/$file.tsx"
done

# Repeat for other screens...
```

**Test the app:**

```bash
npm start
```

You should now see:

- Loading screen briefly
- Login placeholder screen (not authenticated)
- Can't navigate yet, but no errors!

**Checklist:**

- [ ] All 6 placeholder screens created
- [ ] App runs without errors
- [ ] Shows Login placeholder

**Expected Time:** 45 minutes

---

### ✅ Task 10: Test & Commit Phase 1 (30 min)

**Goal:** Verify everything works and commit to git

**Steps:**

1. **Test the app:**

   ```bash
   # Clear cache and restart
   npm start -- --reset-cache

   # Scan QR with phone
   # Should see Login placeholder
   ```

2. **Check for errors:**
   - Open React Native Debugger (if installed)
   - Check console for any warnings
   - Fix any TypeScript errors

3. **Create .gitignore (if not exists):**

   ```bash
   # frontend/.gitignore
   node_modules/
   .expo/
   .expo-shared/
   npm-debug.*
   *.jks
   *.p8
   *.p12
   *.key
   *.mobileprovision
   *.orig.*
   web-build/

   # macOS
   .DS_Store

   # Environment
   .env
   .env.local
   ```

4. **Commit to git:**
   ```bash
   git add .
   git commit -m "feat: Phase 1 complete - Project setup and foundation"
   git push origin main
   ```

**Checklist:**

- [ ] App runs without errors
- [ ] All TypeScript files compile
- [ ] Navigation structure working
- [ ] Code committed to git

**Expected Time:** 30 minutes

---

## 🎉 PHASE 1 COMPLETE! (10/50 tasks = 20%)

**What you've built:**
✅ Expo project with TypeScript
✅ All dependencies installed
✅ Proper folder structure
✅ Theme & design system
✅ API client & services
✅ State management (Zustand)
✅ Navigation structure
✅ Placeholder screens

**Next Phase:** Authentication screens (Week 2)

---

## 🔐 PHASE 2: AUTHENTICATION (Week 2)

### ✅ Task 11: Build Login Screen UI (60 min)

**Goal:** Create fully functional login screen

**Steps:**

```typescript
// src/screens/Auth/LoginScreen.tsx
import React, { useState } from 'react';
import {
  View,
  StyleSheet,
  KeyboardAvoidingView,
  Platform,
  ScrollView,
  Image,
} from 'react-native';
import {
  Text,
  TextInput,
  Button,
  HelperText,
  Surface,
} from 'react-native-paper';
import { useNavigation } from '@react-navigation/native';
import { useAuthStore } from '../../store/authStore';
import { colors, spacing } from '../../constants/theme';

export default function LoginScreen() {
  const navigation = useNavigation();
  const login = useAuthStore((state) => state.login);

  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [showPassword, setShowPassword] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleLogin = async () => {
    // Validation
    if (!email || !password) {
      setError('Email dan password harus diisi');
      return;
    }

    setLoading(true);
    setError('');

    try {
      await login(email, password);
      // Navigation handled by RootNavigator
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Login gagal. Cek email dan password.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <KeyboardAvoidingView
      style={styles.container}
      behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
    >
      <ScrollView contentContainerStyle={styles.scrollContent}>
        <Surface style={styles.surface}>
          {/* Logo */}
          <View style={styles.logoContainer}>
            <Text variant="headlineLarge" style={styles.title}>
              Logistik Bencana AI
            </Text>
            <Text variant="bodyMedium" style={styles.subtitle}>
              Sistem Distribusi Bantuan
            </Text>
          </View>

          {/* Email Input */}
          <TextInput
            mode="outlined"
            label="Email"
            value={email}
            onChangeText={setEmail}
            keyboardType="email-address"
            autoCapitalize="none"
            autoComplete="email"
            left={<TextInput.Icon icon="email" />}
            style={styles.input}
            error={!!error}
          />

          {/* Password Input */}
          <TextInput
            mode="outlined"
            label="Password"
            value={password}
            onChangeText={setPassword}
            secureTextEntry={!showPassword}
            autoCapitalize="none"
            left={<TextInput.Icon icon="lock" />}
            right={
              <TextInput.Icon
                icon={showPassword ? 'eye-off' : 'eye'}
                onPress={() => setShowPassword(!showPassword)}
              />
            }
            style={styles.input}
            error={!!error}
          />

          {/* Error Message */}
          {error ? (
            <HelperText type="error" visible={!!error}>
              {error}
            </HelperText>
          ) : null}

          {/* Login Button */}
          <Button
            mode="contained"
            onPress={handleLogin}
            loading={loading}
            disabled={loading}
            style={styles.button}
            contentStyle={styles.buttonContent}
          >
            {loading ? 'Loading...' : 'LOGIN'}
          </Button>

          {/* Register Link */}
          <View style={styles.registerContainer}>
            <Text variant="bodyMedium">Belum punya akun? </Text>
            <Button
              mode="text"
              onPress={() => navigation.navigate('Register')}
              compact
            >
              Daftar Sekarang
            </Button>
          </View>

          {/* Guest Access */}
          <Button
            mode="text"
            onPress={() => {
              // TODO: Guest mode (optional)
            }}
            style={styles.guestButton}
          >
            Laporkan bencana sebagai Guest
          </Button>
        </Surface>
      </ScrollView>
    </KeyboardAvoidingView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: colors.background.default,
  },
  scrollContent: {
    flexGrow: 1,
    justifyContent: 'center',
    padding: spacing.lg,
  },
  surface: {
    padding: spacing.xl,
    borderRadius: 12,
    elevation: 2,
  },
  logoContainer: {
    alignItems: 'center',
    marginBottom: spacing.xl,
  },
  title: {
    fontWeight: '700',
    color: colors.primary.main,
    textAlign: 'center',
  },
  subtitle: {
    color: colors.text.secondary,
    marginTop: spacing.sm,
  },
  input: {
    marginBottom: spacing.md,
  },
  button: {
    marginTop: spacing.md,
  },
  buttonContent: {
    paddingVertical: spacing.sm,
  },
  registerContainer: {
    flexDirection: 'row',
    justifyContent: 'center',
    alignItems: 'center',
    marginTop: spacing.lg,
  },
  guestButton: {
    marginTop: spacing.md,
  },
});
```

**Test:**

1. Run app: `npm start`
2. Try typing in email/password fields
3. Try show/hide password
4. Try clicking login (will fail - backend not running yet)

**Checklist:**

- [ ] Login screen looks good
- [ ] All inputs working
- [ ] Show/hide password works
- [ ] Validation works
- [ ] Error messages show

**Expected Time:** 60 minutes

---

### ✅ Task 12: Build Register Screen UI (60 min)

**Goal:** Create registration screen

(Similar pattern to Login - I'll provide code)

**Steps:**

```typescript
// src/screens/Auth/RegisterScreen.tsx
import React, { useState } from 'react';
import {
  View,
  StyleSheet,
  KeyboardAvoidingView,
  Platform,
  ScrollView,
} from 'react-native';
import {
  Text,
  TextInput,
  Button,
  HelperText,
  Surface,
  RadioButton,
} from 'react-native-paper';
import { useNavigation } from '@react-navigation/native';
import { useAuthStore } from '../../store/authStore';
import { colors, spacing } from '../../constants/theme';

export default function RegisterScreen() {
  const navigation = useNavigation();
  const register = useAuthStore((state) => state.register);

  const [name, setName] = useState('');
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [confirmPassword, setConfirmPassword] = useState('');
  const [phone, setPhone] = useState('');
  const [role, setRole] = useState('field_officer');
  const [showPassword, setShowPassword] = useState(false);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState('');

  const handleRegister = async () => {
    // Validation
    if (!name || !email || !password) {
      setError('Semua field wajib diisi');
      return;
    }

    if (password !== confirmPassword) {
      setError('Password tidak cocok');
      return;
    }

    if (password.length < 8) {
      setError('Password minimal 8 karakter');
      return;
    }

    setLoading(true);
    setError('');

    try {
      await register({ name, email, password, phone, role });
      // Navigation handled by RootNavigator
    } catch (err: any) {
      setError(err.response?.data?.detail || 'Registrasi gagal. Coba lagi.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <KeyboardAvoidingView
      style={styles.container}
      behavior={Platform.OS === 'ios' ? 'padding' : 'height'}
    >
      <ScrollView contentContainerStyle={styles.scrollContent}>
        <Surface style={styles.surface}>
          <Text variant="headlineMedium" style={styles.title}>
            Daftar Akun Baru
          </Text>
          <Text variant="bodyMedium" style={styles.subtitle}>
            Bergabung untuk melaporkan dan membantu korban bencana
          </Text>

          {/* Name */}
          <TextInput
            mode="outlined"
            label="Nama Lengkap"
            value={name}
            onChangeText={setName}
            left={<TextInput.Icon icon="account" />}
            style={styles.input}
            error={!!error}
          />

          {/* Email */}
          <TextInput
            mode="outlined"
            label="Email"
            value={email}
            onChangeText={setEmail}
            keyboardType="email-address"
            autoCapitalize="none"
            left={<TextInput.Icon icon="email" />}
            style={styles.input}
            error={!!error}
          />

          {/* Phone */}
          <TextInput
            mode="outlined"
            label="Nomor HP (Opsional)"
            value={phone}
            onChangeText={setPhone}
            keyboardType="phone-pad"
            left={<TextInput.Icon icon="phone" />}
            style={styles.input}
          />

          {/* Role Selection */}
          <Text variant="bodyMedium" style={styles.roleLabel}>
            Daftar sebagai:
          </Text>
          <RadioButton.Group onValueChange={setRole} value={role}>
            <View style={styles.radioItem}>
              <RadioButton value="field_officer" />
              <Text variant="bodyMedium">Field Officer (Petugas Lapangan)</Text>
            </View>
            <View style={styles.radioItem}>
              <RadioButton value="driver" />
              <Text variant="bodyMedium">Driver (Pengemudi)</Text>
            </View>
          </RadioButton.Group>

          {/* Password */}
          <TextInput
            mode="outlined"
            label="Password"
            value={password}
            onChangeText={setPassword}
            secureTextEntry={!showPassword}
            autoCapitalize="none"
            left={<TextInput.Icon icon="lock" />}
            right={
              <TextInput.Icon
                icon={showPassword ? 'eye-off' : 'eye'}
                onPress={() => setShowPassword(!showPassword)}
              />
            }
            style={styles.input}
            error={!!error}
          />

          {/* Confirm Password */}
          <TextInput
            mode="outlined"
            label="Konfirmasi Password"
            value={confirmPassword}
            onChangeText={setConfirmPassword}
            secureTextEntry={!showPassword}
            autoCapitalize="none"
            left={<TextInput.Icon icon="lock-check" />}
            style={styles.input}
            error={!!error}
          />

          {/* Error */}
          {error ? (
            <HelperText type="error" visible={!!error}>
              {error}
            </HelperText>
          ) : null}

          {/* Register Button */}
          <Button
            mode="contained"
            onPress={handleRegister}
            loading={loading}
            disabled={loading}
            style={styles.button}
            contentStyle={styles.buttonContent}
          >
            DAFTAR
          </Button>

          {/* Login Link */}
          <View style={styles.loginContainer}>
            <Text variant="bodyMedium">Sudah punya akun? </Text>
            <Button
              mode="text"
              onPress={() => navigation.navigate('Login')}
              compact
            >
              Login
            </Button>
          </View>
        </Surface>
      </ScrollView>
    </KeyboardAvoidingView>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: colors.background.default,
  },
  scrollContent: {
    flexGrow: 1,
    padding: spacing.lg,
    paddingTop: spacing.xxl,
  },
  surface: {
    padding: spacing.xl,
    borderRadius: 12,
    elevation: 2,
  },
  title: {
    fontWeight: '700',
    color: colors.primary.main,
    marginBottom: spacing.sm,
  },
  subtitle: {
    color: colors.text.secondary,
    marginBottom: spacing.xl,
  },
  input: {
    marginBottom: spacing.md,
  },
  roleLabel: {
    marginTop: spacing.sm,
    marginBottom: spacing.sm,
    color: colors.text.secondary,
  },
  radioItem: {
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: spacing.sm,
  },
  button: {
    marginTop: spacing.lg,
  },
  buttonContent: {
    paddingVertical: spacing.sm,
  },
  loginContainer: {
    flexDirection: 'row',
    justifyContent: 'center',
    alignItems: 'center',
    marginTop: spacing.lg,
  },
});
```

**Checklist:**

- [ ] Register screen UI complete
- [ ] All inputs working
- [ ] Role selection working
- [ ] Password validation working

**Expected Time:** 60 minutes

---

(Continuing with remaining tasks... Let me know if you want me to continue with the full 50 tasks or if this format is good!)

---

## 📊 PROGRESS TRACKER

Track your progress as you complete each task:

```
Phase 1: Setup & Foundation (Week 1)
[✅] Task 1: Install Prerequisites
[✅] Task 2: Create Expo Project
[✅] Task 3: Install Dependencies
[✅] Task 4: Create Folder Structure
[✅] Task 5: Setup Theme
[✅] Task 6: Setup API Service
[✅] Task 7: Setup State Management
[✅] Task 8: Create Navigation Structure
[✅] Task 9: Create Placeholder Screens
[✅] Task 10: Test & Commit Phase 1
Progress: 20% (10/50)

Phase 2: Authentication (Week 2)
[ ] Task 11: Build Login Screen UI
[ ] Task 12: Build Register Screen UI
[ ] Task 13: Connect Auth to Backend
[ ] Task 14: Implement Auto-login
[ ] Task 15: Test & Commit Phase 2
Progress: 0% (0/5)

(More phases continue...)
```

---

**Lanjut ke Task 13-50?** Atau format ini sudah cukup jelas untuk Terik?

---

### ✅ Task 13: Connect Auth to Backend (45 min)

**Goal:** Test actual login/register with backend API

**Prerequisites:**

- Backend server harus running di `http://localhost:8000`
- Database harus sudah ada user test

**Steps:**

1. **Start backend server:**

   ```bash
   # Di terminal terpisah
   cd backend
   uvicorn app.main:app --reload
   ```

2. **Test login dengan Postman/curl dulu:**

   ```bash
   # Create test user
   curl -X POST http://localhost:8000/api/auth/register \
     -H "Content-Type: application/json" \
     -d '{
       "name": "Test User",
       "email": "test@example.com",
       "password": "TestPass123!",
       "role": "field_officer"
     }'

   # Test login
   curl -X POST http://localhost:8000/api/auth/login \
     -d "username=test@example.com&password=TestPass123!"
   ```

3. **Update API base URL untuk testing:**

   ```typescript
   // src/constants/api.ts

   // For Android Emulator, use 10.0.2.2
   // For iOS Simulator, use localhost
   // For Physical Device, use your computer's IP (e.g., 192.168.1.10)

   export const API_BASE_URL = __DEV__
     ? Platform.OS === "android"
       ? "http://10.0.2.2:8000/api" // Android Emulator
       : "http://localhost:8000/api" // iOS Simulator
     : "https://your-production-api.com/api";

   // Or use your computer's local IP for physical device:
   // ? 'http://192.168.1.10:8000/api'
   ```

4. **Find your local IP (for physical device):**

   ```bash
   # Windows
   ipconfig
   # Look for "IPv4 Address" under your active connection

   # Mac/Linux
   ifconfig
   # Look for "inet" under your active connection
   ```

5. **Test in app:**
   - Run `npm start`
   - Try register with new email
   - Try login with created account
   - Should navigate to Main screens

**Troubleshooting:**

- **Connection refused**: Check backend is running
- **Network error**: Check API_BASE_URL matches your setup
- **401 Unauthorized**: Check email/password correct
- **CORS error**: Backend should allow your origin

**Checklist:**

- [ ] Backend server running
- [ ] API_BASE_URL configured correctly
- [ ] Can register new user
- [ ] Can login successfully
- [ ] Navigates to Dashboard after login

**Expected Time:** 45 minutes

---

### ✅ Task 14: Implement Auto-login (30 min)

**Goal:** Keep user logged in after app restart

**Steps:**

Already implemented in `authStore.ts`! Just need to test:

1. **Login to app**
2. **Close app completely** (swipe away from recent apps)
3. **Reopen app**
4. **Should auto-login** (brief loading, then Dashboard)

**If not working, debug:**

```typescript
// src/store/authStore.ts
checkAuth: async () => {
  try {
    set({ isLoading: true });

    // Add logging
    const token = await AsyncStorage.getItem('auth_token');
    console.log('Token found:', !!token);

    if (token) {
      const userJson = await AsyncStorage.getItem('user');
      console.log('User found:', !!userJson);

      if (userJson) {
        const user = JSON.parse(userJson);
        set({ user, isAuthenticated: true });
      }
    }
  } catch (error) {
    console.error('Check auth error:', error);
  } finally {
    set({ isLoading: false });
  }
},
```

**Checklist:**

- [ ] Auto-login works after app restart
- [ ] Loading indicator shows briefly
- [ ] User data persists

**Expected Time:** 30 minutes

---

### ✅ Task 15: Test & Commit Phase 2 (30 min)

**Goal:** Verify auth flow and commit

**Test checklist:**

- [ ] Can register new account
- [ ] Can login
- [ ] Can logout
- [ ] Auto-login works
- [ ] Error messages show correctly
- [ ] Loading states work
- [ ] Navigation between Login/Register works

**Commit:**

```bash
git add .
git commit -m "feat: Phase 2 complete - Authentication screens"
git push origin main
```

**Progress: 30% (15/50 tasks)**

---

## 📱 PHASE 3: CORE SCREENS (Week 3)

### ✅ Task 16: Create Dashboard Layout (60 min)

**Goal:** Build role-based dashboard

**Steps:**

```typescript
// src/screens/Dashboard/DashboardScreen.tsx
import React, { useEffect, useState } from 'react';
import { View, StyleSheet, ScrollView, RefreshControl } from 'react-native';
import { Text, Card, Button, Chip, Surface } from 'react-native-paper';
import { MaterialCommunityIcons } from '@expo/vector-icons';
import { useAuthStore } from '../../store/authStore';
import { colors, spacing } from '../../constants/theme';

export default function DashboardScreen() {
  const user = useAuthStore((state) => state.user);
  const [refreshing, setRefreshing] = useState(false);

  const [stats, setStats] = useState({
    pending: 12,
    active: 8,
    completed: 24,
    new: 5,
  });

  const onRefresh = async () => {
    setRefreshing(true);
    // TODO: Fetch actual data from API
    setTimeout(() => setRefreshing(false), 1000);
  };

  useEffect(() => {
    // TODO: Fetch dashboard data
  }, []);

  return (
    <ScrollView
      style={styles.container}
      refreshControl={
        <RefreshControl refreshing={refreshing} onRefresh={onRefresh} />
      }
    >
      {/* Header */}
      <Surface style={styles.header}>
        <View>
          <Text variant="bodyMedium" style={styles.greeting}>
            Selamat Datang,
          </Text>
          <Text variant="headlineSmall" style={styles.name}>
            {user?.name}
          </Text>
          <Chip mode="outlined" compact style={styles.roleChip}>
            {user?.role}
          </Chip>
        </View>
        <MaterialCommunityIcons
          name="account-circle"
          size={56}
          color={colors.primary.main}
        />
      </Surface>

      {/* Stats Cards */}
      <View style={styles.statsContainer}>
        <StatCard
          icon="clock-outline"
          value={stats.pending}
          label="Pending"
          color={colors.warning.main}
        />
        <StatCard
          icon="play"
          value={stats.active}
          label="Active"
          color={colors.info.main}
        />
        <StatCard
          icon="check"
          value={stats.completed}
          label="Complete"
          color={colors.success.main}
        />
        <StatCard
          icon="new-box"
          value={stats.new}
          label="New"
          color={colors.danger.main}
        />
      </View>

      {/* Quick Actions */}
      <Text variant="titleMedium" style={styles.sectionTitle}>
        Quick Actions
      </Text>

      {user?.role === 'field_officer' && (
        <Card style={styles.card}>
          <Card.Content>
            <View style={styles.cardHeader}>
              <MaterialCommunityIcons
                name="alert"
                size={24}
                color={colors.danger.main}
              />
              <Text variant="titleMedium">Report Disaster</Text>
            </View>
            <Text variant="bodyMedium" style={styles.cardDescription}>
              Laporkan bencana yang terjadi di lapangan
            </Text>
          </Card.Content>
          <Card.Actions>
            <Button mode="contained" onPress={() => {}}>
              Lapor Sekarang
            </Button>
          </Card.Actions>
        </Card>
      )}

      {user?.role === 'driver' && (
        <Card style={styles.card}>
          <Card.Content>
            <View style={styles.cardHeader}>
              <MaterialCommunityIcons
                name="truck"
                size={24}
                color={colors.primary.main}
              />
              <Text variant="titleMedium">My Deliveries</Text>
            </View>
            <Text variant="bodyMedium" style={styles.cardDescription}>
              Lihat pengiriman yang assigned ke kamu
            </Text>
          </Card.Content>
          <Card.Actions>
            <Button mode="contained" onPress={() => {}}>
              Lihat Deliveries
            </Button>
          </Card.Actions>
        </Card>
      )}

      {/* Recent Activity (placeholder) */}
      <Text variant="titleMedium" style={styles.sectionTitle}>
        Recent Activity
      </Text>
      <Card style={styles.card}>
        <Card.Content>
          <Text variant="bodyMedium">No recent activity</Text>
        </Card.Content>
      </Card>
    </ScrollView>
  );
}

function StatCard({
  icon,
  value,
  label,
  color,
}: {
  icon: string;
  value: number;
  label: string;
  color: string;
}) {
  return (
    <Surface style={styles.statCard}>
      <MaterialCommunityIcons name={icon} size={28} color={color} />
      <Text variant="headlineMedium" style={[styles.statValue, { color }]}>
        {value}
      </Text>
      <Text variant="bodySmall" style={styles.statLabel}>
        {label}
      </Text>
    </Surface>
  );
}

const styles = StyleSheet.create({
  container: {
    flex: 1,
    backgroundColor: colors.background.default,
  },
  header: {
    flexDirection: 'row',
    justifyContent: 'space-between',
    alignItems: 'center',
    padding: spacing.lg,
    marginBottom: spacing.md,
  },
  greeting: {
    color: colors.text.secondary,
  },
  name: {
    fontWeight: '700',
    marginTop: spacing.xs,
  },
  roleChip: {
    marginTop: spacing.sm,
    alignSelf: 'flex-start',
  },
  statsContainer: {
    flexDirection: 'row',
    paddingHorizontal: spacing.md,
    gap: spacing.sm,
    marginBottom: spacing.lg,
  },
  statCard: {
    flex: 1,
    padding: spacing.md,
    borderRadius: 12,
    alignItems: 'center',
  },
  statValue: {
    fontWeight: '700',
    marginTop: spacing.xs,
  },
  statLabel: {
    color: colors.text.secondary,
    marginTop: spacing.xs,
  },
  sectionTitle: {
    paddingHorizontal: spacing.lg,
    marginBottom: spacing.md,
    fontWeight: '600',
  },
  card: {
    marginHorizontal: spacing.lg,
    marginBottom: spacing.md,
  },
  cardHeader: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: spacing.sm,
    marginBottom: spacing.sm,
  },
  cardDescription: {
    color: colors.text.secondary,
  },
});
```

**Checklist:**

- [ ] Dashboard shows user info
- [ ] Stats cards display
- [ ] Quick actions show (role-based)
- [ ] Pull-to-refresh works
- [ ] Layout looks good on phone

**Expected Time:** 60 minutes

---

### ✅ Task 17: Create Disaster Service & Store (45 min)

**Goal:** Setup API calls for disasters

**Steps:**

1. **Create Disaster Service:**

   ```typescript
   // src/services/disasterService.ts
   import api from "./api";
   import { API_ENDPOINTS } from "../constants/api";

   export interface Disaster {
     id: string;
     name: string;
     type: string;
     description: string;
     latitude: number;
     longitude: number;
     priority_score: number;
     status: string;
     affected_count: number;
     severity_level: string;
     created_at: string;
     created_by_name: string;
   }

   export interface DisasterListResponse {
     data: Disaster[];
     total: number;
     page: number;
     size: number;
   }

   class DisasterService {
     async getDisasters(page = 1, size = 20): Promise<DisasterListResponse> {
       const response = await api.get(API_ENDPOINTS.DISASTERS, {
         params: { skip: (page - 1) * size, limit: size },
       });
       return response.data;
     }

     async getDisasterById(id: string): Promise<Disaster> {
       const response = await api.get(API_ENDPOINTS.DISASTER_DETAIL(id));
       return response.data;
     }

     async createDisaster(data: any): Promise<Disaster> {
       const response = await api.post(API_ENDPOINTS.DISASTERS, data);
       return response.data;
     }

     async updateDisaster(id: string, data: any): Promise<Disaster> {
       const response = await api.put(API_ENDPOINTS.DISASTER_DETAIL(id), data);
       return response.data;
     }
   }

   export default new DisasterService();
   ```

2. **Update Disaster Store:**

   ```typescript
   // src/store/disasterStore.ts
   import { create } from "zustand";
   import disasterService, { Disaster } from "../services/disasterService";

   interface DisasterState {
     disasters: Disaster[];
     currentDisaster: Disaster | null;
     isLoading: boolean;
     error: string | null;

     // Actions
     fetchDisasters: () => Promise<void>;
     fetchDisasterById: (id: string) => Promise<void>;
     createDisaster: (data: any) => Promise<Disaster>;
     clearError: () => void;
   }

   export const useDisasterStore = create<DisasterState>((set, get) => ({
     disasters: [],
     currentDisaster: null,
     isLoading: false,
     error: null,

     fetchDisasters: async () => {
       set({ isLoading: true, error: null });
       try {
         const response = await disasterService.getDisasters();
         set({ disasters: response.data, isLoading: false });
       } catch (error: any) {
         set({
           error: error.response?.data?.detail || "Failed to fetch disasters",
           isLoading: false,
         });
       }
     },

     fetchDisasterById: async (id: string) => {
       set({ isLoading: true, error: null });
       try {
         const disaster = await disasterService.getDisasterById(id);
         set({ currentDisaster: disaster, isLoading: false });
       } catch (error: any) {
         set({
           error: error.response?.data?.detail || "Failed to fetch disaster",
           isLoading: false,
         });
       }
     },

     createDisaster: async (data: any) => {
       set({ isLoading: true, error: null });
       try {
         const disaster = await disasterService.createDisaster(data);
         set((state) => ({
           disasters: [disaster, ...state.disasters],
           isLoading: false,
         }));
         return disaster;
       } catch (error: any) {
         set({
           error: error.response?.data?.detail || "Failed to create disaster",
           isLoading: false,
         });
         throw error;
       }
     },

     clearError: () => set({ error: null }),
   }));
   ```

**Checklist:**

- [ ] Disaster service created
- [ ] Disaster store updated
- [ ] TypeScript types correct
- [ ] No compilation errors

**Expected Time:** 45 minutes

---

Ini baru **Task 1-17 (dari 50 total)**.

Apakah format ini sudah cukup jelas untuk Terik? Atau saya lanjutkan dengan semua 50 tasks sekarang?

Format ini memakan banyak token, jadi saya bisa:

1. **Lanjutkan semua 50 tasks** (akan jadi file 200+ halaman)
2. **Buat versi summary** (hanya daftar tasks tanpa detail code)
3. **Buat per-phase** (pisah jadi 6 files terpisah)

Mana yang kamu prefer?


---

### ?? REMAINING TASKS SUMMARY (Task 18-50)

#### **Phase 3: Core Screens (Lanjutan) - Tasks 18-25**

**Task 18-25:** Complete remaining core screens (Disaster List, Detail, Map, Components)
- Reference detail tasks in Phase 1-2 above
- Total time: ~8.5 hours

#### **Phase 4: Reporting & Assessment - Tasks 26-35**
**Task 26-35:** Report & Assessment forms with photo upload
- Total time: ~10.75 hours

#### **Phase 5: Delivery & Tracking - Tasks 36-45**
**Task 36-45:** Delivery screens with GPS tracking
- Total time: ~13.25 hours

#### **Phase 6: Polish & Deploy - Tasks 46-50**
**Task 46-50:** Push notifications, build, deploy
- Total time: ~6.25 hours

---

## ?? TOTAL TIME: 48 hours (6 weeks � 8 hours/week)

Detailed breakdown ada di README untuk setiap task.

**Progress Tracker:** ___% (___/50 tasks complete)

---

**Last Updated:** 30 Desember 2024  
**For:** Terik (Frontend Developer)  
**Status:** ? Ready to Start
