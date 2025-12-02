"""Tests for analytics endpoints"""
import io

def test_get_operations(client):
    """Test getting available operations"""
    response = client.get('/api/analytics/operations')
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['success'] is True
    assert isinstance(json_data['data'], list)
    assert len(json_data['data']) > 0

def test_explore_csv(client):
    """Test CSV exploration"""
    # Create a mock CSV file
    csv_data = "col1,col2,col3\n1,2,3\n4,5,6\n7,8,9"
    file = (io.BytesIO(csv_data.encode()), 'test.csv')
    
    response = client.post(
        '/api/analytics/explore',
        data={'file': file},
        content_type='multipart/form-data'
    )
    
    assert response.status_code == 200
    json_data = response.get_json()
    assert json_data['success'] is True
    assert 'shape' in json_data['data']
    assert 'columns' in json_data['data']

def test_explore_csv_no_file(client):
    """Test CSV exploration without file"""
    response = client.post('/api/analytics/explore')
    assert response.status_code in [400, 500]  # Should error
