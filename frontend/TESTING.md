# Frontend Testing Guide

## Índice
- [Introducción](#introducción)
- [Configuración de Testing](#configuración-de-testing)
- [Tests Implementados](#tests-implementados)
- [Decisiones Técnicas](#decisiones-técnicas)
- [Cómo Ejecutar Tests](#cómo-ejecutar-tests)
- [Mejores Prácticas](#mejores-prácticas)

---

## Introducción

Esta guía documenta la estrategia y configuración de testing del frontend de **Mining Analytics Platform**. Los tests aseguran la calidad, confiabilidad y mantenibilidad del código React/TypeScript.

### ¿Por qué Testing?

1. **Prevención de Regresiones**: Detecta bugs antes de llegar a producción
2. **Documentación Viva**: Los tests documentan el comportamiento esperado
3. **Refactorización Segura**: Permite cambios con confianza
4. **Mejor Diseño**: Código testeable = código mejor estructurado
5. **Despliegue Continuo**: Requisito para CI/CD confiable

---

## Configuración de Testing

### Stack Tecnológico

| Herramienta | Propósito | Versión |
|------------|-----------|---------|
| **Vitest** | Test runner (alternativa moderna a Jest) | ^0.34.1 |
| **@testing-library/react** | Testing de componentes React | ^14.0.0 |
| **@testing-library/jest-dom** | Matchers DOM adicionales | ^6.1.3 |
| **@testing-library/user-event** | Simulación de interacciones de usuario | ^14.5.1 |
| **jsdom** | Entorno DOM headless | ^22.1.0 |

### ¿Por qué Vitest?

**Decidimos usar Vitest en lugar de Jest por:**

1. ✅ **Compatibilidad nativa con Vite**: Reutiliza la config de Vite
2. ✅ **Performance**: ~10x más rápido que Jest en watch mode
3. ✅ **ESM-first**: Soporte nativo de ES Modules (sin transpilación)
4. ✅ **API compatible**: Transición fácil desde Jest si es necesario
5. ✅ **Hot Module Replacement**: Tests se re-ejecutan instantáneamente
6. ✅ **TypeScript out-of-the-box**: Sin configuración extra

### Archivos de Configuración

#### 1. `vitest.config.ts`
```typescript
import { defineConfig } from 'vitest/config';
import react from '@vitejs/plugin-react';
import path from 'path';

export default defineConfig({
  plugins: [react()],
  test: {
    globals: true,              // describe, it, expect globales
    environment: 'jsdom',        // Simula el DOM del navegador
    setupFiles: './src/test/setup.ts',  // Setup global
  },
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'),  // Alias de paths
    },
  },
});
```

**Decisiones:**
- `globals: true` → No necesitas importar `describe`, `it`, `expect` en cada test
- `environment: 'jsdom'` → Necesario para tests de componentes React
- `setupFiles` → Centraliza configuración común (cleanup, matchers personalizados)

#### 2. `src/test/setup.ts`
```typescript
import { expect, afterEach } from 'vitest';
import { cleanup } from '@testing-library/react';
import '@testing-library/jest-dom';

afterEach(() => {
  cleanup();  // Limpia el DOM después de cada test
});
```

**Decisiones:**
- `cleanup()` automático → Previene memory leaks entre tests
- Import de `jest-dom` → Habilita matchers como `toBeInTheDocument()`

---

## Tests Implementados

### Resumen de Cobertura

| Categoría | Archivos | Tests | Descripción |
|-----------|----------|-------|-------------|
| **Componentes UI** | 2 | 9 | Button, Card |
| **Páginas** | 1 | 2 | Login |
| **Hooks** | 1 | 2 | useAuth |
| **TOTAL** | **4** | **13** | - |

---

### 1. Tests de Componentes UI

#### `Button.test.tsx` (6 tests)

**Propósito**: Verificar que el componente `Button` funciona correctamente en todos sus estados y variantes.

```typescript
describe('Button Component', () => {
  it('renders button with text')
  it('handles click events')
  it('shows loading state')
  it('can be disabled')
  it('applies primary variant class')
  it('applies secondary variant class')
});
```

**Decisiones de Testing:**
- ✅ **Renderizado básico**: Asegura que el componente se monta
- ✅ **Interacciones**: Verifica event handlers con `userEvent`
- ✅ **Estados**: Loading, disabled
- ✅ **Variantes**: Primary, secondary (CSS classes)

**Ejemplo de Test:**
```typescript
it('handles click events', async () => {
  const handleClick = vi.fn();  // Mock function de Vitest
  render(<Button onClick={handleClick}>Click me</Button>);
  
  const button = screen.getByRole('button');
  await userEvent.click(button);  // Simula click real
  
  expect(handleClick).toHaveBeenCalledTimes(1);
});
```

**No testeamos:**
- ❌ CSS específico (demasiado frágil)
- ❌ Estilos inline (responsabilidad de TailwindCSS)

---

#### `Card.test.tsx` (3 tests)

**Propósito**: Verificar composición y estructura del componente `Card`.

```typescript
describe('Card Component', () => {
  it('renders card with content')
  it('renders card with header and title')
  it('applies custom className')
});
```

**Decisiones de Testing:**
- ✅ **Composición**: Card + CardHeader + CardTitle + CardContent
- ✅ **Props customizables**: className
- ✅ **Children rendering**: Contenido anidado

---

### 2. Tests de Páginas

#### `Login.test.tsx` (2 tests)

**Propósito**: Verificar que la página de login renderiza correctamente.

```typescript
describe('Login Page', () => {
  it('renders login form')
  it('shows helper text for credentials')
});
```

**Decisiones de Testing:**
- ✅ **Mock de hooks**: `useAuth` mockeado (aislamiento)
- ✅ **Providers necesarios**: QueryClient, BrowserRouter
- ✅ **Elementos clave**: Username, password, submit button
- ❌ **No testea submit**: El hook `useAuth` se mockea (test de integración futuro)

**Setup de Providers:**
```typescript
const queryClient = new QueryClient({
  defaultOptions: { queries: { retry: false } }
});

const renderLogin = () => {
  return render(
    <QueryClientProvider client={queryClient}>
      <BrowserRouter>
        <Login />
      </BrowserRouter>
    </QueryClientProvider>
  );
};
```

**Por qué mockeamos `useAuth`:**
- Aísla el test del hook real
- Tests más rápidos (sin llamadas async)
- Evita dependencias de backend

---

### 3. Tests de Hooks

#### `useAuth.test.ts` (2 tests)

**Propósito**: Verificar que el hook `useAuth` expone la API correcta.

```typescript
describe('useAuth Hook', () => {
  it('provides login and logout functions')
  it('has isLoading state')
});
```

**Decisiones de Testing:**
- ✅ **API del hook**: Verifica funciones y estados expuestos
- ✅ **Wrapper de providers**: QueryClient + BrowserRouter
- ✅ **Mock de navigate**: React Router mockeado
- ❌ **No testea lógica async**: Se mockea el servicio (tests de integración futuros)

**Setup de Wrapper:**
```typescript
const wrapper = ({ children }: { children: ReactNode }) => (
  <QueryClientProvider client={queryClient}>
    <BrowserRouter>
      {children}
    </BrowserRouter>
  </QueryClientProvider>
);

const { result } = renderHook(() => useAuth(), { wrapper });
```

---

## Decisiones Técnicas

### 1. Testing Library vs Enzyme

**Elegimos Testing Library porque:**
- ✅ Filosofía "testing as a user": Queries por texto visible, roles ARIA
- ✅ Mantenido activamente (Enzyme deprecated)
- ✅ Mejor para testing de accesibilidad
- ✅ Menos frágil ante refactors internos

### 2. Estrategia de Queries

**Prioridad (según Testing Library):**

1. 🥇 **getByRole**: `screen.getByRole('button', { name: /sign in/i })`
2. 🥈 **getByLabelText**: `screen.getByLabelText(/username/i)`
3. 🥉 **getByText**: `screen.getByText('Welcome')`
4. ⚠️ **getByTestId**: Evitar (solo para casos complejos)

**Por qué:**
- Queries por role/label → Tests de accesibilidad implícitos
- Tests más resilientes a cambios de estructura

### 3. Qué NO Testear

❌ **Implementación interna**: Estado privado, métodos internos
❌ **Librerías externas**: Confiamos en React Query, React Router, etc.
❌ **CSS/Estilos visuales**: Use visual regression testing (Chromatic, Percy)
❌ **Tipado**: TypeScript lo valida en compile time

### 4. Estructura de Tests

**Patrón AAA (Arrange-Act-Assert):**

```typescript
it('does something', () => {
  // ARRANGE: Setup
  const mockFn = vi.fn();
  render(<Component onClick={mockFn} />);
  
  // ACT: User action
  const button = screen.getByRole('button');
  userEvent.click(button);
  
  // ASSERT: Verification
  expect(mockFn).toHaveBeenCalled();
});
```

---

## Cómo Ejecutar Tests

### Comandos Disponibles

#### **1. Ejecutar todos los tests**
```bash
# Desde raíz
make test-frontend

# O directamente
cd frontend
npm run test
```

#### **2. Watch mode (desarrollo)**
```bash
cd frontend
npm run test:watch
```
- Re-ejecuta automáticamente al guardar archivos
- Modo interactivo con filtros

#### **3. Coverage Report**
```bash
cd frontend
npx vitest run --coverage
```

### Integración con Make

El comando global `make test` ejecuta:
1. Tests de backend (pytest)
2. Tests de frontend (vitest)

```makefile
test: test-backend test-frontend ## Ejecuta todos los tests

test-frontend:
	cd frontend && $(MAKE) test
```

---

## Mejores Prácticas

### ✅ DO's

1. **Test behavior, not implementation**
   ```typescript
   // ✅ BIEN
   expect(screen.getByRole('button')).toBeDisabled();
   
   // ❌ MAL
   expect(component.state.disabled).toBe(true);
   ```

2. **Async/Await para interacciones**
   ```typescript
   await userEvent.click(button);  // Simula eventos reales
   ```

3. **Descriptive test names**
   ```typescript
   it('shows error when username is empty and form is submitted')
   ```

4. **Cleanup automático**
   - Ya configurado en `setup.ts`

5. **Mock external dependencies**
   ```typescript
   vi.mock('@/services/api');
   ```

### ❌ DON'Ts

1. **No testear props directamente**
   ```typescript
   // ❌ MAL
   expect(wrapper.prop('disabled')).toBe(true);
   
   // ✅ BIEN
   expect(screen.getByRole('button')).toBeDisabled();
   ```

2. **No usar querySelector**
   ```typescript
   // ❌ MAL
   container.querySelector('.btn-primary')
   
   // ✅ BIEN
   screen.getByRole('button')
   ```

3. **No tests de snapshot para TODO**
   - Solo para componentes muy estables
   - Frágiles ante cambios

---

## Roadmap de Testing

### Fase Actual (✅ Completado)
- [x] Configuración de Vitest
- [x] Tests de componentes base (Button, Card)
- [x] Test de página Login
- [x] Test de hook useAuth
- [x] Integración con Make

### Fase 2 (Próximo)
- [ ] Tests de tabla ProcessDataTable
- [ ] Tests de gráficos (KPICard, TimeSeriesChart)
- [ ] Tests de formularios con validación
- [ ] Tests de integración (E2E con Playwright)

### Fase 3 (Futuro)
- [ ] Visual regression testing
- [ ] Coverage threshold (80%+)
- [ ] CI/CD integration
- [ ] Performance testing

---

## Recursos

### Documentación Oficial
- [Vitest](https://vitest.dev/)
- [Testing Library](https://testing-library.com/docs/react-testing-library/intro/)
- [Jest DOM Matchers](https://github.com/testing-library/jest-dom)

### Guías Internas
- [Frontend README](../README.md)
- [API Service Mocking](./API_MOCKING.md) (TODO)
- [E2E Testing Guide](./E2E_TESTING.md) (TODO)

---

## Conclusión

Los tests del frontend aseguran:
- ✅ Componentes renderizan correctamente
- ✅ Interacciones funcionan como se espera
- ✅ Hooks exponen la API correcta
- ✅ Regresiones se detectan automáticamente

**Filosofía**: Tests como red de seguridad, no como burocracia.

---

**Última actualización**: 2025-12-03  
**Autor**: Mining Analytics Team
