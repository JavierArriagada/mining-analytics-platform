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
        import os

        # Get DATABASE_TYPE from config
        db_type_from_config = current_app.config.get('DATABASE_TYPE')
        db_type_from_env = os.environ.get('DATABASE_TYPE')
        db_url_from_config = current_app.config.get('DATABASE_URL')
        db_url_from_env = os.environ.get('DATABASE_URL')

        adapter = DatabaseFactory.create_adapter(db_type_from_config)
        db_status = adapter.health_check()
        conn_info = adapter.get_connection_info()

        return jsonify({
            'success': True,
            'data': {
                'status': 'connected' if db_status else 'disconnected',
                'db_type': conn_info.get('type'),
                'db_url': conn_info.get('url', '').split('@')[-1] if conn_info.get('url') else None,  # Hide credentials
                'debug_info': {
                    'DATABASE_TYPE_from_config': db_type_from_config,
                    'DATABASE_TYPE_from_env': db_type_from_env,
                    'DATABASE_URL_from_config': db_url_from_config.split('@')[-1] if db_url_from_config else None,
                    'DATABASE_URL_from_env': db_url_from_env.split('@')[-1] if db_url_from_env else None
                }
            },
            'meta': {
                'timestamp': datetime.utcnow().isoformat(),
                'request_id': str(uuid.uuid4())
            }
        })
    except Exception as e:
        import traceback
        return jsonify({
            'success': False,
            'error': {
                'code': 'DB_ERROR',
                'message': str(e),
                'traceback': traceback.format_exc()
            }
        }), 500
