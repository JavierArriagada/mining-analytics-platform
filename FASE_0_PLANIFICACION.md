# Fase 0: Planificación y Arquitectura - Mining Analytics Platform

## 🎯 Objetivo de Esta Fase

Generar un **documento de arquitectura y plan maestro** antes de escribir código. Este documento sirve como guía para todas las fases posteriores del desarrollo.

---

## ✅ Qué se Hizo

### 1. Documento de Arquitectura (`architecture_plan.md`)
Planificación completa del sistema incluyendo:

- **Diagrama de arquitectura** del sistema completo
- **Estructura de carpetas** detallada
- **Plan de 8 fases** con dependencias
- **Contratos de API** (endpoints principales)
- **Schema de base de datos** (tablas y relaciones)
- **Variables de entorno** necesarias

### 2. Roadmap del Proyecto (`task.md`)
Lista de tareas desglosadas en 8 fases:
1. Infraestructura Base
2. Backend Core
3. Frontend React
4. Dashboards Dash
5. Módulo Pandas
6. Autenticación JWT
7. Docker y CI/CD
8. Testing e Integración

---

## 📐 Decisiones de Arquitectura

### Stack Tecnológico Elegido

**Backend:**
- Flask con Blueprints para modularidad
- SQLAlchemy ORM con Factory Pattern para múltiples BD
- Marshmallow para validación
- Pytest para testing

**Frontend:**
- React 18+ con TypeScript
- Vite como build tool
- TailwindCSS para estilos
- React Router para navegación

**Dashboards:**
- Dash Plotly como aplicación separada
- Integración vía iframe o embedding

**Base de Datos:**
- SQLite para desarrollo local
- PostgreSQL para producción
- Pattern Factory para cambiar entre motores fácilmente

**Containerización:**
- Docker + Docker Compose
- Servicios separados (backend, frontend, dash, db)

### ¿Por Qué Esta Arquitectura?

1. **Modularidad**: Cada componente es independiente
2. **Escalabilidad**: Fácil agregar microservicios
3. **Flexibilidad**: Cambiar BD sin cambiar código
4. **Development-Friendly**: Hot-reload en todo
5. **Production-Ready**: Diseño pensado para deploy real

---

## 📂 Estructura de Carpetas Planificada

```
mining-analytics-platform/
├── backend/                 # API Flask
│   ├── app/
│   │   ├── api/             # Blueprints REST
│   │   ├── models/          # SQLAlchemy models
│   │   ├── services/        # Lógica de negocio
│   │   ├── repositories/    # Acceso a datos
│   │   └── database/        # Factory pattern
│   └── tests/
├── frontend/                # React app
│   └── src/
│       ├── components/
│       ├── pages/
│       └── services/
├── dash-app/                # Dash analytics
│   └── app/
├── data/                    # Datasets
├── scripts/                 # Utilidades
└── docker/                  # Dockerfiles
```

---

## 🗄️ Schema de Base de Datos Diseñado

### Tabla: `users`
```sql
- id: Integer (PK)
- username: String (unique)
- password_hash: String
- role: String ('admin' | 'user')
- created_at: DateTime
```

### Tabla: `mining_data` (datos de flotación)
```sql
- id: Integer (PK)
- timestamp: DateTime (index)
- iron_feed: Float
- silica_feed: Float
- recovery: Float (KPI calculado)
- ... (otros campos del dataset)
```

### Tabla: `kpi_snapshots`
```sql
- id: Integer (PK)
- timestamp: DateTime
- kpi_type: String
- value: Float
- metadata_json: Text
```

---

## 🔗 Contratos de API Definidos

### Autenticación
```http
POST /api/auth/login
Request: { "username": "admin", "password": "..." }
Response: { "token": "eyJh...", "user": { "role": "admin" } }
```

### KPIs
```http
GET /api/kpis/dashboard?period=24h
Response: {
  "recovery_avg": 85.4,
  "tph_avg": 2400,
  "energy_total": 15000
}
```

### Datos de Proceso
```http
GET /api/process-data?start_date=...&end_date=...
Response: { "data": [...], "pagination": {...} }
```

---

## ⚙️ Variables de Entorno Planificadas

```env
# Flask
FLASK_ENV=development
SECRET_KEY=...
JWT_SECRET_KEY=...

# Database
DATABASE_TYPE=sqlite | postgresql | mssql
DATABASE_URL=...

# Frontend
VITE_API_URL=http://localhost:5000/api
VITE_DASH_URL=http://localhost:8050
```

---

## 📝 Cómo Usar Esta Fase

### 1. Revisar Arquitectura
```bash
# Abrir documento de arquitectura
cat architecture_plan.md
```

### 2. Entender el Flujo de Datos
```mermaid
Usuario → Frontend React → Backend API → Base de Datos
                        → Dash App ───────┘
```

### 3. Consultar Roadmap
```bash
# Ver tareas pendientes
cat task.md
```

---

## 🎓 Aprendizajes Clave

1. **Planificar antes de codear** previene refactors costosos
2. **Documentar decisiones** ayuda a mantener consistencia
3. **Dividir en fases** hace el proyecto manejable
4. **Contratos de API** facilitan desarrollo paralelo frontend/backend

---

## ➡️ Próximos Pasos

Con el plan maestro listo, se procede a:

**Fase 1: Infraestructura Base**
- Crear estructura de carpetas
- Configurar Docker
- Makefiles
- Archivos de configuración

---

## 📚 Documentos Generados

- [`architecture_plan.md`](file:///.gemini/antigravity/brain/cb559bb7-ac32-4615-ad4a-80eda0b3de1b/architecture_plan.md) - Arquitectura completa
- [`task.md`](file:///.gemini/antigravity/brain/cb559bb7-ac32-4615-ad4a-80eda0b3de1b/task.md) - Checklist de tareas

---

**Fecha**: Inicio del proyecto  
**Duración**: 1 sesión de planificación  
**Complejidad**: Conceptual (no hay código aún)
