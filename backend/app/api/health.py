"""Health check endpoints"""
from flask import Blueprint, jsonify
from app.database.factory import DatabaseFactory
from datetime import datetime
import uuid

bp = Blueprint('health', __name__, url_prefix='/api/health')

@bp.route('', methods=['GET'])
def health_check():
    """Basic health check"""
    return jsonify({
        'success': True,
        'data': {
            'status': 'ok',
            'service': 'mining-analytics-api',
            'version': '1.0.0'
        },
        'meta': {
            'timestamp': datetime.utcnow().isoformat(),
            'request_id': str(uuid.uuid4())
        }
    })

@bp.route('/db', methods=['GET'])
def db_health_check():
    """Database health check"""
    try:
        from flask import current_app
        adapter = DatabaseFactory.create_adapter(current_app.config.get('DATABASE_TYPE'))
        db_status = adapter.health_check()
        conn_info = adapter.get_connection_info()
        
        return jsonify({
            'success': True,
            'data': {
                'status': 'connected' if db_status else 'disconnected',
                'db_type': conn_info.get('type')
            },
            'meta': {
                'timestamp': datetime.utcnow().isoformat(),
                'request_id': str(uuid.uuid4())
            }
        })
    except Exception as e:
        return jsonify({
            'success': False,
            'error': {
                'code': 'DB_ERROR',
                'message': str(e)
            }
        }), 500
