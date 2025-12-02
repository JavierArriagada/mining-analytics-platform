"""Analytics endpoints for Pandas demo"""
from flask import Blueprint, jsonify, request
from app.services.pandas_analytics_service import PandasAnalyticsService
from app.api.schemas.analytics import AnalyticsExploreSchema
from app.utils.errors import ValidationError
from datetime import datetime
import uuid
import pandas as pd

bp = Blueprint('analytics', __name__, url_prefix='/api/analytics')

service = PandasAnalyticsService()
explore_schema = AnalyticsExploreSchema()

@bp.route('/explore', methods=['POST'])
def explore_csv():
    """Upload CSV and perform exploratory analysis"""
    if 'file' not in request.files:
        raise ValidationError('No file provided')
    
    file = request.files['file']
    
    if file.filename == '':
        raise ValidationError('No file selected')
    
    if not file.filename.endswith('.csv'):
        raise ValidationError('Only CSV files are supported')
    
    result = service.analyze_uploaded_csv(file)
    
    return jsonify({
        'success': result.get('success', False),
        'data': result,
        'meta': {
            'timestamp': datetime.utcnow().isoformat(),
            'request_id': str(uuid.uuid4())
        }
    })

@bp.route('/transform', methods=['POST'])
def transform_data():
    """Apply transformation pipeline to DataFrame"""
    try:
        data = request.get_json()
        
        if not data or 'dataframe' not in data or 'operations' not in data:
            raise ValidationError('dataframe and operations are required')
        
        # Convert dict to DataFrame
        df = pd.DataFrame(data['dataframe'])
        operations = data['operations']
        
        df_result, report = service.transform_dataframe(df, operations)
        
        return jsonify({
            'success': True,
            'data': {
                'transformed': df_result.head(100).to_dict('records'),
                'report': report
            },
            'meta': {
                'timestamp': datetime.utcnow().isoformat(),
                'request_id': str(uuid.uuid4())
            }
        })
    except Exception as e:
        raise ValidationError(str(e))

@bp.route('/report', methods=['POST'])
def generate_report():
    """Generate aggregated report"""
    try:
        data = request.get_json()
        
        if not data or 'dataframe' not in data or 'config' not in data:
            raise ValidationError('dataframe and config are required')
        
        df = pd.DataFrame(data['dataframe'])
        config = data['config']
        
        result = service.generate_report(df, config)
        
        return jsonify({
            'success': result.get('success', False),
            'data': result,
            'meta': {
                'timestamp': datetime.utcnow().isoformat(),
                'request_id': str(uuid.uuid4())
            }
        })
    except Exception as e:
        raise ValidationError(str(e))

@bp.route('/operations', methods=['GET'])
def get_operations():
    """Get list of available operations"""
    operations = [
        {'type': 'fillna', 'description': 'Fill missing values', 'params': ['value', 'method']},
        {'type': 'dropna', 'description': 'Drop missing values', 'params': ['axis', 'how']},
        {'type': 'drop_duplicates', 'description': 'Remove duplicate rows', 'params': ['subset']},
        {'type': 'filter', 'description': 'Filter rows', 'params': ['column', 'operator', 'value']}
    ]
    
    return jsonify({
        'success': True,
        'data': operations,
        'meta': {
            'timestamp': datetime.utcnow().isoformat(),
            'request_id': str(uuid.uuid4())
        }
    })
