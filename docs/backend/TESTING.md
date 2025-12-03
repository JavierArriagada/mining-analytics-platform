# Backend Tests - README

## Estructura de Tests

```
tests/
├── conftest.py              # Fixtures compartidas (app, client, runner)
├── test_database_factory.py # Tests del Database Factory Pattern
├── test_models.py           # Tests de modelos SQLAlchemy
├── test_repositories.py     # Tests de repositorios
├── test_seed_scripts.py     # Tests de scripts de datos
└── api/                     # Tests de endpoints API
    ├── __init__.py
    ├── test_health.py
    ├── test_process_data.py
    ├── test_kpis.py
    └── test_analytics.py
```

## Ejecutar Tests

### Todos los tests
```bash
cd backend
make test
```

### Tests específicos por módulo
```bash
# Solo tests de API
PYTHONPATH=. pytest tests/api/ -v

# Solo tests de modelos
PYTHONPATH=. pytest tests/test_models.py -v

# Solo tests de factory
PYTHONPATH=. pytest tests/test_database_factory.py -v
```

### Test individual
```bash
PYTHONPATH=. pytest tests/api/test_health.py::test_health_check -v
```

### Con coverage
```bash
PYTHONPATH=. pytest --cov=app --cov-report=html tests/
# Abrir htmlcov/index.html en el navegador
```

### Con output detallado
```bash
PYTHONPATH=. pytest -vv -s tests/
```

## Fixtures Disponibles

### `app` (conftest.py)
Flask application configurada para testing con base de datos en memoria.

**Uso**:
```python
def test_something(app):
    with app.app_context():
        # Operaciones que requieren contexto de app
        pass
```

### `client` (conftest.py)
Test client para hacer requests HTTP a la API.

**Uso**:
```python
def test_endpoint(client):
    response = client.get('/api/health')
    assert response.status_code == 200
```

### `runner` (conftest.py)
CLI runner para testear comandos Flask.

**Uso**:
```python
def test_cli_command(runner):
    result = runner.invoke(args=['init-db'])
    assert result.exit_code == 0
```

## Estructura de un Test

```python
from app.models.mining import MiningData
from app.extensions import db
from datetime import datetime

def test_example(client, app):
    # 1. ARRANGE: Preparar datos
    with app.app_context():
        data = MiningData(
            timestamp=datetime.utcnow(),
            iron_feed=50.0,
            recovery=80.0
        )
        db.session.add(data)
        db.session.commit()
        data_id = data.id
    
    # 2. ACT: Ejecutar acción
    response = client.get(f'/api/process-data/{data_id}')
    
    # 3. ASSERT: Verificar resultado
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['success'] is True
    assert json_data['data']['id'] == data_id
```

## Tips para Escribir Tests

### 1. Usar DB en memoria (ya configurado)
El fixture `app` usa `sqlite:///:memory:` para tests rápidos y aislados.

### 2. Limpiar entre tests
`conftest.py` ya hace `db.drop_all()` al final de cada test.

### 3. Factories para crear datos (futuro)
Considerar usar `factory_boy` para crear datos de prueba más fácilmente:
```python
# factory.py (ejemplo futuro)
class MiningDataFactory(factory.Factory):
    class Meta:
        model = MiningData
    
    timestamp = factory.Faker('date_time')
    iron_feed = factory.Faker('pyfloat', min_value=40, max_value=60)
    recovery = factory.Faker('pyfloat', min_value=70, max_value=90)
```

### 4. Mocking para servicios externos
Si tienes servicios externos, usar `unittest.mock`:
```python
from unittest.mock import patch

@patch('app.services.external_api.call')
def test_with_mock(mock_call, client):
    mock_call.return_value = {'data': 'mocked'}
    response = client.get('/api/endpoint')
    assert response.status_code == 200
```

## Troubleshooting

### Error: "No module named 'app'"
**Solución**: Asegurar que PYTHONPATH esté configurado:
```bash
export PYTHONPATH=.
pytest tests/
```

### Error: "Target database is not up to date"
**Solución**: El test usa BD en memoria, no debería pasar. Si pasa:
```python
# En conftest.py ya está:
db.create_all()  # Crea tablas en memoria
```

### Tests muy lentos
**Solución**: Verificar que estás usando BD en memoria y no SQLite en disco:
```python
# En Config.testing debe estar:
SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
```

### AssertionError en fechas
**Solución**: Usar comparaciones flexibles para timestamps:
```python
from datetime import datetime, timedelta

# Mal
assert data['timestamp'] == datetime.utcnow().isoformat()

# Bien
timestamp = datetime.fromisoformat(data['timestamp'])
assert abs((timestamp - datetime.utcnow()).total_seconds()) < 5
```

## Añadir Nuevos Tests

### 1. Para un nuevo endpoint
Crear archivo en `tests/api/test_<blueprint_name>.py`:
```python
def test_new_endpoint(client, app):
    response = client.get('/api/new-endpoint')
    assert response.status_code == 200
```

### 2. Para un nuevo servicio
Crear archivo `tests/test_<service_name>.py`:
```python
from app.services.new_service import NewService

def test_new_service_method(app):
    with app.app_context():
        service = NewService()
        result = service.some_method()
        assert result is not None
```

### 3. Para un nuevo modelo
Añadir en `tests/test_models.py`:
```python
def test_new_model(app):
    with app.app_context():
        obj = NewModel(field='value')
        db.session.add(obj)
        db.session.commit()
        assert obj.id is not None
```

## Coverage Goals

- **Servicios**: > 80%
- **API Endpoints**: > 90%
- **Modelos**: > 70%
- **Utilidades**: > 85%

Verificar coverage:
```bash
PYTHONPATH=. pytest --cov=app --cov-report=term-missing tests/
```
