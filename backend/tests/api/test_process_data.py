"""Tests for process data endpoints"""
from app.models.mining import MiningData
from app.extensions import db
from datetime import datetime

def test_get_process_data_list(client, app):
    """Test getting paginated list of process data"""
    with app.app_context():
        # Create test data
        data = MiningData(timestamp=datetime.utcnow(), iron_feed=50.0, recovery=80.0)
        db.session.add(data)
        db.session.commit()
    
    response = client.get('/api/process-data')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['success'] is True
    assert 'data' in json_data
    assert 'pagination' in json_data

def test_get_process_data_by_id(client, app):
    """Test getting single process data by ID"""
    with app.app_context():
        data = MiningData(timestamp=datetime.utcnow(), iron_feed=50.0, recovery=80.0)
        db.session.add(data)
        db.session.commit()
        data_id = data.id
    
    response = client.get(f'/api/process-data/{data_id}')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['success'] is True
    assert json_data['data']['id'] == data_id

def test_get_latest(client, app):
    """Test getting latest readings"""
    with app.app_context():
        for i in range(5):
            data = MiningData(timestamp=datetime.utcnow(), iron_feed=50.0 + i, recovery=80.0)
            db.session.add(data)
        db.session.commit()
    
    response = client.get('/api/process-data/latest?limit=3')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['success'] is True
    assert len(json_data['data']) <= 3

def test_get_statistics(client, app):
    """Test getting statistics for a column"""
    with app.app_context():
        for i in range(5):
            data = MiningData(timestamp=datetime.utcnow(), iron_feed=50.0 + i, recovery=80.0)
            db.session.add(data)
        db.session.commit()
    
    response = client.get('/api/process-data/statistics?column=iron_feed')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['success'] is True
    assert 'mean' in json_data['data']
