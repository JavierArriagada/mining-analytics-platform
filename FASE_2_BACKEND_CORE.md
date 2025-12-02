# Fase 2: Backend Core - Mining Analytics Platform

## 🎯 Objetivo de Esta Fase

Implementar el **backend central con Flask**, incluyendo modelos de base de datos, repositorios, Database Factory Pattern, y scripts de gestión de datos. Esta fase sienta las bases para la API REST (Fase 2.1).

---

## ✅ Qué se Implementó

### 1. Sistema de Configuración (`app/config.py`)

#### Clases de Configuración
```python
- Config (base)
- DevelopmentConfig
- ProductionConfig  
- TestingConfig
```

**Uso**:
```python
from app import create_app
app = create_app('development')  # o 'production', 'testing'
```

**Por qué**: Permite cambiar configuración según entorno sin modificar código.

---

### 2. Database Factory Pattern (`app/database/`)

#### Estructura Implementada
```
app/database/
├── __init__.py
├── base.py                # DatabaseAdapter (interfaz)
├── factory.py             # DatabaseFactory
├── sqlite_adapter.py      # Implementación SQLite
├── postgresql_adapter.py  # Implementación PostgreSQL
└── mssql_adapter.py       # Implementación SQL Server
```

#### ¿Por Qué Factory Pattern?

**Problema**: Necesitamos soportar múltiples bases de datos sin cambiar código.

**Solución**: Factory Pattern que crea el adapter correcto según configuración.

**Ejemplo de Uso**:
```python
from app.database.factory import DatabaseFactory

# Automáticamente usa el tipo configurado en DATABASE_TYPE
adapter = DatabaseFactory.create_adapter()

# O especificar manualmente
adapter = DatabaseFactory.create_adapter('postgresql')

# Verificar conexión
if adapter.health_check():
    print("DB conectada!")
```

**Cambiar de BD**:
```bash
# En .env, simplemente cambiar:
DATABASE_TYPE=sqlite
# a
DATABASE_TYPE=postgresql
```

---

### 3. Modelos SQLAlchemy (`app/models/`)

#### User Model (`models/user.py`)
```python
class User(db.Model):
    id: Integer
    username: String (unique)
    password_hash: String
    role: String ('admin' | 'user')
    created_at: DateTime
    updated_at: DateTime
    
    # Métodos
    set_password(password)      # Hash password
    check_password(password)    # Verify password
    to_dict()                   # Serializar a dict
```

**Uso**:
```python
from app.models.user import User

# Crear usuario
admin = User(username='admin', role='admin')
admin.set_password('admin')

# Verificar password
if admin.check_password('admin'):
    print("Login exitoso")
```

---

#### MiningData Model (`models/mining.py`)

**Campos basados en dataset Kaggle Mining Process**:
```python
class MiningData(db.Model):
    # Identificación
    id: Integer
    timestamp: DateTime
    
    # Feed (entrada)
    iron_feed: Float
    silica_feed: Float
    
    # Reagentes y pulpa
    starch_flow: Float
    amina_flow: Float
    ore_pulp_flow: Float
    ore_pulp_ph: Float
    ore_pulp_density: Float
    
    # Columnas de flotación (1-7)
    flotation_column_01_air_flow: Float
    flotation_column_01_level: Float
    # ... (hasta column 07)
    
    # Output (concentrado)
    iron_concentrate: Float
    silica_concentrate: Float
    
    # KPI calculado
    recovery: Float
```

**Por qué tantos campos**: Replica el dataset real de Kaggle para análisis de proceso de flotación.

---

#### KPISnapshot Model (`models/kpi.py`)
```python
class KPISnapshot(db.Model):
    id: Integer
    timestamp: DateTime
    kpi_type: String        # 'daily_recovery', 'hourly_tph', etc.
    value: Float
    metadata_json: Text     # Datos adicionales en JSON
    
    # Métodos
    set_metadata(data: dict)
    get_metadata() -> dict
```

**Uso**: Almacenar snapshots de KPIs calculados para consultas rápidas.

---

### 4. Repositorios (`app/repositories/`)

#### BaseRepository (`repositories/base.py`)
Patrón Repository genérico con operaciones CRUD:
```python
class BaseRepository:
    get_all() -> List[T]
    get_by_id(id: int) -> T
    create(**kwargs) -> T
    update(instance: T, **kwargs) -> T
    delete(instance: T) -> None
```

**Por qué**: Abstrae acceso a datos, facilita testing y cambios futuros.

---

#### ProcessDataRepository
```python
class ProcessDataRepository(BaseRepository):
    get_by_date_range(start, end)  # Filtrar por fechas
    get_latest()                     # Último registro
    get_aggregates(start, end)       # Agregaciones (avg, sum)
```

**Uso**:
```python
from app.repositories.process_data_repository import ProcessDataRepository
from datetime import datetime, timedelta

repo = ProcessDataRepository()

# Últimos datos
latest = repo.get_latest()

# Datos de las últimas 24h
start = datetime.utcnow() - timedelta(hours=24)
end = datetime.utcnow()
data = repo.get_by_date_range(start, end)
```

---

#### UserRepository
```python
class UserRepository(BaseRepository):
    get_by_username(username: str)  # Buscar por username
    create_user(username, password, role='user')
```

---

### 5. Application Factory (`app/__init__.py`)

#### create_app()
```python
def create_app(config_name='development'):
    app = Flask(__name__)
    app.config.from_object(config[config_name])
    
    # Inicializar extensiones
    init_extensions(app)
    
    # Registrar blueprints (Fase 2.1)
    register_blueprints(app)
    
    # Registrar CLI commands
    register_commands(app)
    
    # Health check
    @app.route('/health')
    def health(): ...
    
    return app
```

**Por qué Application Factory**:
- ✅ Permite crear múltiples instancias (dev, test, prod)
- ✅ Facilita testing
- ✅ Evita problemas de imports circulares

**Uso**:
```python
# En desarrollo
app = create_app('development')

# En tests
app = create_app('testing')
```

---

### 6. Comandos CLI (`app/cli.py`)

#### Comandos Implementados
```bash
flask init-db      # Crea todas las tablas
flask seed-db      # Carga usuarios default (admin/user)
flask reset-db     # Drop + create tables
```

**Uso dentro de Docker**:
```bash
docker-compose exec backend flask init-db
docker-compose exec backend flask seed-db
```

**Usuarios creados por `seed-db`**:
- **Admin**: username=`admin`, password=`admin`, role=`admin`
- **User**: username=`user`, password=`user`, role=`user`

---

### 7. Scripts de Datos (`scripts/`)

#### `download_dataset.py`
```python
# Descarga dataset de Kaggle (o crea mock para desarrollo)
# Guarda en: data/raw_data.csv
```

**Uso**:
```bash
python scripts/download_dataset.py
```

**Nota**: Actualmente genera datos mock. Para datos reales de Kaggle:
```bash
# Instalar kaggle CLI
pip install kaggle

# Configurar API key en ~/.kaggle/kaggle.json
kaggle datasets download -d edumagalhaes/quality-prediction-in-a-mining-process
```

---

#### `seed_database.py`
```python
# Lee data/raw_data.csv
# Crea usuarios admin/user
# Inserta datos en tabla mining_data
# Calcula campo 'recovery'
```

**Uso**:
```bash
python scripts/seed_database.py
```

**Flujo**:
1. Crea tablas (`db.create_all()`)
2. Inserta usuarios default
3. Lee CSV
4. Parsea fechas
5. Calcula recovery = (concentrate / feed) × 100
6. Bulk insert (100 registros por default para velocidad)

---

#### `clean_database.py`
```python
# Drop all tables
```

**Uso**:
```bash
python scripts/clean_database.py
```

---

### 8. Tests Unitarios (`tests/`)

#### Estructura
```
tests/
├── conftest.py                  # Fixtures (app, client)
├── test_database_factory.py     # Tests del Factory
├── test_models.py               # Tests de modelos
├── test_repositories.py         # Tests de repos
└── test_seed_scripts.py         # Tests de scripts
```

#### Fixtures Principales
```python
@pytest.fixture
def app():
    """App configurada para testing (SQLite in-memory)"""
    
@pytest.fixture  
def client(app):
    """Test client para HTTP requests"""
```

**Ejecutar tests**:
```bash
cd backend
make test
# o
PYTHONPATH=. pytest tests/ -v
```

---

## 🚀 Cómo Usar Esta Fase

### Setup Inicial

#### 1. Instalar Dependencias
```bash
cd backend
pip install -r requirements.txt
pip install -r requirements-dev.txt
```

#### 2. Configurar Base de Datos
```bash
# Opción A: SQLite (desarrollo local)
export DATABASE_TYPE=sqlite
export DATABASE_URL=sqlite:///data/mining.db

# Opción B: PostgreSQL (con Docker)
export DATABASE_TYPE=postgresql
export DATABASE_URL=postgresql://mining_user:mining_pass@localhost:5476/mining_analytics
```

#### 3. Inicializar y Cargar Datos
```bash
# Descargar dataset
python scripts/download_dataset.py

# Crear tablas
flask init-db

# Cargar datos
python scripts/seed_database.py
```

---

### Verificar Instalación

#### 1. Flask Shell
```bash
flask shell
```

```python
>>> from app.models.user import User
>>> User.query.all()
[<User admin>, <User user>]

>>> from app.models.mining import MiningData
>>> MiningData.query.count()
100

>>> latest = MiningData.query.order_by(MiningData.timestamp.desc()).first()
>>> latest.recovery
80.5
```

#### 2. Repositorios
```python
>>> from app.repositories.user_repository import UserRepository
>>> repo = UserRepository()
>>> admin = repo.get_by_username('admin')
>>> admin.check_password('admin')
True
```

#### 3. Database Factory
```python
>>> from app.database.factory import DatabaseFactory
>>> adapter = DatabaseFactory.create_adapter()
>>> adapter.health_check()
True
>>> adapter.get_connection_info()
{'type': 'postgresql', 'url': '...'}
```

---

### Cambiar de Base de Datos

**SQLite → PostgreSQL**:
```bash
# 1. Cambiar .env
DATABASE_TYPE=postgresql
DATABASE_URL=postgresql://mining_user:mining_pass@db:5432/mining_analytics

# 2. Reiniciar
flask reset-db
python scripts/seed_database.py
```

**PostgreSQL → SQL Server**:
```bash
DATABASE_TYPE=mssql  
DATABASE_URL=mssql+pymssql://sa:Pass@localhost:1433/mining_db
```

No se requiere cambio de código, solo configuración.

---

## 📊 Diagrama de Flujo de Datos

```
Usuario ejecuta script
       ↓
download_dataset.py → CSV en /data
       ↓
seed_database.py
       ↓
Lee CSV → Parsea → Calcula KPIs
       ↓
Database Factory
       ↓
Adapter (SQLite/Postgres/MSSQL)
       ↓
SQLAlchemy ORM
       ↓
Tablas creadas y pobladas
```

---

## 🧪 Testing

### Ejecutar Todos los Tests
```bash
make test
```

### Tests Específicos
```bash
# Solo factory
PYTHONPATH=. pytest tests/test_database_factory.py -v

# Solo modelos
PYTHONPATH=. pytest tests/test_models.py -v

# Con coverage
PYTHONPATH=. pytest --cov=app tests/
```

### Ejemplo de Test
```python
def test_user_password_hashing(app):
    """Test que el hash de password funciona"""
    u = User(username='test')
    u.set_password('cat')
    
    assert u.check_password('cat')
    assert not u.check_password('dog')
```

---

## ⚠️ Problemas Comunes

### Error: "No module named 'app'"
**Solución**:
```bash
export PYTHONPATH=.
# o usar make test que lo configura
```

### Error: "No such table: mining_data"
**Solución**:
```bash
flask init-db
python scripts/seed_database.py
```

### Connection refused (PostgreSQL)
**Solución**:
```bash
# Verificar que DB está corriendo
docker-compose ps

# Levantar DB
make dev-db
```

### Tests fallan: "Target database is not up to date"
**Solución**: Los tests usan SQLite in-memory, no necesitan migraciones. Verificar `conftest.py`:
```python
db.create_all()  # ← Debe estar en fixture
```

---

## 📈 Métricas de Esta Fase

| Componente | Líneas de Código | Tests |
|------------|------------------|-------|
| Models | ~150 | 5 |
| Repositories | ~100 | 3 |
| Database Factory | ~120 | 4 |
| Scripts | ~150 | 2 |
| Config/CLI | ~80 | - |
| **Total** | **~600** | **14** |

---

## ✅ Criterios de Aceptación Cumplidos

- ✅ Application Factory implementado
- ✅ Database Factory con 3 adapters (SQLite, PostgreSQL, MSSQL)
- ✅ Modelos User, MiningData, KPISnapshot creados
- ✅ Repositorios con operaciones CRUD
- ✅ Scripts de datos funcionales
- ✅ Tests unitarios pasando
- ✅ CLI commands operativos
- ✅ Cambio de BD sin modificar código

---

## ➡️ Próximos Pasos

Con el backend core listo, se procede a:

**Fase 2.1: API REST y Servicios**
- Capa de servicios (ProcessDataService, KPIService, PandasAnalyticsService)
- Blueprints REST con endpoints
- Schemas de validación (Marshmallow)
- Manejo de errores y paginación

Ver: [`FASE_2.1_DOCUMENTACION.md`](file:///backend/FASE_2.1_DOCUMENTACION.md)

---

## 📚 Archivos Clave de Esta Fase

### Implementación
- [`app/__init__.py`](file:///backend/app/__init__.py) - Application Factory
- [`app/config.py`](file:///backend/app/config.py) - Configuraciones
- [`app/database/factory.py`](file:///backend/app/database/factory.py) - Database Factory
- [`app/models/mining.py`](file:///backend/app/models/mining.py) - Modelo principal
- [`scripts/seed_database.py`](file:///backend/app/scripts/seed_database.py) - Script de datos

### Testing
- [`tests/conftest.py`](file:///backend/tests/conftest.py) - Fixtures
- [`tests/test_models.py`](file:///backend/tests/test_models.py) - Tests modelos

---

**Complejidad**: Media-Alta (patterns, ORM, testing)  
**Duración**: ~4-6 horas  
**Dependencias**: Fase 1 completada
