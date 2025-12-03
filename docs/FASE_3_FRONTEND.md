# Fase 3: Frontend React/TypeScript

## 📋 Índice

- [Visión General](#visión-general)
- [Decisiones de Arquitectura](#decisiones-de-arquitectura)
- [Stack Tecnológico](#stack-tecnológico)
- [Estructura del Proyecto](#estructura-del-proyecto)
- [Componentes Principales](#componentes-principales)
- [Gestión de Estado](#gestión-de-estado)
- [Integración con API](#integración-con-api)
- [Guía de Ejecución](#guía-de-ejecución)
- [Próximos Pasos](#próximos-pasos)

---

## Visión General

La Fase 3 implementa la interfaz de usuario completa de la Mining Analytics Platform utilizando React 18, TypeScript 5, y Vite como bundler. El frontend consume la API REST desarrollada en la Fase 2.1 y proporciona una experiencia de usuario moderna, responsiva y profesional.

### Objetivos Cumplidos

✅ Configuración completa de Vite con proxy al backend  
✅ Sistema de diseño con TailwindCSS y tema corporativo  
✅ Arquitectura de componentes escalable y reutilizable  
✅ Gestión de estado con Zustand y React Query  
✅ Autenticación con guards de rutas (mock hasta Fase 6)  
✅ Tres páginas principales: Dashboard, Process Data, Analytics  
✅ Integración completa con API REST del backend  

---

## Decisiones de Arquitectura

### 1. **Vite vs Create React App**

**Decisión:** Vite  
**Razón:**
- ⚡ **Performance**: Hot Module Replacement (HMR) instantáneo
- 🚀 **Build Speed**: 10-100x más rápido que Webpack
- 📦 **Bundle Size**: Optimización automática con tree-shaking
- 🔧 **Configuración**: Minimal config, soporte nativo para TypeScript

### 2. **TypeScript Strict Mode**

**Decisión:** TypeScript con `strict: true`  
**Razón:**
- 🛡️ **Type Safety**: Prevención de errores en tiempo de compilación
- 📚 **Documentación**: Los tipos sirven como documentación viva
- 🔄 **Refactoring**: Cambios seguros con autocompletado
- 👥 **Colaboración**: Contratos claros entre componentes

### 3. **TailwindCSS vs CSS-in-JS**

**Decisión:** TailwindCSS  
**Razón:**
- 🎨 **Utility-First**: Desarrollo rápido sin context switching
- 📏 **Consistencia**: Sistema de diseño predefinido
- 🗜️ **Bundle Size**: PurgeCSS elimina CSS no utilizado
- 🔧 **Customización**: Tema corporativo fácil de mantener

### 4. **React Query (TanStack Query)**

**Decisión:** React Query para data fetching  
**Razón:**
- 🔄 **Caching**: Cache automático con invalidación inteligente
- ⚡ **Performance**: Deduplicación de requests, prefetching
- 🔌 **Offline**: Soporte para modo offline y retry logic
- 📊 **DevTools**: Herramientas de debugging integradas

### 5. **Zustand vs Redux**

**Decisión:** Zustand para estado global  
**Razón:**
- 🪶 **Lightweight**: <1KB vs 3KB+ de Redux
- 🎯 **Simplicidad**: API minimalista sin boilerplate
- 🔌 **Middleware**: Persistencia con `zustand/middleware`
- ⚛️ **React Hooks**: Integración nativa con hooks

### 6. **React Router v6**

**Decisión:** React Router v6  
**Razón:**
- 🛣️ **Routing Declarativo**: Rutas como componentes
- 🔒 **Protected Routes**: Guards de autenticación simples
- 📱 **Nested Routes**: Layouts compartidos eficientes
- 🔄 **Data Loading**: Loaders y actions (preparado para futuro)

---

## Stack Tecnológico

### Core

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| React | 18.2.0 | UI Library |
| TypeScript | 5.0.2 | Type Safety |
| Vite | 4.4.5 | Build Tool |

### UI & Styling

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| TailwindCSS | 3.3.3 | Utility CSS |
| Lucide React | 0.263.1 | Iconos |
| Recharts | 2.7.2 | Gráficos |

### State Management

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| Zustand | 4.3.9 | Estado Global |
| TanStack Query | 4.29.25 | Server State |

### Forms & Validation

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| React Hook Form | 7.45.2 | Formularios |
| Zod | 3.21.4 | Validación |

### HTTP Client

| Tecnología | Versión | Propósito |
|------------|---------|-----------|
| Axios | 1.4.0 | HTTP Requests |

---

## Estructura del Proyecto

```
frontend/
├── src/
│   ├── components/          # Componentes reutilizables
│   │   ├── ui/             # Componentes base (Button, Card, Input, etc.)
│   │   ├── layout/         # Layout components (Sidebar, Header, MainLayout)
│   │   ├── charts/         # Componentes de gráficos (KPICard, TimeSeriesChart)
│   │   └── features/       # Componentes específicos por feature
│   │       ├── dashboard/
│   │       ├── process-data/
│   │       └── analytics/
│   ├── pages/              # Páginas principales
│   │   ├── Dashboard.tsx
│   │   ├── ProcessData.tsx
│   │   ├── Analytics.tsx
│   │   ├── Login.tsx
│   │   └── NotFound.tsx
│   ├── hooks/              # Custom hooks
│   │   ├── useAuth.ts
│   │   ├── useKPIs.ts
│   │   ├── useProcessData.ts
│   │   └── useAnalytics.ts
│   ├── services/           # API services
│   │   ├── api.ts          # Axios instance
│   │   ├── auth.service.ts
│   │   ├── kpi.service.ts
│   │   ├── process-data.service.ts
│   │   └── analytics.service.ts
│   ├── stores/             # Zustand stores
│   │   └── auth.store.ts
│   ├── types/              # TypeScript types
│   │   ├── user.types.ts
│   │   ├── kpi.types.ts
│   │   └── process-data.types.ts
│   ├── utils/              # Utilidades
│   │   └── cn.ts           # Classname utility
│   ├── App.tsx             # App principal con routing
│   ├── main.tsx            # Entry point
│   └── index.css           # Estilos globales
├── vite.config.ts          # Configuración Vite
├── tailwind.config.js      # Configuración Tailwind
├── tsconfig.json           # Configuración TypeScript
└── package.json            # Dependencias
```

---

## Componentes Principales

### 1. Sistema de Componentes UI Base

Componentes reutilizables siguiendo el patrón de diseño atómico:

#### `Button.tsx`
```typescript
<Button variant="primary" size="md" isLoading={false}>
  Click me
</Button>
```

**Variantes:** `primary`, `secondary`, `outline`, `ghost`, `danger`  
**Tamaños:** `sm`, `md`, `lg`  
**Features:** Loading state, disabled state, icon support

#### `Card.tsx`
```typescript
<Card>
  <CardHeader>
    <CardTitle>Título</CardTitle>
  </CardHeader>
  <CardContent>
    Contenido
  </CardContent>
</Card>
```

#### `Input.tsx`
```typescript
<Input 
  label="Email" 
  error="Email inválido"
  {...register('email')}
/>
```

#### `Table.tsx`
```typescript
<Table>
  <TableHeader>
    <TableRow>
      <TableHead>Column</TableHead>
    </TableRow>
  </TableHeader>
  <TableBody>
    <TableRow>
      <TableCell>Data</TableCell>
    </TableRow>
  </TableBody>
</Table>
```

### 2. Layout Components

#### `MainLayout.tsx`
Layout principal con Sidebar y Header. Usa `<Outlet />` de React Router para renderizar páginas hijas.

#### `Sidebar.tsx`
Navegación lateral con:
- Logo de la plataforma
- Links a Dashboard, Process Data, Analytics
- Botón de Sign Out
- Indicador de ruta activa

#### `Header.tsx`
Header superior con:
- Título de la plataforma
- Información del usuario (username, role)
- Avatar con inicial

### 3. Chart Components

#### `KPICard.tsx`
Tarjeta para mostrar KPIs con:
- Valor principal y unidad
- Icono representativo
- Tendencia (up/down/stable)
- Estado visual (good/warning/critical)
- Loading skeleton

#### `TimeSeriesChart.tsx`
Gráfico de series temporales usando Recharts:
- Múltiples series
- Tooltips informativos
- Responsive
- Formateo de fechas

---

## Gestión de Estado

### Estado Global (Zustand)

#### Auth Store (`auth.store.ts`)

```typescript
interface AuthState {
  user: User | null;
  token: string | null;
  isAuthenticated: boolean;
  setAuth: (user: User, token: string) => void;
  logout: () => void;
}
```

**Persistencia:** LocalStorage con `zustand/middleware`  
**Uso:**
```typescript
const user = useAuthStore((state) => state.user);
const logout = useAuthStore((state) => state.logout);
```

### Server State (React Query)

#### KPIs
```typescript
const { data, isLoading } = useKPIDashboard('24h');
```

**Features:**
- Auto-refresh cada 30 segundos
- Cache con stale time
- Background refetch

#### Process Data
```typescript
const { data, isLoading } = useProcessDataList(page, perPage, filters);
```

**Features:**
- Paginación con `keepPreviousData`
- Filtros reactivos
- Invalidación manual

---

## Integración con API

### Axios Instance (`api.ts`)

```typescript
const api = axios.create({
  baseURL: '/api',
  headers: { 'Content-Type': 'application/json' }
});
```

#### Request Interceptor
- Agrega JWT token automáticamente
- Lee token desde Zustand store

#### Response Interceptor
- Maneja errores 401 (logout automático)
- Preparado para refresh token (Fase 6)

### Proxy de Desarrollo

**Vite Config:**
```typescript
server: {
  proxy: {
    '/api': {
      target: 'http://backend:5000',
      changeOrigin: true
    }
  }
}
```

**Beneficios:**
- No CORS en desarrollo
- Mismo origen para cookies
- Simula producción

---

## Guía de Ejecución

### Instalación de Dependencias

```bash
# Desde la raíz del proyecto
make install-frontend

# O manualmente
cd frontend
npm install
```

### Desarrollo Local

#### Opción 1: Sin Docker (Recomendado para desarrollo)

```bash
# Terminal 1: Backend
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
flask run

# Terminal 2: Frontend
cd frontend
npm run dev
```

**URLs:**
- Frontend: http://localhost:3000
- Backend: http://localhost:5000

#### Opción 2: Con Docker

```bash
# Levantar todos los servicios
make dev

# O solo frontend
make dev-frontend-docker
```

**URLs:**
- Frontend: http://localhost:3000
- Backend: http://localhost:5476

### Build de Producción

```bash
cd frontend
npm run build

# Output en: frontend/dist/
```

### Linting

```bash
cd frontend
npm run lint
```

---

## Páginas Implementadas

### 1. Login (`/login`)

**Features:**
- Formulario con validación Zod
- Error handling
- Mock authentication (admin/admin, user/user)
- Redirect post-login

**Tecnologías:**
- React Hook Form
- Zod validation
- Zustand para persistencia

### 2. Dashboard (`/dashboard`)

**Features:**
- 4 KPI Cards (Recovery, Availability, Energy, TPH)
- Gráfico de tendencias de recuperación
- Selector de período (24h, 7d, 30d)
- Auto-refresh cada 30 segundos
- Alertas recientes (placeholder)

**Integración API:**
- `GET /api/kpis/dashboard?period=24h`
- `GET /api/kpis/trends/recovery?days=30`

### 3. Process Data (`/process-data`)

**Features:**
- Tabla paginada de datos de proceso
- Filtros por fecha
- Navegación de páginas
- Responsive table

**Integración API:**
- `GET /api/process-data?page=1&per_page=20`
- `GET /api/process-data?start_date=X&end_date=Y`

### 4. Analytics (`/analytics`)

**Features:**
- **Tab Explore:**
  - Upload CSV
  - Análisis exploratorio (shape, columns, missing values)
  - Tabla de información de columnas
  
- **Tab Transform:**
  - Selector de operaciones (fillna, dropna, etc.)
  - Parámetros dinámicos
  - Preview de transformación
  
- **Tab Report:**
  - Placeholder para generación de reportes

**Integración API:**
- `POST /api/analytics/explore` (multipart/form-data)
- `POST /api/analytics/transform`
- `GET /api/analytics/operations`

---

## Tema y Diseño

### Paleta de Colores

```javascript
colors: {
  primary: {
    DEFAULT: '#1E40AF',  // Azul industrial
    light: '#3B82F6',
    dark: '#1E3A8A',
  },
  secondary: {
    DEFAULT: '#EA580C',  // Naranja minería
    light: '#F97316',
    dark: '#C2410C',
  },
  success: '#16A34A',
  warning: '#CA8A04',
  error: '#DC2626',
  background: '#F3F4F6',
  surface: '#FFFFFF',
}
```

### Principios de Diseño

1. **Clean & Professional**: Interfaz limpia sin distracciones
2. **Data-Dense**: Maximizar información útil visible
3. **Responsive**: Mobile-first approach
4. **Accesibilidad**: Contraste WCAG AA, keyboard navigation

---

## Rutas y Navegación

```typescript
/                    → Redirect a /dashboard
/login               → Público
/dashboard           → Protegido (user, admin)
/process-data        → Protegido (user, admin)
/analytics           → Protegido (user, admin)
*                    → NotFound (404)
```

### Protected Routes

```typescript
function ProtectedRoute({ children }) {
  const isAuthenticated = useAuthStore((state) => state.isAuthenticated);
  
  if (!isAuthenticated) {
    return <Navigate to="/login" replace />;
  }
  
  return <>{children}</>;
}
```

---

## Troubleshooting

### Problema: Errores de TypeScript con módulos

**Solución:**
```bash
cd frontend
npm install
```

Verificar que `tsconfig.json` tenga:
```json
{
  "compilerOptions": {
    "paths": {
      "@/*": ["./src/*"]
    }
  }
}
```

### Problema: Proxy no funciona

**Solución:**
Verificar que el backend esté corriendo en el puerto correcto y que `vite.config.ts` tenga:
```typescript
proxy: {
  '/api': {
    target: process.env.VITE_API_URL || 'http://localhost:5000',
    changeOrigin: true
  }
}
```

### Problema: Estilos de Tailwind no se aplican

**Solución:**
Verificar que `index.css` tenga:
```css
@tailwind base;
@tailwind components;
@tailwind utilities;
```

Y que esté importado en `main.tsx`.

---

## Próximos Pasos

### Fase 4: Dashboards Dash
- Integración de aplicación Dash
- Iframe o componente wrapper
- Comunicación entre React y Dash

### Fase 6: Autenticación Real
- Implementar JWT en backend
- Refresh token logic
- Actualizar `auth.service.ts`
- Eliminar mock authentication

### Mejoras Futuras
- [ ] Dark mode toggle
- [ ] Internacionalización (i18n)
- [ ] Tests E2E con Playwright
- [ ] Storybook para componentes
- [ ] PWA capabilities
- [ ] WebSocket para real-time updates

---

## Referencias

- [React Documentation](https://react.dev)
- [Vite Guide](https://vitejs.dev/guide/)
- [TailwindCSS Docs](https://tailwindcss.com/docs)
- [TanStack Query](https://tanstack.com/query/latest)
- [Zustand](https://github.com/pmndrs/zustand)
- [React Router](https://reactrouter.com)
