# Fase 2.1: API REST y Servicios - Documentación Completa

## 📋 Índice
1. [Visión General](#visión-general)
2. [Arquitectura de la Capa de Servicios](#arquitectura-de-la-capa-de-servicios)
3. [API REST - Referencia Completa](#api-rest---referencia-completa)
4. [Configuración y Ejecución](#configuración-y-ejecución)
5. [Testing](#testing)
6. [Solución de Problemas](#solución-de-problemas)

---

## Visión General

Esta fase implementa la **capa de servicios de negocio** y la **API REST** para la plataforma de analítica minera. Proporciona endpoints HTTP para acceder a datos de proceso, KPIs calculados y funcionalidades de análisis con Pandas.

### Componentes Principales

```
backend/app/
├── services/              # Lógica de negocio
│   ├── process_data_service.py
│   ├── kpi_service.py
│   └── pandas_analytics_service.py
├── api/                   # Endpoints REST
│   ├── health.py
│   ├── process_data.py
│   ├── kpis.py
│   └── analytics.py
├── api/schemas/           # Validación y serialización
│   ├── process_data.py
│   ├── kpis.py
│   └── analytics.py
└── utils/                 # Utilidades
    ├── errors.py
    └── pagination.py
```

---

## Arquitectura de la Capa de Servicios

### 1. ProcessDataService (`services/process_data_service.py`)

**Propósito**: Gestiona el acceso y análisis de datos del proceso de flotación.

**Métodos Principales**:

```python
get_time_series(start: datetime, end: datetime, columns: list) -> pd.DataFrame
```
- **Qué hace**: Extrae series temporales de datos filtrados por rango de fechas
- **Uso típico**: Generar gráficos de línea en dashboards
- **Retorna**: DataFrame de Pandas con las columnas solicitadas

```python
get_latest_readings(limit: int = 100) -> list
```
- **Qué hace**: Obtiene las últimas N lecturas ordenadas por timestamp
- **Uso típico**: Mostrar datos en tiempo real
- **Retorna**: Lista de diccionarios con los datos

```python
get_statistics(column: str, period: str) -> dict
```
- **Qué hace**: Calcula estadísticas descriptivas (mean, std, min, max) para una columna
- **Uso típico**: Análisis exploratorio de datos
- **Retorna**: Diccionario con métricas estadísticas

```python
detect_anomalies(column: str, threshold: float = 3.0) -> list
```
- **Qué hace**: Detecta valores anómalos usando el método Z-score
- **Uso típico**: Alertas y monitoreo de calidad
- **Retorna**: Lista de registros anómalos

---

### 2. KPIService (`services/kpi_service.py`)

**Propósito**: Calcula indicadores clave de rendimiento (KPIs) para la operación minera.

**Métodos Principales**:

```python
calculate_recovery(start: datetime, end: datetime) -> float
```
- **Qué hace**: Calcula el porcentaje promedio de recuperación de mineral
- **Fórmula**: Promedio del campo `recovery` en el rango de fechas
- **Unidad**: Porcentaje (%)

```python
calculate_availability(start: datetime, end: datetime) -> float
```
- **Qué hace**: Calcula la disponibilidad del equipo
- **Fórmula**: (Lecturas reales / Lecturas esperadas) × 100
- **Unidad**: Porcentaje (%)

```python
calculate_energy_consumption(start: datetime, end: datetime) -> float
```
- **Qué hace**: Calcula el consumo energético total
- **Nota**: Implementación placeholder (en producción sumaría columnas de energía reales)
- **Unidad**: kWh

```python
calculate_tph(start: datetime, end: datetime) -> float
```
- **Qué hace**: Calcula toneladas por hora promedio
- **Fórmula**: (ore_pulp_flow × ore_pulp_density) / 1000
- **Unidad**: t/h

```python
get_kpi_dashboard_data(period: str = '24h') -> dict
```
- **Qué hace**: Obtiene todos los KPIs en un solo llamado
- **Períodos soportados**: '24h', '7d', '30d'
- **Retorna**: Diccionario con recovery, availability, energy_consumption, tph

```python
get_kpi_trends(kpi_type: str, days: int = 30) -> list
```
- **Qué hace**: Obtiene la evolución histórica de un KPI
- **KPI types**: 'recovery', 'availability', 'energy', 'tph'
- **Retorna**: Lista de puntos (fecha, valor) para graficar tendencias

---

### 3. PandasAnalyticsService (`services/pandas_analytics_service.py`)

**Propósito**: Proporciona funcionalidades de análisis de datos con Pandas para el módulo demo.

**Métodos Principales**:

```python
analyze_uploaded_csv(file) -> dict
```
- **Qué hace**: Análisis exploratorio completo de un CSV cargado
- **Incluye**:
  - Shape (filas, columnas)
  - Tipos de datos
  - Valores nulos por columna
  - Estadísticas descriptivas
  - Matriz de correlación
  - Preview de primeras 10 filas
- **Uso**: Upload de CSV por el usuario para análisis rápido

```python
transform_dataframe(df: pd.DataFrame, operations: list) -> tuple
```
- **Qué hace**: Aplica pipeline de transformaciones a un DataFrame
- **Operaciones soportadas**:
  - `fillna`: Rellenar valores nulos
  - `dropna`: Eliminar filas con nulos
  - `drop_duplicates`: Eliminar duplicados
  - `filter`: Filtrar filas por condición
- **Retorna**: (DataFrame transformado, reporte de cambios)

```python
generate_report(df: pd.DataFrame, config: dict) -> dict
```
- **Qué hace**: Genera reportes con agregaciones custom
- **Config ejemplo**:
  ```json
  {
    "groupby": ["categoria"],
    "aggregations": {
      "ventas": ["sum", "mean"],
      "cantidad": ["count"]
    }
  }
  ```
- **Retorna**: DataFrame agregado como lista de registros

---

## API REST - Referencia Completa

### Formato de Respuesta Estándar

**Respuesta Exitosa**:
```json
{
  "success": true,
  "data": { ... },
  "meta": {
    "timestamp": "2024-01-15T10:30:00Z",
    "request_id": "uuid"
  }
}
```

**Respuesta con Paginación**:
```json
{
  "success": true,
  "data": [ ... ],
  "pagination": {
    "page": 1,
    "per_page": 20,
    "total": 1500,
    "pages": 75
  },
  "meta": { ... }
}
```

**Respuesta de Error**:
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid date format",
    "details": { ... }
  }
}
```

---

### 🩺 Health Check Endpoints

#### `GET /api/health`
Verifica que el servicio esté funcionando.

**Response**:
```json
{
  "success": true,
  "data": {
    "status": "ok",
    "service": "mining-analytics-api",
    "version": "1.0.0"
  }
}
```

#### `GET /api/health/db`
Verifica la conexión a la base de datos.

**Response**:
```json
{
  "success": true,
  "data": {
    "status": "connected",
    "db_type": "postgresql"
  }
}
```

---

### 📊 Process Data Endpoints

#### `GET /api/process-data`
Lista paginada de datos de proceso con filtros opcionales.

**Query Params**:
- `page` (int): Número de página (default: 1)
- `per_page` (int): Resultados por página (default: 20, max: 100)
- `start_date` (ISO 8601): Filtro fecha inicio
- `end_date` (ISO 8601): Filtro fecha fin

**Ejemplo**:
```bash
GET /api/process-data?page=1&per_page=10&start_date=2023-03-10T00:00:00&end_date=2023-03-11T00:00:00
```

**Response**:
```json
{
  "success": true,
  "data": [
    {
      "id": 1,
      "timestamp": "2023-03-10T00:00:00",
      "iron_feed": 55.2,
      "iron_concentrate": 66.91,
      "recovery": 80.5
    }
  ],
  "pagination": {
    "page": 1,
    "per_page": 10,
    "total": 100,
    "pages": 10
  }
}
```

---

#### `GET /api/process-data/{id}`
Obtiene un registro específico por ID.

**Response**:
```json
{
  "success": true,
  "data": {
    "id": 1,
    "timestamp": "2023-03-10T00:00:00",
    "iron_feed": 55.2,
    "silica_feed": 16.9,
    "starch_flow": 3019.53,
    "ore_pulp_flow": 395.71,
    "ore_pulp_ph": 10.06,
    "iron_concentrate": 66.91,
    "recovery": 80.5
  }
}
```

---

#### `GET /api/process-data/latest`
Obtiene las últimas N lecturas.

**Query Params**:
- `limit` (int): Número de registros (default: 100, max: 1000)

**Ejemplo**:
```bash
GET /api/process-data/latest?limit=5
```

---

#### `GET /api/process-data/time-series`
Obtiene serie temporal para gráficos.

**Query Params** (requeridos):
- `start_date` (ISO 8601)
- `end_date` (ISO 8601)
- `columns` (string): Lista separada por comas (opcional)

**Ejemplo**:
```bash
GET /api/process-data/time-series?start_date=2023-03-10T00:00:00&end_date=2023-03-11T00:00:00&columns=iron_feed,recovery
```

**Response**:
```json
{
  "success": true,
  "data": [
    {
      "timestamp": "2023-03-10T00:00:00",
      "iron_feed": 55.2,
      "recovery": 80.5
    }
  ]
}
```

---

#### `GET /api/process-data/statistics`
Obtiene estadísticas para una columna.

**Query Params** (requeridos):
- `column` (string): Nombre de la columna

**Ejemplo**:
```bash
GET /api/process-data/statistics?column=iron_feed
```

**Response**:
```json
{
  "success": true,
  "data": {
    "column": "iron_feed",
    "mean": 55.2,
    "std": 2.1,
    "min": 50.0,
    "max": 60.0,
    "count": 100
  }
}
```

---

### 📈 KPI Endpoints

#### `GET /api/kpis/dashboard`
Obtiene todos los KPIs para el dashboard principal.

**Query Params**:
- `period` (string): '24h', '7d', '30d' (default: '24h')

**Response**:
```json
{
  "success": true,
  "data": {
    "recovery": {
      "value": 85.4,
      "unit": "%",
      "period": "24h"
    },
    "availability": {
      "value": 92.1,
      "unit": "%",
      "period": "24h"
    },
    "energy_consumption": {
      "value": 15000,
      "unit": "kWh",
      "period": "24h"
    },
    "tph": {
      "value": 2400,
      "unit": "t/h",
      "period": "24h"
    }
  }
}
```

---

#### `GET /api/kpis/recovery`
KPI de recuperación de mineral.

**Query Params** (opcionales):
- `start_date`, `end_date` (default: últimas 24h)

**Response**:
```json
{
  "success": true,
  "data": {
    "value": 85.4,
    "unit": "%",
    "period": {
      "start": "2024-01-14T10:30:00Z",
      "end": "2024-01-15T10:30:00Z"
    }
  }
}
```

---

#### `GET /api/kpis/availability`
KPI de disponibilidad de planta.

---

#### `GET /api/kpis/energy`
KPI de consumo energético.

---

#### `GET /api/kpis/tph`
KPI de toneladas por hora.

---

#### `GET /api/kpis/trends/{kpi_type}`
Tendencias históricas de un KPI.

**Path Params**:
- `kpi_type`: 'recovery', 'availability', 'energy', 'tph'

**Query Params**:
- `days` (int): Días históricos (default: 30, max: 90)

**Ejemplo**:
```bash
GET /api/kpis/trends/recovery?days=7
```

**Response**:
```json
{
  "success": true,
  "data": [
    {"date": "2024-01-08T00:00:00Z", "value": 84.2},
    {"date": "2024-01-09T00:00:00Z", "value": 85.1},
    {"date": "2024-01-10T00:00:00Z", "value": 83.8}
  ]
}
```

---

### 🔬 Analytics Endpoints (Módulo Pandas Demo)

#### `POST /api/analytics/explore`
Análisis exploratorio de CSV cargado.

**Request**:
- Content-Type: `multipart/form-data`
- Body: archivo CSV con key `file`

**Ejemplo con curl**:
```bash
curl -X POST http://localhost:5000/api/analytics/explore \
  -F "file=@data.csv"
```

**Response**:
```json
{
  "success": true,
  "data": {
    "shape": {"rows": 100, "columns": 5},
    "columns": ["col1", "col2", "col3"],
    "dtypes": {"col1": "int64", "col2": "float64"},
    "nulls": {"col1": 0, "col2": 5},
    "statistics": {
      "col1": {"mean": 10.5, "std": 2.1}
    },
    "correlations": {
      "col1": {"col1": 1.0, "col2": 0.85}
    },
    "preview": [
      {"col1": 1, "col2": 2.5}
    ]
  }
}
```

---

#### `POST /api/analytics/transform`
Aplica pipeline de transformaciones.

**Request**:
```json
{
  "dataframe": [
    {"col1": 1, "col2": null},
    {"col1": 2, "col2": 3.5}
  ],
  "operations": [
    {"type": "fillna", "params": {"value": 0}},
    {"type": "drop_duplicates", "params": {}}
  ]
}
```

**Response**:
```json
{
  "success": true,
  "data": {
    "transformed": [
      {"col1": 1, "col2": 0},
      {"col1": 2, "col2": 3.5}
    ],
    "report": {
      "before": {"shape": [2, 2], "nulls": {"col1": 0, "col2": 1}},
      "after": {"shape": [2, 2], "nulls": {"col1": 0, "col2": 0}},
      "operations": [
        {"type": "fillna", "status": "success"}
      ]
    }
  }
}
```

---

#### `POST /api/analytics/report`
Genera reporte con agregaciones.

**Request**:
```json
{
  "dataframe": [
    {"categoria": "A", "ventas": 100},
    {"categoria": "A", "ventas": 150},
    {"categoria": "B", "ventas": 200}
  ],
  "config": {
    "groupby": ["categoria"],
    "aggregations": {
      "ventas": ["sum", "mean"]
    }
  }
}
```

**Response**:
```json
{
  "success": true,
  "data": [
    {"categoria": "A", "ventas_sum": 250, "ventas_mean": 125},
    {"categoria": "B", "ventas_sum": 200, "ventas_mean": 200}
  ]
}
```

---

#### `GET /api/analytics/operations`
Lista operaciones disponibles para transformaciones.

**Response**:
```json
{
  "success": true,
  "data": [
    {
      "type": "fillna",
      "description": "Fill missing values",
      "params": ["value", "method"]
    },
    {
      "type": "dropna",
      "description": "Drop missing values",
      "params": ["axis", "how"]
    }
  ]
}
```

---

## Configuración y Ejecución

### 1. Instalar Dependencias

```bash
cd backend
pip install -r requirements.txt
```

**Dependencias nuevas agregadas**:
- `flask-jwt-extended`: JWT authentication (para Fase 6)
- `flask-marshmallow`: Serialización/validación
- `marshmallow-sqlalchemy`: Integración Marshmallow + SQLAlchemy
- `pymssql`: Soporte para SQL Server

---

### 2. Configurar Variables de Entorno

Copiar `.env.example` a `.env` y configurar:

```bash
cp ../.env.example ../.env
```

Asegurar que `DATABASE_URL` esté configurada:
```env
DATABASE_URL=postgresql://mining_user:mining_pass@db:5432/mining_analytics
```

---

### 3. Inicializar Base de Datos

```bash
# Opción 1: Usando Make
make db-init
make db-seed

# Opción 2: Usando Flask CLI (dentro de Docker)
docker-compose -f ../docker-compose.yml -f ../docker-compose.dev.yml exec backend flask init-db
docker-compose -f ../docker-compose.yml -f ../docker-compose.dev.yml exec backend flask seed-db
```

---

### 4. Ejecutar el Backend

**Opción A: Con Docker (Recomendado)**:
```bash
# Desde la raíz del proyecto
make dev-backend-docker
```

**Opción B: Local (requiere DB corriendo)**:
```bash
cd backend
flask run
```

El servidor estará disponible en `http://localhost:5000`

---

### 5. Verificar que Funciona

```bash
# Health check
curl http://localhost:5000/api/health

# DB health
curl http://localhost:5000/api/health/db

# Lista de datos
curl http://localhost:5000/api/process-data?page=1&per_page=5

# Dashboard KPIs
curl http://localhost:5000/api/kpis/dashboard?period=24h
```

---

## Testing

### Estructura de Tests

```
backend/tests/
├── conftest.py                  # Fixtures globales
├── test_database_factory.py     # Tests del factory pattern
├── test_models.py               # Tests de modelos
├── test_repositories.py         # Tests de repositorios
├── test_seed_scripts.py         # Tests de scripts
└── api/
    ├── test_health.py           # Tests endpoints health
    ├── test_process_data.py     # Tests endpoints process_data
    ├── test_kpis.py             # Tests endpoints KPIs
    └── test_analytics.py        # Tests endpoints analytics
```

---

### Ejecutar Tests

**Todos los tests**:
```bash
cd backend
make test
```

**Tests específicos**:
```bash
# Solo tests de API
PYTHONPATH=. pytest tests/api/ -v

# Un archivo específico
PYTHONPATH=. pytest tests/api/test_health.py -v

# Un test específico
PYTHONPATH=. pytest tests/api/test_health.py::test_health_check -v

# Con coverage
PYTHONPATH=. pytest --cov=app tests/
```

---

### Fixtures Disponibles (conftest.py)

```python
@pytest.fixture
def app():
    """Flask app configurada para testing"""
    # Usa config 'testing' con DB en memoria
    
@pytest.fixture
def client(app):
    """Test client para hacer requests HTTP"""
    
@pytest.fixture
def runner(app):
    """CLI runner para testear comandos Flask"""
```

**Uso en tests**:
```python
def test_my_endpoint(client, app):
    # client: para hacer requests
    response = client.get('/api/health')
    
    # app: para acceder al contexto
    with app.app_context():
        # Operaciones con DB
        pass
```

---

### Ejemplo de Test Completo

```python
def test_get_kpi_dashboard(client, app):
    """Test getting KPI dashboard data"""
    # 1. Setup: crear datos de prueba
    with app.app_context():
        from app.models.mining import MiningData
        from app.extensions import db
        from datetime import datetime
        
        data = MiningData(
            timestamp=datetime.utcnow(),
            recovery=85.5,
            ore_pulp_flow=100.0,
            ore_pulp_density=1.5
        )
        db.session.add(data)
        db.session.commit()
    
    # 2. Execute: hacer request
    response = client.get('/api/kpis/dashboard?period=24h')
    
    # 3. Assert: verificar respuesta
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['success'] is True
    assert 'recovery' in json_data['data']
    assert json_data['data']['recovery']['unit'] == '%'
```

---

## Solución de Problemas

### Error: "Module 'app' has no attribute 'create_app'"

**Causa**: PYTHONPATH no configurado.

**Solución**:
```bash
export PYTHONPATH=.
# o usar make test que lo configura automáticamente
```

---

### Error: "Target database is not up to date"

**Causa**: Migraciones de Alembic pendientes (si usas migrations).

**Solución**:
```bash
flask db upgrade
# o recrear BD
flask reset-db
```

---

### Error: "No such table: mining_data"

**Causa**: Base de datos no inicializada.

**Solución**:
```bash
flask init-db
flask seed-db
```

---

### Tests Fallan: "Address already in use"

**Causa**: Puerto 5000 ocupado.

**Solución**:
```bash
# Matar proceso
lsof -ti:5000 | xargs kill -9

# O cambiar puerto en config
export FLASK_RUN_PORT=5001
```

---

### Error 500 en Endpoints

**Debug**:
1. Revisar logs en terminal
2. Activar modo debug: `FLASK_DEBUG=1`
3. Verificar que DB tenga datos: `flask shell`
   ```python
   from app.models.mining import MiningData
   MiningData.query.count()
   ```

---

## Próximos Pasos

Con la API REST completa, puedes:

1. **Fase 3**: Construir el frontend React que consuma estos endpoints
2. **Fase 4**: Integrar Dash para dashboards visuales
3. **Fase 6**: Añadir autenticación JWT a los endpoints protegidos

---

## Recursos Adicionales

- **Flask Blueprints**: https://flask.palletsprojects.com/en/2.3.x/blueprints/
- **Marshmallow**: https://marshmallow.readthedocs.io/
- **Pytest**: https://docs.pytest.org/
- **SQLAlchemy**: https://docs.sqlalchemy.org/

---

**Última actualización**: Fase 2.1 completada - 2024-01-15
