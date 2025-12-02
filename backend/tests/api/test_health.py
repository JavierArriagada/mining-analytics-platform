"""Tests for health check endpoints"""

def test_health_check(client):
    """Test basic health check"""
    response = client.get('/api/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data['success'] is True
    assert 'status' in data['data']
    assert data['data']['status'] == 'ok'

def test_db_health_check(client):
    """Test database health check"""
    response = client.get('/api/health/db')
    assert response.status_code == 200
    data = response.get_json()
    assert data['success'] is True
    assert 'status' in data['data']
