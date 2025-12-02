"""KPI endpoints"""
from flask import Blueprint, jsonify, request
from app.services.kpi_service import KPIService
from app.api.schemas.kpis import KPIDashboardSchema, KPITrendPointSchema
from app.utils.pagination import parse_date_filters
from app.utils.errors import ValidationError
from datetime import datetime, timedelta
import uuid

bp = Blueprint('kpis', __name__, url_prefix='/api/kpis')

service = KPIService()
dashboard_schema = KPIDashboardSchema()
trend_schema = KPITrendPointSchema(many=True)

@bp.route('/dashboard', methods=['GET'])
def get_dashboard():
    """Get all KPIs for dashboard"""
    period = request.args.get('period', '24h')
    
    data = service.get_kpi_dashboard_data(period)
    
    return jsonify({
        'success': True,
        'data': dashboard_schema.dump(data),
        'meta': {
            'timestamp': datetime.utcnow().isoformat(),
            'request_id': str(uuid.uuid4())
        }
    })

@bp.route('/recovery', methods=['GET'])
def get_recovery():
    """Get recovery KPI"""
    start_date, end_date = parse_date_filters()
    
    if not start_date or not end_date:
        # Default to last 24h
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(hours=24)
    
    value = service.calculate_recovery(start_date, end_date)
    
    return jsonify({
        'success': True,
        'data': {
            'value': value,
            'unit': '%',
            'period': {'start': start_date.isoformat(), 'end': end_date.isoformat()}
        },
        'meta': {
            'timestamp': datetime.utcnow().isoformat(),
            'request_id': str(uuid.uuid4())
        }
    })

@bp.route('/availability', methods=['GET'])
def get_availability():
    """Get availability KPI"""
    start_date, end_date = parse_date_filters()
    
    if not start_date or not end_date:
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(hours=24)
    
    value = service.calculate_availability(start_date, end_date)
    
    return jsonify({
        'success': True,
        'data': {
            'value': value,
            'unit': '%',
            'period': {'start': start_date.isoformat(), 'end': end_date.isoformat()}
        },
        'meta': {
            'timestamp': datetime.utcnow().isoformat(),
            'request_id': str(uuid.uuid4())
        }
    })

@bp.route('/energy', methods=['GET'])
def get_energy():
    """Get energy consumption KPI"""
    start_date, end_date = parse_date_filters()
    
    if not start_date or not end_date:
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(hours=24)
    
    value = service.calculate_energy_consumption(start_date, end_date)
    
    return jsonify({
        'success': True,
        'data': {
            'value': value,
            'unit': 'kWh',
            'period': {'start': start_date.isoformat(), 'end': end_date.isoformat()}
        },
        'meta': {
            'timestamp': datetime.utcnow().isoformat(),
            'request_id': str(uuid.uuid4())
        }
    })

@bp.route('/tph', methods=['GET'])
def get_tph():
    """Get TPH KPI"""
    start_date, end_date = parse_date_filters()
    
    if not start_date or not end_date:
        end_date = datetime.utcnow()
        start_date = end_date - timedelta(hours=24)
    
    value = service.calculate_tph(start_date, end_date)
    
    return jsonify({
        'success': True,
        'data': {
            'value': value,
            'unit': 't/h',
            'period': {'start': start_date.isoformat(), 'end': end_date.isoformat()}
        },
        'meta': {
            'timestamp': datetime.utcnow().isoformat(),
            'request_id': str(uuid.uuid4())
        }
    })

@bp.route('/trends/<kpi_type>', methods=['GET'])
def get_trends(kpi_type):
    """Get KPI trends over time"""
    days = request.args.get('days', 30, type=int)
    days = min(days, 90)  # Cap at 90 days
    
    trends = service.get_kpi_trends(kpi_type, days)
    
    return jsonify({
        'success': True,
        'data': trend_schema.dump(trends),
        'meta': {
            'timestamp': datetime.utcnow().isoformat(),
            'request_id': str(uuid.uuid4())
        }
    })
