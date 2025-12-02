# API Quick Reference - Mining Analytics Platform

Referencia rápida de endpoints disponibles. Ver `FASE_2.1_DOCUMENTACION.md` para detalles completos.

## Base URL
```
http://localhost:5000/api
```

## Health Check
```http
GET /api/health              # Estado del servicio
GET /api/health/db           # Estado de la base de datos
```

## Process Data
```http
GET  /api/process-data                      # Lista paginada
GET  /api/process-data/{id}                 # Detalle por ID
GET  /api/process-data/latest?limit=100     # Últimas N lecturas
GET  /api/process-data/time-series          # Serie temporal
GET  /api/process-data/statistics?column=X  # Estadísticas
```

**Filtros comunes**:
- `?page=1&per_page=20`
- `?start_date=2023-03-10T00:00:00&end_date=2023-03-11T00:00:00`

## KPIs
```http
GET /api/kpis/dashboard?period=24h      # Todos los KPIs
GET /api/kpis/recovery                  # KPI recuperación
GET /api/kpis/availability              # KPI disponibilidad
GET /api/kpis/energy                    # KPI energía
GET /api/kpis/tph                       # KPI toneladas/hora
GET /api/kpis/trends/{kpi_type}?days=30 # Tendencias
```

**Periods**: `24h`, `7d`, `30d`  
**KPI Types**: `recovery`, `availability`, `energy`, `tph`

## Analytics (Pandas Demo)
```http
POST /api/analytics/explore      # Analizar CSV cargado
POST /api/analytics/transform    # Aplicar transformaciones
POST /api/analytics/report       # Generar reporte agregado
GET  /api/analytics/operations   # Lista operaciones disponibles
```

## Ejemplos con curl

### Health Check
```bash
curl http://localhost:5000/api/health
```

### Lista de datos con filtros
```bash
curl "http://localhost:5000/api/process-data?page=1&per_page=5&start_date=2023-03-10T00:00:00"
```

### Dashboard de KPIs
```bash
curl "http://localhost:5000/api/kpis/dashboard?period=24h"
```

### Upload CSV para análisis
```bash
curl -X POST http://localhost:5000/api/analytics/explore \
  -F "file=@data.csv"
```

### Transformar datos
```bash
curl -X POST http://localhost:5000/api/analytics/transform \
  -H "Content-Type: application/json" \
  -d '{
    "dataframe": [{"col1": 1, "col2": null}],
    "operations": [{"type": "fillna", "params": {"value": 0}}]
  }'
```

## Formato de Respuesta

### Exitosa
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

### Con Paginación
```json
{
  "success": true,
  "data": [ ... ],
  "pagination": {
    "page": 1,
    "per_page": 20,
    "total": 1500,
    "pages": 75
  }
}
```

### Error
```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid date format"
  }
}
```

## Códigos de Error

- `NOT_FOUND` (404): Recurso no encontrado
- `VALIDATION_ERROR` (400): Error de validación
- `DATABASE_ERROR` (500): Error de base de datos
- `AUTHENTICATION_ERROR` (401): Error de autenticación (Fase 6)
