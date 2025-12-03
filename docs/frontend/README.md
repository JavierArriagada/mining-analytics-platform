# Frontend - Mining Analytics Platform

Frontend React/TypeScript de la plataforma de analítica minera.

## 🚀 Quick Start

```bash
# Instalar dependencias
npm install

# Desarrollo
npm run dev

# Build producción
npm run build

# Tests
npm run test
npm run test:watch

# Lint
npm run lint
```

## 📚 Documentación

- **[Testing Guide](./TESTING.md)** - Guía completa de testing con Vitest
- **[API Reference](../backend/API_REFERENCE.md)** - Endpoints del backend
- **[Fase 3 Documentation](../docs/FASE_3_FRONTEND.md)** - Documentación de implementación

## 🛠️ Stack Tecnológico

- **Framework**: React 18.2
- **Language**: TypeScript 5.0
- **Build Tool**: Vite 7.2 (**Requiere Node.js 22.12+**)
- **Styling**: TailwindCSS 3.3
- **State Management**: Zustand 4.3
- **Data Fetching**: TanStack Query 4.29
- **Routing**: React Router 6.14
- **Forms**: React Hook Form 7.45 + Zod 3.21
- **Charts**: Recharts 2.7
- **Icons**: Lucide React 0.263
- **Testing**: Vitest 4.0 + Testing Library 14.0

## 📁 Estructura del Proyecto

```
src/
├── components/           # Componentes reutilizables
│   ├── ui/              # Componentes base (Button, Card, Input, etc.)
│   ├── layout/          # Layout components (Sidebar, Header)
│   ├── charts/          # Componentes de gráficos (KPICard, TimeSeriesChart)
│   └── features/        # Componentes específicos por feature
├── pages/               # Páginas de la aplicación
├── hooks/               # Custom React hooks
├── services/            # API services
├── stores/              # Zustand stores
├── types/               # TypeScript types
├── utils/               # Utilidades
├── test/                # Test setup
└── __tests__/           # Tests organizados por tipo
```

## 🎨 Componentes UI Base

### Button
```tsx
import { Button } from '@/components/ui/Button';

<Button variant="primary" size="md" onClick={handleClick}>
  Click me
</Button>
```

**Variantes**: `primary`, `secondary`, `outline`, `ghost`, `danger`  
**Tamaños**: `sm`, `md`, `lg`

### Card
```tsx
import { Card, CardHeader, CardTitle, CardContent } from '@/components/ui/Card';

<Card>
  <CardHeader>
    <CardTitle>Title</CardTitle>
  </CardHeader>
  <CardContent>Content</CardContent>
</Card>
```

### Input
```tsx
import { Input } from '@/components/ui/Input';

<Input 
  label="Username" 
  error={errors.username?.message}
  {...register('username')}
/>
```

### Table
```tsx
import { Table, TableHeader, TableBody, TableRow, TableHead, TableCell } from '@/components/ui/Table';

<Table>
  <TableHeader>
    <TableRow>
      <TableHead>Name</TableHead>
    </TableRow>
  </TableHeader>
  <TableBody>
    <TableRow>
      <TableCell>Value</TableCell>
    </TableRow>
  </TableBody>
</Table>
```

## 🔗 Integración con Backend

### API Client
```typescript
import api from '@/services/api';

const response = await api.get('/endpoint');
```

### Hooks de Data Fetching
```typescript
import { useKPIDashboard } from '@/hooks/useKPIs';

const { data, isLoading } = useKPIDashboard('24h');
```

## 🧪 Testing

Ver [TESTING.md](./TESTING.md) para documentación completa.

```bash
# Ejecutar tests
npm run test

# Watch mode
npm run test:watch

# Coverage
npx vitest run --coverage
```

**Tests implementados**: 13 tests en 4 archivos
- Componentes UI: Button, Card
- Páginas: Login
- Hooks: useAuth

## 🎨 Tema de Colores

```javascript
// tailwind.config.js
colors: {
  primary: '#1E40AF',      // Azul industrial
  secondary: '#EA580C',    // Naranja minería
  success: '#16A34A',      // Verde
  warning: '#CA8A04',      // Amarillo
  error: '#DC2626',        // Rojo
  background: '#F3F4F6',   // Gris claro
  surface: '#FFFFFF',      // Blanco
}
```

## 🔧 Configuración

### Variables de Entorno

Crear `.env.local`:
```bash
VITE_API_URL=http://localhost:5000
```

### Path Aliases

```typescript
// Configurado en vite.config.ts y tsconfig.json
import { Button } from '@/components/ui/Button';
```

## 📝 Scripts Disponibles

| Script | Descripción |
|--------|-------------|
| `dev` | Inicia servidor de desarrollo (puerto 3000) |
| `build` | Build de producción |
| `preview` | Preview del build |
| `test` | Ejecuta tests con Vitest |
| `test:watch` | Tests en modo watch |
| `lint` | ESLint |

## 🚧 Roadmap

- [x] Configuración base (Vite, TypeScript, TailwindCSS)
- [x] Componentes UI base
- [x] Layout y navegación
- [x] Páginas principales (Dashboard, ProcessData, Analytics)
- [x] Integración con API
- [x] Tests unitarios
- [ ] Tests E2E con Playwright
- [ ] Autenticación real (Fase 6)
- [ ] Optimización de bundle
- [ ] PWA capabilities

## 🤝 Contribuir

1. Seguir convenciones de código (ESLint)
2. Escribir tests para nuevos componentes
3. Usar Conventional Commits
4. Actualizar documentación

## 📦 Build

```bash
npm run build
```

Output en `dist/`. Servir con cualquier servidor estático.

## 🔍 Troubleshooting

### Puerto 3000 en uso
```bash
# Cambiar puerto en vite.config.ts
server: { port: 3001 }
```

### Errores de TypeScript o Vite
```bash
# Verificar versión de Node
node --version  # Requiere 22.12+

# Reinstalar dependencias
rm -rf node_modules package-lock.json
npm install
```

### Error: "Vite requires Node.js version 20.19+ or 22.12+"
```bash
# Actualizar Node.js a la versión 22.12 o superior
# Usando nvm (recomendado):
nvm install 22
nvm use 22

# O descargar desde: https://nodejs.org/
```

### Tests fallan
```bash
# Instalar dependencias de testing
npm install

# Verificar setup
cat vitest.config.ts
```

---

**Mantenido por**: Mining Analytics Team  
**Última actualización**: 2025-12-03
