# Fase 1: Infraestructura Base - Mining Analytics Platform

## 🎯 Objetivo de Esta Fase

Establecer la **estructura de carpetas, configuración de Docker, Makefiles y archivos de configuración base** para todo el proyecto. Esta fase NO incluye lógica de negocio, solo infraestructura.

---

## ✅ Qué se Implementó

### 1. Estructura de Carpetas Completa

```
mining-analytics-platform/
├── docker/
│   ├── Dockerfile.backend       ✅ Imagen Flask
│   ├── Dockerfile.frontend      ✅ Imagen Vite/React
│   ├── Dockerfile.dash          ✅ Imagen Dash
│   └── nginx/
│       └── nginx.conf           ✅ Reverse proxy (opcional)
├── docker-compose.yml           ✅ Base compose
├── docker-compose.dev.yml       ✅ Override para desarrollo
├── backend/
│   ├── app/
│   │   ├── __init__.py          ✅ Placeholder
│   │   ├── config.py            ✅ Configuraciones base
│   │   ├── extensions.py        ✅ Flask extensions
│   │   ├── api/                 📁 Vacío (Fase 2.1)
│   │   ├── models/              📁 Vacío (Fase 2)
│   │   ├── services/            📁 Vacío (Fase 2.1)
│   │   └── repositories/        📁 Vacío (Fase 2)
│   ├── requirements.txt         ✅ Dependencias Python
│   ├── requirements-dev.txt     ✅ Deps desarrollo
│   └── Makefile                 ✅ Comandos backend
├── frontend/
│   ├── package.json             ✅ Dependencias Node
│   ├── vite.config.ts           ✅ Config Vite
│   ├── tsconfig.json            ✅ Config TypeScript
│   ├── tailwind.config.js       ✅ Config Tailwind
│   └── Makefile                 ✅ Comandos frontend
├── dash-app/
│   ├── app/app.py               ✅ Placeholder Dash
│   ├── requirements.txt         ✅ Deps Dash
│   └── Makefile                 ✅ Comandos dash
├── scripts/
│   ├── download_dataset.py      ✅ Placeholder
│   ├── seed_database.py         ✅ Placeholder
│   └── clean_database.py        ✅ Placeholder
├── data/
│   └── .gitkeep                 ✅ Mantener carpeta
├── .env.example                 ✅ Template env vars
├── .gitignore                   ✅ Ignorar archivos
├── Makefile                     ✅ Comandos raíz
└── README.md                    ✅ Documentación
```

---

### 2. Docker Configuration

#### `docker-compose.yml` - Base
Define servicios base (backend, frontend, dash) con configuración común.

#### `docker-compose.dev.yml` - Desarrollo
Configuración para desarrollo local:
- ✅ **Hot-reload** para todos los servicios
- ✅ **Volúmenes montados** para editar código en vivo
- ✅ **PostgreSQL** incluida en puerto 5476
- ✅ **Puertos expuestos**: Backend (5000), Frontend (3000), Dash (8050)

---

### 3. Makefiles

#### Makefile Raíz
```makefile
make install-all        # Instala deps de todos los módulos
make dev                # Levanta todo con Docker
make dev-backend-local  # Solo backend sin Docker
make db-init            # Inicializa BD
make db-seed            # Carga datos
make db-reset           # Reinicia BD
make test               # Todos los tests
make docker-build       # Construye imágenes
make docker-down        # Baja contenedores
make lint               # Linting
make clean              # Limpia cache
```

#### Backend Makefile
```makefile
make install    # pip install
make test       # pytest
make lint       # flake8
make format     # black
make run        # flask run
```

#### Frontend Makefile
```makefile
make install    # npm install
make dev        # npm run dev
make build      # npm run build
make lint       # eslint
```

---

### 4. Archivos de Configuración

#### `.env.example`
Template de variables de entorno con todas las configuraciones necesarias:
- ✅ Flask config (SECRET_KEY, JWT_SECRET_KEY)
- ✅ Database URLs para SQLite/PostgreSQL/MSSQL
- ✅ Frontend URLs (VITE_API_URL, VITE_DASH_URL)
- ✅ Dash config

#### `.gitignore`
Ignora archivos innecesarios:
- Python cache (`__pycache__`, `*.pyc`)
- Node modules
- Env files (`.env`)
- Build artifacts (`dist/`, `build/`)
- Datos locales (`data/*.db`, `data/*.csv`)

#### Backend `requirements.txt`
```
flask
flask-sqlalchemy
flask-migrate
flask-cors
python-dotenv
psycopg2-binary
gunicorn
pandas
numpy
```

#### Frontend `package.json`
```json
{
  "dependencies": {
    "react": "^18.2.0",
    "react-router-dom": "^6.14.1",
    "axios": "^1.4.0"
  },
  "devDependencies": {
    "@vitejs/plugin-react": "^4.0.3",
    "tailwindcss": "^3.3.3",
    "typescript": "^5.0.2",
    "vite": "^4.4.5"
  }
}
```

---

## 🚀 Cómo Usar Esta Fase

### Opción A: Levantar Todo con Docker (Recomendado)

```bash
# 1. Copiar variables de entorno
cp .env.example .env

# 2. Levantar todos los servicios
make dev
```

**Servicios disponibles:**
- Backend: http://localhost:5000
- Frontend: http://localhost:3000
- Dash: http://localhost:8050
- PostgreSQL: localhost:5476

---

### Opción B: Desarrollo Local (Sin Docker)

Útil para debugging o cuando Docker no está disponible.

#### Terminal 1 - Base de Datos
```bash
make dev-db
```

#### Terminal 2 - Backend
```bash
cd backend
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r requirements.txt
flask run
```

#### Terminal 3 - Frontend
```bash
cd frontend
npm install
npm run dev
```

#### Terminal 4 - Dash
```bash
cd dash-app
pip install -r requirements.txt
python app/app.py
```

---

### Verificar Instalación

```bash
# 1. Verificar estructura
tree -L 2  # o dir /s en Windows

# 2. Validar docker-compose
docker-compose -f docker-compose.yml -f docker-compose.dev.yml config

# 3. Instalar dependencias localmente (opcional)
make install-all
```

---

## 📝 Comandos Útiles

### Docker
```bash
# Ver logs
make docker-logs

# Reconstruir imágenes
make docker-build

# Detener todo
make docker-down

# Limpiar volumes
docker-compose down -v
```

### Base de Datos (cuando esté implementada en Fase 2)
```bash
# Conectar con DBeaver/PgAdmin
Host: localhost
Port: 5476
DB: mining_analytics
User: mining_user
Pass: mining_pass
```

### Desarrollo
```bash
# Formatear código Python
make format

# Linting
make lint

# Limpiar cache
make clean
```

---

## ⚠️ Problemas Comunes

### Docker compose no reconocido
**Solución**: Usar `docker compose` (sin guión) en Docker Desktop reciente:
```bash
docker compose -f docker-compose.yml -f docker-compose.dev.yml up
```

### Puerto ocupado
**Solución**: Cambiar puerto en `docker-compose.dev.yml`:
```yaml
ports:
  - "5001:5000"  # Cambiar 5000 por 5001
```

### Permisos en Windows
**Solución**: Ejecutar PowerShell como administrador o ajustar permisos de carpeta.

---

## 📊 Estado de Carpetas

| Carpeta | Estado | Nota |
|---------|--------|------|
| `/docker` | ✅ Completo | Dockerfiles listos |
| `/backend/app` | 🟡 Estructura | Solo config, sin lógica |
| `/frontend/src` | 🟡 Estructura | Solo config, sin componentes |
| `/dash-app` | 🟡 Placeholder | App básica |
| `/scripts` | 🟡 Placeholders | Implementados en Fase 2 |
| `/data` | ✅ Vacío | Se llenará con dataset |

---

## ✅ Criterios de Aceptación Cumplidos

- ✅ `make install-all` ejecuta sin errores
- ✅ `docker-compose config` valida correctamente
- ✅ Estructura de carpetas creada completamente
- ✅ Archivos de configuración sintácticamente válidos
- ✅ README documenta todos los comandos
- ✅ `.env.example` tiene todas las variables necesarias

---

## ➡️ Próximos Pasos

Con la infraestructura lista, se procede a:

**Fase 2: Backend Core**
- Implementar Application Factory Pattern
- Crear modelos SQLAlchemy
- Database Factory Pattern
- Scripts de datos (seed, clean)

---

## 📚 Archivos Clave de Esta Fase

- [`Makefile`](file:///mining-analytics-platform/Makefile) - Comandos principales
- [`docker-compose.dev.yml`](file:///mining-analytics-platform/docker-compose.dev.yml) - Config desarrollo
- [`.env.example`](file:///mining-analytics-platform/.env.example) - Template env vars
- [`README.md`](file:///mining-analytics-platform/README.md) - Docs proyecto

---

**Complejidad**: Baja (configuración, no lógica)  
**Duración**: ~2 horas  
**Dependencias**: Ninguna (fase inicial)
