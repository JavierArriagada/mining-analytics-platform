"""Process data endpoints"""
from flask import Blueprint, jsonify, request
from app.services.process_data_service import ProcessDataService
from app.repositories.process_data_repository import ProcessDataRepository
from app.api.schemas.process_data import MiningDataSchema, MiningDataListSchema
from app.utils.pagination import paginate_query, parse_date_filters
from app.utils.errors import NotFoundError, ValidationError
from datetime import datetime
import uuid

bp = Blueprint('process_data', __name__, url_prefix='/api/process-data')

service = ProcessDataService()
repo = ProcessDataRepository()
schema = MiningDataSchema()
list_schema = MiningDataListSchema(many=True)

@bp.route('', methods=['GET'])
def get_process_data():
    """Get paginated list of process data with optional date filters"""
    try:
        query = repo.model.query.order_by(repo.model.timestamp.desc())
        
        # Apply date filters
        start_date, end_date = parse_date_filters()
        if start_date:
            query = query.filter(repo.model.timestamp >= start_date)
        if end_date:
            query = query.filter(repo.model.timestamp <= end_date)
        
        # Paginate
        items, pagination_meta = paginate_query(query)
        
        return jsonify({
            'success': True,
            'data': list_schema.dump(items),
            'pagination': pagination_meta,
            'meta': {
                'timestamp': datetime.utcnow().isoformat(),
                'request_id': str(uuid.uuid4())
            }
        })
    except Exception as e:
        raise ValidationError(str(e))

@bp.route('/<int:id>', methods=['GET'])
def get_process_data_by_id(id):
    """Get single process data record by ID"""
    item = repo.get_by_id(id)
    
    if not item:
        raise NotFoundError(f'Process data with id {id} not found')
    
    return jsonify({
        'success': True,
        'data': schema.dump(item),
        'meta': {
            'timestamp': datetime.utcnow().isoformat(),
            'request_id': str(uuid.uuid4())
        }
    })

@bp.route('/latest', methods=['GET'])
def get_latest():
    """Get latest N readings"""
    limit = request.args.get('limit', 100, type=int)
    limit = min(limit, 1000)  # Cap at 1000
    
    data = service.get_latest_readings(limit=limit)
    
    return jsonify({
        'success': True,
        'data': data,
        'meta': {
            'timestamp': datetime.utcnow().isoformat(),
            'request_id': str(uuid.uuid4())
        }
    })

@bp.route('/time-series', methods=['GET'])
def get_time_series():
    """Get time series data for charts"""
    start_date, end_date = parse_date_filters()
    
    if not start_date or not end_date:
        raise ValidationError('start_date and end_date are required')
    
    columns = request.args.get('columns', '').split(',') if request.args.get('columns') else None
    
    df = service.get_time_series(start_date, end_date, columns)
    
    return jsonify({
        'success': True,
        'data': df.to_dict('records') if not df.empty else [],
        'meta': {
            'timestamp': datetime.utcnow().isoformat(),
            'request_id': str(uuid.uuid4())
        }
    })

@bp.route('/statistics', methods=['GET'])
def get_statistics():
    """Get statistics for a column"""
    column = request.args.get('column')
    
    if not column:
        raise ValidationError('column parameter is required')
    
    stats = service.get_statistics(column)
    
    return jsonify({
        'success': True,
        'data': stats,
        'meta': {
            'timestamp': datetime.utcnow().isoformat(),
            'request_id': str(uuid.uuid4())
        }
    })
