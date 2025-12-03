# Estructura de la Documentación

Este documento muestra la organización completa de la documentación del proyecto.

## 📂 Estructura de Carpetas

```
docs/
├── README.md                           # Índice principal de documentación
├── DOCUMENTACION_INDICE.md             # Índice detallado (legacy)
├── RESUMEN_EJECUTIVO.md                # Resumen ejecutivo del proyecto
├── QUICK_FIX.md                        # Soluciones rápidas
│
├── 📋 Documentación por Fases
│   ├── FASE_0_PLANIFICACION.md         # Arquitectura y planificación
│   ├── FASE_1_INFRAESTRUCTURA.md       # Setup e infraestructura
│   ├── FASE_2_BACKEND_CORE.md          # Backend core (modelos, repos)
│   └── FASE_3_FRONTEND.md              # Frontend React/TypeScript
│
├── 🔧 backend/                         # Documentación del Backend
│   ├── README.md                       # Guía principal
│   ├── API_REFERENCE.md                # Referencia rápida de API
│   ├── FASE_2.1_DOCUMENTACION.md       # Documentación completa de API
│   └── TESTING.md                      # Testing del backend
│
├── 💻 frontend/                        # Documentación del Frontend
│   ├── README.md                       # Guía principal
│   └── TESTING.md                      # Testing con Vitest
│
├── 📊 dash-app/                        # Documentación de Dash
│   └── README.md                       # Guía de la aplicación Dash
│
├── 🗄️ database/                        # Documentación de Base de Datos
│   └── DATABASE_SETUP.md               # Setup y configuración
│
├── 🧪 testing/                         # Documentación de Testing
│   └── TESTING_GUIDE.md                # Guía general de testing
│
└── 📖 guides/                          # Guías y Referencias
    ├── QUICK_REFERENCE.md              # Referencia rápida
    ├── MAKEFILE_GUIDE.md               # Guía de comandos Make
    ├── HOT_RELOAD.md                   # Configuración hot reload
    ├── CHANGELOG_FIXES.md              # Registro de cambios
    └── VERIFICACION.md                 # Checklist de verificación
```

## 🎯 Guía de Navegación

### Para Empezar

1. **Primera vez en el proyecto**: [README.md](README.md)
2. **Setup rápido**: [guides/QUICK_REFERENCE.md](guides/QUICK_REFERENCE.md)
3. **Entender la arquitectura**: [FASE_0_PLANIFICACION.md](FASE_0_PLANIFICACION.md)

### Por Componente

#### Trabajando en Backend
```
docs/backend/README.md          → Guía general
docs/backend/API_REFERENCE.md   → Endpoints disponibles
docs/backend/TESTING.md         → Cómo escribir tests
docs/FASE_2_BACKEND_CORE.md     → Arquitectura detallada
```

#### Trabajando en Frontend
```
docs/frontend/README.md         → Guía general
docs/frontend/TESTING.md        → Testing con Vitest
docs/FASE_3_FRONTEND.md         → Arquitectura detallada
```

#### Trabajando en Dash App
```
docs/dash-app/README.md         → Guía completa de Dash
docs/backend/API_REFERENCE.md   → API que consume
```

#### Configurando Base de Datos
```
docs/database/DATABASE_SETUP.md → Setup completo
docs/FASE_2_BACKEND_CORE.md     → Database Factory Pattern
```

### Por Tarea

#### Desarrollo Diario
- Comandos Make: [guides/MAKEFILE_GUIDE.md](guides/MAKEFILE_GUIDE.md)
- Referencia rápida: [guides/QUICK_REFERENCE.md](guides/QUICK_REFERENCE.md)
- Hot reload: [guides/HOT_RELOAD.md](guides/HOT_RELOAD.md)

#### Escribiendo Tests
- Guía general: [testing/TESTING_GUIDE.md](testing/TESTING_GUIDE.md)
- Backend: [backend/TESTING.md](backend/TESTING.md)
- Frontend: [frontend/TESTING.md](frontend/TESTING.md)

#### Troubleshooting
- Quick Fix: [QUICK_FIX.md](QUICK_FIX.md)
- Changelog: [guides/CHANGELOG_FIXES.md](guides/CHANGELOG_FIXES.md)
- Verificación: [guides/VERIFICACION.md](guides/VERIFICACION.md)

## 📊 Mapeo de Documentación por Rol

### Desarrollador Backend
**Lectura obligatoria:**
1. [backend/README.md](backend/README.md)
2. [backend/API_REFERENCE.md](backend/API_REFERENCE.md)
3. [FASE_2_BACKEND_CORE.md](FASE_2_BACKEND_CORE.md)
4. [database/DATABASE_SETUP.md](database/DATABASE_SETUP.md)

**Referencia frecuente:**
- [backend/TESTING.md](backend/TESTING.md)
- [guides/MAKEFILE_GUIDE.md](guides/MAKEFILE_GUIDE.md)

### Desarrollador Frontend
**Lectura obligatoria:**
1. [frontend/README.md](frontend/README.md)
2. [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md)
3. [backend/API_REFERENCE.md](backend/API_REFERENCE.md)

**Referencia frecuente:**
- [frontend/TESTING.md](frontend/TESTING.md)
- [guides/MAKEFILE_GUIDE.md](guides/MAKEFILE_GUIDE.md)

### Desarrollador Dash
**Lectura obligatoria:**
1. [dash-app/README.md](dash-app/README.md)
2. [backend/API_REFERENCE.md](backend/API_REFERENCE.md)

**Referencia frecuente:**
- [guides/HOT_RELOAD.md](guides/HOT_RELOAD.md)

### DevOps / Infraestructura
**Lectura obligatoria:**
1. [FASE_1_INFRAESTRUCTURA.md](FASE_1_INFRAESTRUCTURA.md)
2. [database/DATABASE_SETUP.md](database/DATABASE_SETUP.md)
3. [guides/MAKEFILE_GUIDE.md](guides/MAKEFILE_GUIDE.md)

### Arquitecto / Tech Lead
**Lectura obligatoria:**
1. [FASE_0_PLANIFICACION.md](FASE_0_PLANIFICACION.md)
2. [RESUMEN_EJECUTIVO.md](RESUMEN_EJECUTIVO.md)
3. [README.md](README.md)

**Referencia de arquitectura:**
- [FASE_2_BACKEND_CORE.md](FASE_2_BACKEND_CORE.md)
- [FASE_3_FRONTEND.md](FASE_3_FRONTEND.md)
- [backend/FASE_2.1_DOCUMENTACION.md](backend/FASE_2.1_DOCUMENTACION.md)

## 📝 Convenciones de Documentación

### Nombres de Archivos
- **README.md**: Guía principal de cada carpeta
- **TESTING.md**: Documentación de testing
- **API_REFERENCE.md**: Referencia de API
- **FASE_X_*.md**: Documentación por fase de desarrollo
- Otros: SCREAMING_SNAKE_CASE.md

### Estructura de Documentos
Todos los documentos siguen esta estructura:
1. Título principal
2. Descripción breve
3. Índice (para docs largos)
4. Contenido principal
5. Ejemplos prácticos
6. Referencias cruzadas
7. Información de mantenimiento (fecha, equipo)

### Referencias Cruzadas
- Usar paths relativos desde `docs/`
- Ejemplo: `[Backend](backend/README.md)`
- Incluir anclas para secciones: `[Modelos](FASE_2_BACKEND_CORE.md#modelos)`

## 🔄 Mantenimiento

### Actualizar Documentación
Al agregar nueva funcionalidad:
1. Actualizar documento del componente (backend/frontend/dash-app)
2. Si aplica, actualizar guides/QUICK_REFERENCE.md
3. Si aplica, actualizar README.md principal

### Agregar Nueva Documentación
1. Colocar en la carpeta apropiada
2. Actualizar [README.md](README.md) con nueva referencia
3. Actualizar este archivo (ESTRUCTURA_DOCUMENTACION.md)

### Deprecar Documentación
- No eliminar, mover a `docs/archive/` (crear si no existe)
- Actualizar referencias que apunten al documento deprecated

## 📈 Métricas de Documentación

### Cobertura Actual

| Componente | Documentos | Estado |
|------------|-----------|--------|
| Backend | 4 | ✅ Completo |
| Frontend | 2 | ✅ Completo |
| Dash App | 1 | ✅ Completo |
| Base de Datos | 1 | ✅ Completo |
| Testing | 3 | ✅ Completo |
| Guías | 5 | ✅ Completo |
| Fases | 4 | ✅ Completo |

**Total**: 21 documentos

### Documentos Más Consultados
1. guides/QUICK_REFERENCE.md
2. backend/API_REFERENCE.md
3. guides/MAKEFILE_GUIDE.md
4. backend/README.md
5. frontend/README.md

## 🔗 Enlaces Útiles

### Documentación del Proyecto
- [Índice Principal](README.md)
- [README del Proyecto](../README.md)
- [Backend README](../backend/README.md)
- [Frontend README](../frontend/README.md)

### Recursos Externos
- [Flask Documentation](https://flask.palletsprojects.com/)
- [React Documentation](https://react.dev/)
- [Dash Documentation](https://dash.plotly.com/)

---

**Última actualización**: 2025-12-03
**Mantenido por**: Mining Analytics Team
**Versión**: 1.0.0
