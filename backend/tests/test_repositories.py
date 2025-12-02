from app.repositories.user_repository import UserRepository
from app.repositories.process_data_repository import ProcessDataRepository
from app.models.mining import MiningData
from datetime import datetime, timedelta

def test_user_repository(app):
    repo = UserRepository()
    user = repo.create_user(username='repo_user', password='pass')
    
    fetched = repo.get_by_username('repo_user')
    assert fetched is not None
    assert fetched.id == user.id

def test_process_data_repository(app):
    repo = ProcessDataRepository()
    now = datetime.utcnow()
    
    # Create 2 records
    repo.create(timestamp=now, recovery=80.0)
    repo.create(timestamp=now - timedelta(hours=1), recovery=82.0)
    
    # Test get_latest
    latest = repo.get_latest()
    assert latest.recovery == 80.0
    
    # Test date range
    start = now - timedelta(minutes=30)
    end = now + timedelta(minutes=30)
    results = repo.get_by_date_range(start, end)
    assert len(results) == 1
    assert results[0].recovery == 80.0
