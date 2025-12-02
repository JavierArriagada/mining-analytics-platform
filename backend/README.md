# Backend - Mining Analytics Platform

Backend API REST para la plataforma de analítica minera.

## Stack Tecnológico

- **Framework**: Flask 3.x
- **ORM**: SQLAlchemy
- **Validación**: Marshmallow
- **Testing**: Pytest
- **Base de Datos**: PostgreSQL (dev/prod), SQLite (testing)

## Estructura del Proyecto

```
backend/
├── app/
│   ├── __init__.py         # Application Factory
│   ├── config.py           # Configuraciones
│   ├── extensions.py       # Flask extensions
│   ├── cli.py              # Comandos CLI
│   ├── models/             # Modelos SQLAlchemy
│   ├── repositories/       # Capa de acceso a datos
│   ├── services/           # Lógica de negocio
│   ├── api/                # Endpoints REST
│   ├── database/           # Database Factory Pattern
│   └── utils/              # Utilidades (errors, pagination)
├── tests/                  # Tests con Pytest
├── requirements.txt
└── Makefile
```

## Inicio Rápido

### 1. Instalar dependencias
```bash
pip install -r requirements.txt
```

### 2. Configurar entorno
```bash
cp ../.env.example ../.env
# Editar DATABASE_URL según tu configuración
```

### 3. Inicializar base de datos
```bash
flask init-db
flask seed-db
```

### 4. Ejecutar servidor
```bash
flask run
# o
make run
```

El servidor estará en `http://localhost:5000`

## Comandos Disponibles

```bash
make install    # Instalar dependencias
make run        # Ejecutar servidor de desarrollo
make test       # Ejecutar tests
make lint       # Linting con flake8
make format     # Formatear código con black
```

## Flask CLI Commands

```bash
flask init-db   # Crear tablas en la base de datos
flask seed-db   # Cargar datos de prueba
flask reset-db  # Reiniciar base de datos
```

## Testing

Ver `tests/README.md` para documentación completa de tests.

```bash
# Todos los tests
make test

# Tests específicos
PYTHONPATH=. pytest tests/api/ -v

# Con coverage
PYTHONPATH=. pytest --cov=app tests/
```

## API Documentation

Ver documentación completa en:
- `FASE_2.1_DOCUMENTACION.md` - Documentación detallada
- `API_REFERENCE.md` - Referencia rápida

### Endpoints Principales

- `/api/health` - Health checks
- `/api/process-data` - Datos de proceso
- `/api/kpis` - KPIs calculados
- `/api/analytics` - Análisis con Pandas

## Desarrollo

### Agregar un nuevo endpoint

1. Crear servicio en `app/services/`
2. Crear blueprint en `app/api/`
3. Registrar blueprint en `app/api/__init__.py`
4. Crear schema en `app/api/schemas/`
5. Escribir tests en `tests/api/`

### Agregar un nuevo modelo

1. Crear modelo en `app/models/`
2. Importar en `app/__init__.py` (para que Alembic lo detecte)
3. Crear repositorio en `app/repositories/`
4. Escribir tests en `tests/test_models.py`

## Configuración de Base de Datos

El proyecto usa un **Database Factory Pattern** que permite cambiar entre bases de datos fácilmente:

```env
# SQLite (para desarrollo)
DATABASE_TYPE=sqlite
DATABASE_URL=sqlite:///data/mining.db

# PostgreSQL
DATABASE_TYPE=postgresql
DATABASE_URL=postgresql://user:pass@localhost:5432/mining_db

# SQL Server
DATABASE_TYPE=mssql
DATABASE_URL=mssql+pymssql://user:pass@localhost:1433/mining_db
```

Ver `app/database/` para la implementación del factory.

## Troubleshooting

### Error: Module 'app' has no attribute 'create_app'
```bash
export PYTHONPATH=.
```

### Error: No such tabla
```bash
flask init-db
flask seed-db
```

### Puerto 5000 ocupado
```bash
export FLASK_RUN_PORT=5001
```

## Recursos

- **Documentación completa**: `FASE_2.1_DOCUMENTACION.md`
- **API Reference**: `API_REFERENCE.md`
- **Tests**: `tests/README.md`
