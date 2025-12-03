# Testing Guide - Mining Analytics Platform

## Comandos disponibles

### Ejecutar todos los tests
```bash
make test
```
Ejecuta todos los tests del backend y frontend secuencialmente.

### Ejecutar solo tests de backend
```bash
make test-backend
# o
make test-backend-only
```

### Ejecutar solo tests de frontend
```bash
make test-frontend
# o
make test-frontend-only
```

### Tests con watch mode (frontend)
```bash
cd frontend
npm run test:watch
```

## Backend Tests

**Framework**: pytest  
**Ubicación**: `backend/tests/`

### Estructura
```
backend/tests/
├── api/                    # Tests de endpoints API
│   ├── test_health.py
│   ├── test_analytics.py
│   ├── test_kpis.py
│   └── test_process_data.py
├── test_database_factory.py
├── test_models.py
├── test_repositories.py
└── test_seed_scripts.py
```

### Ejecutar desde backend
```bash
cd backend
PYTHONPATH=. pytest                    # Todos los tests
PYTHONPATH=. pytest tests/api/         # Solo tests de API
PYTHONPATH=. pytest -v                 # Verbose
PYTHONPATH=. pytest --cov              # Con coverage
```

## Frontend Tests

**Framework**: Vitest + Testing Library  
**Ubicación**: `frontend/src/__tests__/`

### Estructura
```
frontend/src/__tests__/
├── components/
│   ├── Button.test.tsx
│   └── Card.test.tsx
├── pages/
│   └── Login.test.tsx
└── hooks/
    └── useAuth.test.ts
```

### Ejecutar desde frontend
```bash
cd frontend
npm run test           # Run once
npm run test:watch     # Watch mode
```

### Configuración

**vitest.config.ts**:
- Entorno: jsdom
- Globals: true
- Setup: `src/test/setup.ts`

**Setup incluye**:
- @testing-library/jest-dom
- Cleanup automático después de cada test

## Coverage

### Backend
```bash
cd backend
PYTHONPATH=. pytest --cov=app --cov-report=html
```

### Frontend
```bash
cd frontend
npm run test -- --coverage
```

## CI/CD

Los tests se ejecutan automáticamente en CI con:
```bash
make test
```

## Notas importantes

- ✅ Todos los warnings de React Router han sido solucionados (future flags)
- ✅ Warning de SQLAlchemy solucionado (Session.get en lugar de Query.get)
- Los tests del backend usan una base de datos en memoria (SQLite)
- Los tests del frontend usan mocks para servicios externos
