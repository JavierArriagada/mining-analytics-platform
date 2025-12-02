from app.models.user import User
from app.models.mining import MiningData
from datetime import datetime

def test_user_password_hashing(app):
    u = User(username='test')
    u.set_password('cat')
    assert u.check_password('cat')
    assert not u.check_password('dog')

def test_mining_data_creation(app):
    timestamp = datetime.utcnow()
    data = MiningData(timestamp=timestamp, iron_feed=50.5, recovery=80.0)
    assert data.timestamp == timestamp
    assert data.iron_feed == 50.5
    assert data.recovery == 80.0
