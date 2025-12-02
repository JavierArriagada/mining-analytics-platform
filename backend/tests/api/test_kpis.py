"""Tests for KPI endpoints"""
from app.models.mining import MiningData
from app.extensions import db
from datetime import datetime, timedelta

def test_get_kpi_dashboard(client, app):
    """Test getting KPI dashboard data"""
    with app.app_context():
        # Create test data
        for i in range(10):
            data = MiningData(
                timestamp=datetime.utcnow() - timedelta(hours=i),
                iron_feed=50.0,
                recovery=80.0,
                ore_pulp_flow=100.0,
                ore_pulp_density=1.5
            )
            db.session.add(data)
        db.session.commit()
    
    response = client.get('/api/kpis/dashboard?period=24h')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['success'] is True
    assert 'recovery' in json_data['data']
    assert 'availability' in json_data['data']
    assert 'energy_consumption' in json_data['data']
    assert 'tph' in json_data['data']

def test_get_recovery_kpi(client, app):
    """Test getting recovery KPI"""
    with app.app_context():
        data = MiningData(timestamp=datetime.utcnow(), recovery=85.5)
        db.session.add(data)
        db.session.commit()
    
    response = client.get('/api/kpis/recovery')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['success'] is True
    assert 'value' in json_data['data']
    assert json_data['data']['unit'] == '%'

def test_get_kpi_trends(client, app):
    """Test getting KPI trends"""
    response = client.get('/api/kpis/trends/recovery?days=7')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['success'] is True
    assert isinstance(json_data['data'], list)
