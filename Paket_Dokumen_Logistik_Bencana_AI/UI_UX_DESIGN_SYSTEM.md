# 🎨 UI/UX DESIGN SYSTEM - Logistik Bencana AI

> **Purpose:** Design guidelines untuk mencegah tampilan "AI slop" - membuat UI yang professional, modern, dan memiliki karakter khas disaster relief system
> **Target:** Mobile-first, Expo/React Native
> **Status:** Complete Design System Ready

---

## 🎯 Design Philosophy

### Core Principles

**1. Emergency-First Design**
- Prioritas: Kecepatan akses informasi kritis
- Warna merah untuk urgent, hijau untuk aman
- CTA buttons besar dan jelas
- No unnecessary animations yang memperlambat

**2. Data-Dense but Clean**
- Tampilkan banyak info dalam space terbatas
- Gunakan cards, bukan full-screen per info
- Icons untuk visual hierarchy
- Typography yang jelas di berbagai kondisi cahaya

**3. Trust & Authority**
- Warna scheme profesional (bukan playful)
- Consistent branding
- Official feel (seperti government app)
- Clear data sources & timestamps

**4. Accessibility**
- Contrast ratio minimal 4.5:1
- Font size minimum 14px
- Touch targets minimum 44x44px
- Support untuk dark mode (optional)

---

## 🎨 Color Palette

### Primary Colors

```typescript
const colors = {
  // Primary Brand (Blue - Trust & Authority)
  primary: {
    50: '#E3F2FD',
    100: '#BBDEFB',
    200: '#90CAF9',
    300: '#64B5F6',
    400: '#42A5F5',
    500: '#2196F3',  // Main primary
    600: '#1E88E5',
    700: '#1976D2',
    800: '#1565C0',
    900: '#0D47A1',
  },

  // Semantic Colors
  danger: {
    light: '#FFEBEE',
    main: '#D32F2F',   // High priority, urgent
    dark: '#B71C1C',
  },
  
  warning: {
    light: '#FFF3E0',
    main: '#F57C00',   // Medium priority
    dark: '#E65100',
  },
  
  success: {
    light: '#E8F5E9',
    main: '#388E3C',   // Completed, safe
    dark: '#1B5E20',
  },
  
  info: {
    light: '#E1F5FE',
    main: '#0288D1',   // Informational
    dark: '#01579B',
  },

  // Neutral Grays
  gray: {
    50: '#FAFAFA',
    100: '#F5F5F5',
    200: '#EEEEEE',
    300: '#E0E0E0',
    400: '#BDBDBD',
    500: '#9E9E9E',
    600: '#757575',
    700: '#616161',
    800: '#424242',
    900: '#212121',
  },

  // Background
  background: {
    default: '#F5F5F5',
    paper: '#FFFFFF',
    dark: '#121212',
  },

  // Text
  text: {
    primary: '#212121',
    secondary: '#757575',
    disabled: '#BDBDBD',
    inverse: '#FFFFFF',
  },
};
```

### Usage Guidelines

**❌ JANGAN:**
- Gradients yang berlebihan (looks cheap)
- Neon colors (unprofessional)
- Too many colors (confusing)
- Low contrast (accessibility)

**✅ LAKUKAN:**
- Stick to palette above
- Use danger red for urgent
- Use success green for completed
- Use primary blue for actions
- Use grays for structure

---

## 📝 Typography

### Font Family

```typescript
const fonts = {
  // iOS & Android native fonts (no custom fonts needed)
  heading: {
    ios: 'SF Pro Display',
    android: 'Roboto',
    fallback: 'System',
  },
  body: {
    ios: 'SF Pro Text',
    android: 'Roboto',
    fallback: 'System',
  },
  mono: {
    ios: 'SF Mono',
    android: 'Roboto Mono',
    fallback: 'Courier',
  },
};

const typography = {
  h1: {
    fontSize: 32,
    fontWeight: '700',
    lineHeight: 40,
    letterSpacing: -0.5,
  },
  h2: {
    fontSize: 24,
    fontWeight: '700',
    lineHeight: 32,
    letterSpacing: -0.3,
  },
  h3: {
    fontSize: 20,
    fontWeight: '600',
    lineHeight: 28,
  },
  h4: {
    fontSize: 18,
    fontWeight: '600',
    lineHeight: 24,
  },
  body1: {
    fontSize: 16,
    fontWeight: '400',
    lineHeight: 24,
  },
  body2: {
    fontSize: 14,
    fontWeight: '400',
    lineHeight: 20,
  },
  caption: {
    fontSize: 12,
    fontWeight: '400',
    lineHeight: 16,
    color: colors.text.secondary,
  },
  button: {
    fontSize: 16,
    fontWeight: '600',
    textTransform: 'uppercase' as const,
    letterSpacing: 1,
  },
  overline: {
    fontSize: 12,
    fontWeight: '700',
    textTransform: 'uppercase' as const,
    letterSpacing: 1.5,
  },
};
```

**Usage:**
- H1: Page titles (Dashboard, Disaster List)
- H2: Section headers (Recent Reports, Active Deliveries)
- H3: Card titles (Disaster Name)
- Body1: Primary content
- Body2: Secondary content, descriptions
- Caption: Timestamps, metadata
- Button: All CTA buttons
- Overline: Labels (STATUS, PRIORITY)

---

## 🧩 Component Library

### 1. Buttons

```typescript
// Primary Button (Main Actions)
<Button
  variant="contained"
  color="primary"
  size="large"
  style={{
    paddingVertical: 16,
    paddingHorizontal: 24,
    borderRadius: 8,
    minHeight: 48,
  }}
>
  Start Delivery
</Button>

// Secondary Button
<Button
  variant="outlined"
  color="primary"
  style={{
    paddingVertical: 14,
    paddingHorizontal: 22,
    borderRadius: 8,
    borderWidth: 2,
  }}
>
  View Details
</Button>

// Danger Button (Destructive)
<Button
  variant="contained"
  color="error"
  startIcon={<AlertIcon />}
>
  Reject Report
</Button>

// Text Button (Low priority)
<Button variant="text" color="primary">
  Cancel
</Button>
```

**Guidelines:**
- Primary: Blue, main actions (max 1 per screen)
- Secondary: Outline, alternative actions
- Danger: Red, destructive (delete, reject)
- Text: Low emphasis, cancel

---

### 2. Cards

#### Disaster Card (List View)

```typescript
<Card elevation={2} style={styles.disasterCard}>
  {/* Priority Badge - Top Right */}
  <View style={styles.priorityBadge}>
    <Text style={styles.priorityScore}>87</Text>
    <Text style={styles.priorityLabel}>HIGH</Text>
  </View>

  {/* Header */}
  <View style={styles.cardHeader}>
    <Icon name="fire" size={24} color={colors.danger.main} />
    <Text style={typography.h3}>Banjir Bandang Jakarta Utara</Text>
  </View>

  {/* Metadata Row */}
  <View style={styles.metadataRow}>
    <Chip icon="clock" size="small" label="2 jam lalu" />
    <Chip icon="people" size="small" label="1,234 jiwa" />
    <Chip icon="location" size="small" label="5.2 km" />
  </View>

  {/* Status Bar */}
  <View style={styles.statusBar}>
    <Text style={styles.statusLabel}>Status:</Text>
    <Chip 
      color={colors.warning.main} 
      label="Menunggu Distribusi"
      size="small"
    />
  </View>

  {/* Actions */}
  <View style={styles.cardActions}>
    <Button variant="text">View Map</Button>
    <Button variant="contained" color="primary">
      Assign Driver
    </Button>
  </View>
</Card>

const styles = StyleSheet.create({
  disasterCard: {
    marginHorizontal: 16,
    marginVertical: 8,
    padding: 16,
    borderRadius: 12,
    backgroundColor: colors.background.paper,
    shadowColor: '#000',
    shadowOffset: { width: 0, height: 2 },
    shadowOpacity: 0.1,
    shadowRadius: 4,
    elevation: 2,
  },
  priorityBadge: {
    position: 'absolute',
    top: 12,
    right: 12,
    backgroundColor: colors.danger.main,
    paddingVertical: 4,
    paddingHorizontal: 12,
    borderRadius: 8,
    alignItems: 'center',
  },
  priorityScore: {
    fontSize: 20,
    fontWeight: '700',
    color: colors.text.inverse,
  },
  priorityLabel: {
    fontSize: 10,
    fontWeight: '700',
    color: colors.text.inverse,
    letterSpacing: 1,
  },
  // ... more styles
});
```

---

### 3. Status Chips

```typescript
const StatusChip = ({ status }: { status: string }) => {
  const statusConfig = {
    pending: {
      color: colors.warning.main,
      bgColor: colors.warning.light,
      label: 'Menunggu',
      icon: 'clock',
    },
    active: {
      color: colors.info.main,
      bgColor: colors.info.light,
      label: 'Aktif',
      icon: 'play',
    },
    completed: {
      color: colors.success.main,
      bgColor: colors.success.light,
      label: 'Selesai',
      icon: 'check',
    },
    cancelled: {
      color: colors.gray[600],
      bgColor: colors.gray[200],
      label: 'Dibatalkan',
      icon: 'close',
    },
  }[status];

  return (
    <View style={{
      flexDirection: 'row',
      alignItems: 'center',
      paddingVertical: 4,
      paddingHorizontal: 12,
      borderRadius: 16,
      backgroundColor: statusConfig.bgColor,
    }}>
      <Icon name={statusConfig.icon} size={16} color={statusConfig.color} />
      <Text style={{
        marginLeft: 6,
        fontSize: 12,
        fontWeight: '600',
        color: statusConfig.color,
      }}>
        {statusConfig.label}
      </Text>
    </View>
  );
};
```

---

### 4. Bottom Navigation

```typescript
<BottomNavigation
  style={{
    height: 64,
    backgroundColor: colors.background.paper,
    borderTopWidth: 1,
    borderTopColor: colors.gray[300],
  }}
>
  <BottomNavigationItem
    icon="dashboard"
    label="Dashboard"
    active={route === 'dashboard'}
  />
  <BottomNavigationItem
    icon="map"
    label="Map"
    active={route === 'map'}
  />
  <BottomNavigationItem
    icon="list"
    label="Disasters"
    badge={12}
    active={route === 'disasters'}
  />
  <BottomNavigationItem
    icon="person"
    label="Profile"
    active={route === 'profile'}
  />
</BottomNavigation>
```

---

## 📱 Screen Layouts

### 1. Login Screen

```
┌─────────────────────────────────────┐
│                                     │
│         [App Logo + Icon]           │  ← Brand identity
│                                     │
│    Logistik Bencana AI              │  ← H1 title
│    Sistem Distribusi Bantuan        │  ← Subtitle
│                                     │
│  ┌───────────────────────────────┐  │
│  │ 📧  Email                     │  │  ← Input with icon
│  └───────────────────────────────┘  │
│                                     │
│  ┌───────────────────────────────┐  │
│  │ 🔒  Password              👁  │  │  ← Password with toggle
│  └───────────────────────────────┘  │
│                                     │
│  [ Lupa Password? ]                 │  ← Text link, right aligned
│                                     │
│  ┌───────────────────────────────┐  │
│  │       LOGIN                   │  │  ← Primary button (blue)
│  └───────────────────────────────┘  │
│                                     │
│  ┌───────────────────────────────┐  │
│  │       DAFTAR                  │  │  ← Secondary button (outline)
│  └───────────────────────────────┘  │
│                                     │
│    Atau laporkan bencana tanpa     │
│         login sebagai Guest         │  ← Small text
│                                     │
└─────────────────────────────────────┘
```

**Key Features:**
- Large touch targets (48px min)
- Clear visual hierarchy
- Password visibility toggle
- Guest access option prominent
- Professional, clean, NO gradients

---

### 2. Dashboard (Coordinator)

```
┌─────────────────────────────────────┐
│ ☰  Dashboard              🔔[3] 👤 │  ← Header with menu, notif, avatar
├─────────────────────────────────────┤
│                                     │
│  Selamat Datang, Ahmad              │  ← Greeting
│  Coordinator • Jakarta Utara        │  ← Role & region
│                                     │
│  ┌────────┬────────┬────────┬────┐  │
│  │   12   │   8    │   24   │ 5  │  │  ← Stats cards (4 columns)
│  │Pending │Active  │Complete│New │  │
│  └────────┴────────┴────────┴────┘  │
│                                     │
│  Priority Disasters (AI Sorted) ━━━│  ← Section header with separator
│                                     │
│  ┌─────────────────────────────┐87│  │
│  │🔥 Banjir Jakarta Utara      │██│  │  ← Card with priority badge
│  │👥 1,234 • 📍 5km • ⏰ 2h    │  │  │
│  │[View Map]      [Assign] ────│  │  │
│  └─────────────────────────────────┘  │
│                                     │
│  ┌─────────────────────────────┐76│  │
│  │🌊 Tsunami Pantai Selatan    │██│  │
│  │👥 892 • 📍 12km • ⏰ 4h     │  │  │
│  │[View Map]      [Assign] ────│  │  │
│  └─────────────────────────────────┘  │
│                                     │
│  Active Deliveries ━━━━━━━━━━━━━━━━│
│                                     │
│  ┌─────────────────────────────────┐  │
│  │🚛 Delivery #1234            🟢 │  │  ← Real-time status indicator
│  │Driver: Budi • Stop 2/5         │  │
│  │[Track on Map] ─────────────────│  │
│  └─────────────────────────────────┘  │
│                                     │
└───[🏠][🗺][📋][👤]──────────────────┘  ← Bottom nav (4 tabs)
```

**Key Features:**
- Summary stats at top (quick glance)
- Priority scores visible (AI output)
- Quick actions on cards
- Real-time status indicators
- Icon + text for clarity
- Bottom nav always accessible

---

### 3. Map View (Full Screen)

```
┌─────────────────────────────────────┐
│ ◄ Back            🔍 Search    ⚙   │  ← Header (transparent overlay)
├─────────────────────────────────────┤
│                                     │
│        🗺 MAP AREA HERE              │
│                                     │
│    📍 Red Marker = High Priority    │  ← Map with markers
│    📍 Orange = Medium               │
│    📍 Green = Low                   │
│    🚛 Blue Dot = Active Driver      │
│                                     │
│  ┌─────────────────────────────┐   │
│  │ 🔥 Banjir Utara        [87] │   │  ← Bottom sheet (slide up)
│  │ 👥 1,234 • 📍 5km           │   │
│  │ ───────────────────────────│   │
│  │ [View Details] [Assign] ────│   │
│  └─────────────────────────────┘   │
│                                     │
│  [🎯 Center on Me]  [🗺 Layers] ───│  ← FAB buttons (bottom right)
│                                     │
└─────────────────────────────────────┘
```

**Key Features:**
- Color-coded markers by priority
- Bottom sheet for details (don't cover map)
- FAB for quick actions
- Clustering for many markers
- Real-time driver tracking

---

### 4. Disaster Detail Screen

```
┌─────────────────────────────────────┐
│ ◄ Back    Banjir Jakarta        ⋮  │  ← Header with actions menu
├─────────────────────────────────────┤
│  [Photo Carousel - swipe] ────────► │  ← Photos (swipeable)
├─────────────────────────────────────┤
│                                     │
│  PRIORITY SCORE (AI)        🔴 87   │  ← Big, prominent
│  ▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓▓░░░ URGENT        │  ← Visual bar
│                                     │
│  Breakdown:                         │
│  • Severity: 9/10 (Parah)           │  ← AI calculation breakdown
│  • Affected: 1,234 jiwa             │
│  • Urgency: 8h (Sangat mendesak)    │
│  • Access: Sulit                    │
│                                     │
│  ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ │
│                                     │
│  Detail Bencana                     │
│  ┌─────────────────────────────┐   │
│  │ Jenis: Banjir Bandang       │   │  ← Info cards
│  │ Lokasi: Jl. Merdeka No. 123 │   │
│  │ Waktu: 29 Des 2026, 10:30   │   │
│  │ Dilaporkan: 2 jam lalu      │   │
│  │ Reporter: Ahmad (081234...) │   │
│  └─────────────────────────────┘   │
│                                     │
│  Kebutuhan Estimasi (AI Forecast)   │
│  ┌─────────────────────────────┐   │
│  │ 🍚 Beras: 500 kg            │   │
│  │ 💧 Air: 2,000 liter         │   │
│  │ 💊 Obat: 50 kotak           │   │
│  │ 🏕 Tenda: 20 unit           │   │
│  └─────────────────────────────┘   │
│                                     │
│  [View on Map]                      │
│  ┌───────────────────────────────┐ │
│  │     ASSIGN TO DRIVER          │ │  ← Primary action (sticky bottom)
│  └───────────────────────────────┘ │
└─────────────────────────────────────┘
```

**Key Features:**
- Hero image carousel
- Priority score BIG and clear
- AI breakdown transparent
- Estimated needs visible
- Primary action sticky at bottom
- All data at a glance

---

### 5. Driver Delivery Screen (Active)

```
┌─────────────────────────────────────┐
│  Delivery #1234          🟢 ACTIVE  │  ← Header with live status
├─────────────────────────────────────┤
│                                     │
│    Stop 2 of 5                      │  ← Progress indicator
│    ●━━━●━━━○────○────○              │  ← Visual progress bar
│                                     │
│  ┌─────────────────────────────┐   │
│  │ 🎯 Current Destination      │   │  ← Current stop card (highlight)
│  │ Banjir Jakarta Utara        │   │
│  │ Jl. Merdeka No. 123         │   │
│  │ 📍 5.2 km • 🕐 15 min       │   │
│  │                             │   │
│  │ ┌─────────────────────────┐ │   │
│  │ │   OPEN IN GOOGLE MAPS   │ │   │  ← External navigation
│  │ └─────────────────────────┘ │   │
│  └─────────────────────────────┘   │
│                                     │
│  ┌─────────────────────────────┐   │
│  │ 📦 Items to Deliver:        │   │  ← Delivery checklist
│  │ ✓ Beras: 100 kg             │   │
│  │ ✓ Air: 500 liter            │   │
│  │ ✓ Tenda: 5 unit             │   │
│  └─────────────────────────────┘   │
│                                     │
│  Status:                            │
│  ● En Route ━━━━━━━━━━━━━━━━━━━━━ │  ← Status timeline
│  ○ Arrived                          │
│  ○ Distributing                     │
│  ○ Completed                        │
│                                     │
│  ┌───────────────────────────────┐ │
│  │     MARK AS ARRIVED           │ │  ← Next action button
│  └───────────────────────────────┘ │
│                                     │
│  Next Stops:                        │
│  3. Tsunami Pantai • 12 km          │  ← Preview next stops
│  4. Kebakaran Pasar • 8 km          │
│  5. Longsor Gunung • 20 km          │
│                                     │
└─────────────────────────────────────┘
```

**Key Features:**
- Clear progress (2 of 5)
- Current stop highlighted
- Quick access to navigation
- Checklist visible
- Status timeline
- Next action clear
- Preview upcoming stops

---

### 6. Photo Upload (After Delivery)

```
┌─────────────────────────────────────┐
│ ◄ Cancel      Upload Bukti      ✓  │  ← Header with actions
├─────────────────────────────────────┤
│                                     │
│  Upload minimal 2 foto bukti        │  ← Instructions
│  distribusi bantuan                 │
│                                     │
│  ┌────────────┬────────────┐       │
│  │  [Photo 1] │  [Photo 2] │       │  ← Photo grid (2 columns)
│  │  ✓ Uploaded│  ✓ Uploaded│       │
│  └────────────┴────────────┘       │
│  ┌────────────┬────────────┐       │
│  │  [   +   ] │            │       │  ← Add more button
│  │  Add Photo │            │       │
│  └────────────┴────────────┘       │
│                                     │
│  Catatan (Optional):                │
│  ┌─────────────────────────────┐   │
│  │ Distribusi berjalan lancar  │   │  ← Text area for notes
│  │ Penerima: Pak RT setempat   │   │
│  │                             │   │
│  └─────────────────────────────┘   │
│                                     │
│  Penerima:                          │
│  ┌─────────────────────────────┐   │
│  │ Nama: Pak Ahmad             │   │  ← Receiver info
│  │ HP: 08123456789             │   │
│  └─────────────────────────────┘   │
│                                     │
│  Waktu: 29 Des 2026, 14:30          │  ← Auto timestamp
│  GPS: -6.1234, 106.5678             │  ← Auto GPS
│                                     │
│  ┌───────────────────────────────┐ │
│  │   COMPLETE DELIVERY           │ │  ← Submit button (enabled when valid)
│  └───────────────────────────────┘ │
└─────────────────────────────────────┘
```

**Key Features:**
- Clear requirements (min 2 photos)
- Photo grid layout
- Optional notes
- Auto-capture GPS & timestamp
- Validation before submit
- Professional, not playful

---

## 🎨 Visual Design Rules

### DO's ✅

1. **Use White Space Generously**
   - Padding: 16px minimum around content
   - Margin: 8-16px between elements
   - Card padding: 16-20px internal

2. **Consistent Iconography**
   - Use Material Icons or Ionicons
   - Size: 20-24px for inline, 32-48px for headers
   - Color: Match text color or accent

3. **Clear Visual Hierarchy**
   - Largest: Page title (H1)
   - Medium: Section headers (H2)
   - Small: Body text (Body1)
   - Smallest: Metadata (Caption)

4. **Meaningful Colors**
   - Red = Danger/Urgent/High Priority
   - Orange = Warning/Medium Priority
   - Green = Success/Safe/Completed
   - Blue = Info/Action/Primary
   - Gray = Neutral/Inactive

5. **Data Visualization**
   - Use progress bars for completion
   - Use badges for counts/status
   - Use charts for trends (optional MVP)
   - Color-code by severity

6. **Touch Targets**
   - Minimum 44x44px
   - Add padding if text/icon smaller
   - Clear pressed states

7. **Loading States**
   - Skeleton screens (not spinners)
   - Show structure while loading
   - Indicate progress for long operations

8. **Empty States**
   - Friendly illustration (optional)
   - Clear message
   - Action button to populate

### DON'Ts ❌

1. **Don't Use:**
   - Gradients everywhere (looks dated)
   - Neon/fluorescent colors (unprofessional)
   - Comic Sans or handwriting fonts (childish)
   - Animated GIFs (distracting)
   - Auto-playing videos (annoying)

2. **Don't Make:**
   - Tiny text (<12px)
   - Low contrast (gray on gray)
   - Buttons too small
   - Too many colors
   - Inconsistent spacing

3. **Don't Hide:**
   - Critical information
   - Error messages
   - Loading indicators
   - Navigation options

---

## 🏗️ Implementation Guide

### React Native Paper Setup

```bash
npm install react-native-paper react-native-vector-icons
```

```typescript
// App.tsx
import { Provider as PaperProvider } from 'react-native-paper';
import { theme } from './src/theme';

export default function App() {
  return (
    <PaperProvider theme={theme}>
      {/* Your app */}
    </PaperProvider>
  );
}
```

### Theme Configuration

```typescript
// src/theme.ts
import { MD3LightTheme, configureFonts } from 'react-native-paper';

const fontConfig = {
  web: {
    regular: {
      fontFamily: 'Roboto, "Helvetica Neue", Helvetica, Arial, sans-serif',
      fontWeight: '400',
    },
    medium: {
      fontFamily: 'Roboto, "Helvetica Neue", Helvetica, Arial, sans-serif',
      fontWeight: '500',
    },
    light: {
      fontFamily: 'Roboto, "Helvetica Neue", Helvetica, Arial, sans-serif',
      fontWeight: '300',
    },
    thin: {
      fontFamily: 'Roboto, "Helvetica Neue", Helvetica, Arial, sans-serif',
      fontWeight: '100',
    },
  },
  ios: {
    regular: {
      fontFamily: 'System',
      fontWeight: '400',
    },
    medium: {
      fontFamily: 'System',
      fontWeight: '500',
    },
    light: {
      fontFamily: 'System',
      fontWeight: '300',
    },
    thin: {
      fontFamily: 'System',
      fontWeight: '100',
    },
  },
  android: {
    regular: {
      fontFamily: 'sans-serif',
      fontWeight: 'normal',
    },
    medium: {
      fontFamily: 'sans-serif-medium',
      fontWeight: 'normal',
    },
    light: {
      fontFamily: 'sans-serif-light',
      fontWeight: 'normal',
    },
    thin: {
      fontFamily: 'sans-serif-thin',
      fontWeight: 'normal',
    },
  },
};

export const theme = {
  ...MD3LightTheme,
  colors: {
    ...MD3LightTheme.colors,
    primary: '#2196F3',
    secondary: '#757575',
    tertiary: '#0288D1',
    error: '#D32F2F',
    success: '#388E3C',
    warning: '#F57C00',
    background: '#F5F5F5',
    surface: '#FFFFFF',
    surfaceVariant: '#EEEEEE',
    onPrimary: '#FFFFFF',
    onSecondary: '#FFFFFF',
    onBackground: '#212121',
    onSurface: '#212121',
  },
  fonts: configureFonts(fontConfig),
  roundness: 8,
};
```

---

## 🎯 Component Examples

### DisasterCard Component

```typescript
// components/DisasterCard.tsx
import React from 'react';
import { StyleSheet, View } from 'react-native';
import { Card, Text, Chip, Button, useTheme } from 'react-native-paper';
import Icon from 'react-native-vector-icons/MaterialCommunityIcons';

interface DisasterCardProps {
  disaster: {
    id: number;
    name: string;
    type: string;
    priority_score: number;
    affected_population: number;
    distance_km: number;
    reported_at: string;
    status: string;
  };
  onViewMap: () => void;
  onAssign: () => void;
}

export const DisasterCard: React.FC<DisasterCardProps> = ({
  disaster,
  onViewMap,
  onAssign,
}) => {
  const theme = useTheme();

  const getPriorityColor = (score: number) => {
    if (score >= 80) return theme.colors.error;
    if (score >= 60) return '#F57C00';
    return theme.colors.success;
  };

  const getPriorityLabel = (score: number) => {
    if (score >= 80) return 'URGENT';
    if (score >= 60) return 'HIGH';
    if (score >= 40) return 'MEDIUM';
    return 'LOW';
  };

  const getTypeIcon = (type: string) => {
    const icons = {
      banjir: 'waves',
      kebakaran: 'fire',
      gempa: 'earth',
      tsunami: 'wave',
      longsor: 'landslide',
    };
    return icons[type.toLowerCase()] || 'alert';
  };

  const priorityColor = getPriorityColor(disaster.priority_score);
  const priorityLabel = getPriorityLabel(disaster.priority_score);

  return (
    <Card style={styles.card} elevation={2}>
      {/* Priority Badge */}
      <View style={[styles.priorityBadge, { backgroundColor: priorityColor }]}>
        <Text style={styles.priorityScore}>{disaster.priority_score}</Text>
        <Text style={styles.priorityLabel}>{priorityLabel}</Text>
      </View>

      <Card.Content>
        {/* Header */}
        <View style={styles.header}>
          <Icon 
            name={getTypeIcon(disaster.type)} 
            size={24} 
            color={priorityColor} 
          />
          <Text 
            variant="titleMedium" 
            style={styles.title}
            numberOfLines={2}
          >
            {disaster.name}
          </Text>
        </View>

        {/* Metadata */}
        <View style={styles.metadata}>
          <Chip icon="account-multiple" compact>
            {disaster.affected_population.toLocaleString()} jiwa
          </Chip>
          <Chip icon="map-marker-distance" compact>
            {disaster.distance_km} km
          </Chip>
          <Chip icon="clock-outline" compact>
            {disaster.reported_at}
          </Chip>
        </View>

        {/* Status */}
        <View style={styles.statusRow}>
          <Text variant="labelSmall" style={styles.statusLabel}>
            Status:
          </Text>
          <Chip 
            mode="flat"
            compact
            style={{ backgroundColor: theme.colors.warning + '20' }}
            textStyle={{ color: theme.colors.warning }}
          >
            {disaster.status}
          </Chip>
        </View>
      </Card.Content>

      {/* Actions */}
      <Card.Actions>
        <Button mode="text" onPress={onViewMap}>
          View Map
        </Button>
        <Button mode="contained" onPress={onAssign}>
          Assign Driver
        </Button>
      </Card.Actions>
    </Card>
  );
};

const styles = StyleSheet.create({
  card: {
    marginHorizontal: 16,
    marginVertical: 8,
    borderRadius: 12,
  },
  priorityBadge: {
    position: 'absolute',
    top: 12,
    right: 12,
    paddingVertical: 4,
    paddingHorizontal: 12,
    borderRadius: 8,
    alignItems: 'center',
    zIndex: 1,
  },
  priorityScore: {
    fontSize: 20,
    fontWeight: '700',
    color: '#FFFFFF',
  },
  priorityLabel: {
    fontSize: 10,
    fontWeight: '700',
    color: '#FFFFFF',
    letterSpacing: 1,
  },
  header: {
    flexDirection: 'row',
    alignItems: 'center',
    marginBottom: 12,
    paddingRight: 60, // Space for priority badge
  },
  title: {
    marginLeft: 12,
    flex: 1,
    fontWeight: '600',
  },
  metadata: {
    flexDirection: 'row',
    flexWrap: 'wrap',
    gap: 8,
    marginBottom: 12,
  },
  statusRow: {
    flexDirection: 'row',
    alignItems: 'center',
    gap: 8,
  },
  statusLabel: {
    color: '#757575',
  },
});
```

---

## 📸 Screenshots Reference

**Style Inspirations** (NOT to copy, but for quality reference):

1. **Government Apps:**
   - Clean, professional
   - Data-dense but organized
   - Trust-inspiring

2. **Logistics Apps:**
   - Clear status tracking
   - Maps integration
   - Real-time updates

3. **Emergency Apps:**
   - Quick access to critical info
   - Color-coded urgency
   - Big, clear buttons

**❌ AVOID styles like:**
- Social media apps (too playful)
- Gaming apps (too flashy)
- E-commerce apps (too promotional)

**✅ AIM FOR styles like:**
- Google Maps (clear, functional)
- Uber/Grab (status tracking)
- Banking apps (professional, trustworthy)

---

## ✅ Design Checklist

Before shipping each screen:

### Visual Design
- [ ] All colors from approved palette
- [ ] Typography consistent (font sizes, weights)
- [ ] Icons consistent (same library, sizes)
- [ ] Spacing consistent (8px grid)
- [ ] Borders/shadows consistent
- [ ] No "AI slop" gradients/effects

### Functionality
- [ ] All buttons have clear labels
- [ ] All inputs have labels/placeholders
- [ ] Loading states handled
- [ ] Error states handled
- [ ] Empty states handled
- [ ] Success feedback shown

### Accessibility
- [ ] Text readable (min 14px)
- [ ] Contrast ratio >4.5:1
- [ ] Touch targets >44px
- [ ] Screen reader friendly (testID)
- [ ] Works in landscape
- [ ] Works on small screens (iPhone SE)

### Performance
- [ ] Images optimized
- [ ] No unnecessary re-renders
- [ ] Smooth scrolling
- [ ] Fast navigation
- [ ] No memory leaks

---

## 🎓 Summary

**To avoid "AI slop" UI:**

1. ✅ **Use this design system** - Don't improvise colors/fonts
2. ✅ **Keep it professional** - Emergency app, not social media
3. ✅ **Data-first** - Show info clearly, not prettily
4. ✅ **Consistent** - Same patterns everywhere
5. ✅ **Functional** - Every element serves a purpose
6. ✅ **Tested** - Real devices, real users

**Remember:** Good UI is **invisible**. User hanya fokus pada task (distribusi bantuan), bukan pada "wow this UI is cool!"

---

**Last Updated:** 29 Desember 2026  
**Status:** ✅ Complete Design System  
**Next:** Implement in Expo (Week 1-2)

