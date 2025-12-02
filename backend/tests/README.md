# Documentación de Tests - Backend

## Resumen

El directorio `tests/` contiene los tests unitarios para el backend de la plataforma Mining Analytics. Estos tests verifican el correcto funcionamiento de los componentes core: modelos, repositorios, factory de base de datos y scripts de datos.

## Estructura de Archivos

```
backend/tests/
├── conftest.py                  # Configuración de fixtures de Pytest
├── test_database_factory.py     # Tests del patrón Factory de BD
├── test_models.py               # Tests de modelos SQLAlchemy
├── test_repositories.py         # Tests de repositorios de datos
└── test_seed_scripts.py         # Tests de lógica de seeding
```

## Archivos y Su Propósito

### `conftest.py`
**Propósito**: Define fixtures compartidas para todos los tests usando Pytest.

**Fixtures disponibles**:
- `app`: Crea una instancia de la aplicación Flask en modo testing con base de datos en memoria (SQLite)
- `client`: Proporciona un cliente de prueba para hacer requests HTTP
- `runner`: Proporciona un CLI runner para probar comandos Flask

**Por qué es importante**: 
- Evita código duplicado entre tests
- Garantiza que cada test tenga un entorno limpio (base de datos fresca)
- Usa `sqlite:///:memory:` para tests rápidos sin persistencia

---

### `test_database_factory.py`
**Propósito**: Verifica que el **patrón Factory** de base de datos funcione correctamente.

**Tests incluidos**:
1. `test_create_sqlite_adapter()`: Verifica que el factory crea correctamente un adaptador SQLite
2. `test_create_postgres_adapter()`: Verifica la creación del adaptador PostgreSQL
3. `test_create_mssql_adapter()`: Verifica la creación del adaptador MSSQL
4. `test_invalid_adapter_type()`: Verifica que el factory lance error con tipos inválidos

**Por qué es importante**: 
- Garantiza que el sistema pueda cambiar entre diferentes bases de datos (SQLite, PostgreSQL, MSSQL) solo cambiando variables de entorno
- Valida que el patrón Factory está correctamente implementado

---

### `test_models.py`
**Propósito**: Verifica que los **modelos SQLAlchemy** funcionen correctamente.

**Tests incluidos**:
1. `test_user_password_hashing()`: 
   - Verifica que las contraseñas se hashen correctamente
   - Verifica que `check_password()` funcione (compara hash vs texto plano)
   - Ejemplo: `user.set_password('cat')` → `user.check_password('cat')` retorna True

2. `test_mining_data_creation()`:
   - Verifica que el modelo `MiningData` almacene correctamente datos de flotación
   - Valida que campos como `timestamp`, `iron_feed`, `recovery` se persistan

**Por qué es importante**: 
- La seguridad de contraseñas es crítica (nunca se almacenan en texto plano)
- Los datos de minería son el core del sistema, deben almacenarse correctamente

---

### `test_repositories.py`
**Propósito**: Verifica que los **repositorios** (capa de acceso a datos) funcionen correctamente.

**Tests incluidos**:
1. `test_user_repository()`:
   - Verifica que se puedan crear usuarios con el método `create_user()`
   - Verifica que se puedan buscar usuarios por username con `get_by_username()`

2. `test_process_data_repository()`:
   - Verifica `get_latest()`: Obtiene el registro más reciente
   - Verifica `get_by_date_range()`: Filtra registros por rango de fechas
   - Importante para los dashboards que muestran KPIs por períodos

**Por qué es importante**: 
- Los repositorios son la capa que usa la API para acceder a datos
- Si los repositorios fallan, toda la API falla

---

### `test_seed_scripts.py`
**Propósito**: Verifica que la lógica de **seeding** de la base de datos funcione.

**Tests incluidos**:
1. `test_user_creation_logic()`:
   - Simula lo que hace `seed_database.py`
   - Verifica que se puedan crear usuarios con roles (admin/user)

**Por qué es importante**: 
- El script de seeding carga datos iniciales (usuarios + datos de Kaggle)
- Si falla, el sistema no tendrá datos de prueba

---

## Cómo Ejecutar los Tests

### Opción 1: Ejecutar todos los tests (Recomendado)

```bash
# Desde la raíz del proyecto
make test-backend
```

o directamente desde backend:

```bash
cd backend
PYTHONPATH=. pytest
```

### Opción 2: Ejecutar un archivo específico

```bash
cd backend
PYTHONPATH=. pytest tests/test_models.py
```

### Opción 3: Ejecutar un test específico

```bash
cd backend
PYTHONPATH=. pytest tests/test_models.py::test_user_password_hashing
```

### Opción 4: Con verbose output

```bash
cd backend
PYTHONPATH=. pytest -v
```

### Opción 5: Con coverage (cobertura de código)

```bash
cd backend
PYTHONPATH=. pytest --cov=app --cov-report=html
```

Esto generará un reporte HTML en `htmlcov/index.html` mostrando qué líneas de código están cubiertas por tests.

---

## Interpretación de Resultados

### ✅ Output exitoso
```
======================== test session starts ========================
collected 9 items

tests/test_database_factory.py ....                          [ 44%]
tests/test_models.py ..                                      [ 66%]
tests/test_repositories.py ..                                [ 88%]
tests/test_seed_scripts.py .                                 [100%]

======================== 9 passed in 0.52s ========================
```

### ❌ Output con fallo
```
FAILED tests/test_models.py::test_user_password_hashing - AssertionError
```
Esto indica que el test falló. Debes revisar el código del modelo `User`.

---

## Prerrequisitos para Ejecutar Tests

1. **Entorno virtual activado**:
   ```bash
   # Si no tienes entorno virtual
   python -m venv venv
   source venv/bin/activate  # Linux/Mac
   venv\Scripts\activate     # Windows
   ```

2. **Dependencias instaladas**:
   ```bash
   pip install -r requirements.txt
   pip install -r requirements-dev.txt
   ```

3. **`PYTHONPATH` configurado**: Ya está en el Makefile, pero si ejecutas manualmente:
   ```bash
   PYTHONPATH=. pytest  # Linux/Mac
   $env:PYTHONPATH="."; pytest  # PowerShell Windows
   ```

---

## Buenas Prácticas

### ✅ Qué hacer:
- Ejecutar tests **antes de hacer commit** de código nuevo
- Agregar tests nuevos cuando crees repositorios o modelos nuevos
- Mantener cobertura de código arriba del 80%

### ❌ Qué NO hacer:
- **No** modificar `conftest.py` sin entender las fixtures (puede romper todos los tests)
- **No** usar base de datos de desarrollo en tests (usa `:memory:` siempre)
- **No** hacer tests que dependan del orden de ejecución

---

## Troubleshooting

### Error: `ModuleNotFoundError: No module named 'app'`
**Solución**: Asegúrate de ejecutar con `PYTHONPATH=.` o usar el Makefile.

### Error: `FAILED tests/test_repositories.py - sqlalchemy.exc.InvalidRequestError`
**Solución**: Probablemente la base de datos no se está limpiando entre tests. Verifica que `conftest.py` tenga `db.drop_all()` en el teardown.

### Tests muy lentos
**Solución**: Los tests usan SQLite en memoria, deben ser rápidos (<1s). Si son lentos, es probable que estés conectándote a una BD real en vez de `:memory:`.

---

## Próximos Pasos

Cuando implementes nuevas features:
- **Fase 3 (API REST)**: Agregar `test_api_endpoints.py`
- **Fase 6 (Auth JWT)**: Agregar `test_auth.py`
- **Fase 5 (Pandas)**: Agregar `test_pandas_service.py`

Recuerda: **Un código sin tests es un código que puede romperse en cualquier momento**.
