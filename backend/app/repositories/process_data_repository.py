from .base import BaseRepository
from app.models.mining import MiningData
from sqlalchemy import func

class ProcessDataRepository(BaseRepository):
    def __init__(self):
        super().__init__(MiningData)

    def get_by_date_range(self, start_date, end_date):
        return self.model.query.filter(
            self.model.timestamp >= start_date,
            self.model.timestamp <= end_date
        ).all()

    def get_latest(self):
        return self.model.query.order_by(self.model.timestamp.desc()).first()
    
    def get_aggregates(self, start_date, end_date):
        # Example aggregate query
        return self.model.query.with_entities(
            func.avg(self.model.recovery).label('avg_recovery'),
            func.avg(self.model.iron_concentrate).label('avg_iron_concentrate')
        ).filter(
            self.model.timestamp >= start_date,
            self.model.timestamp <= end_date
        ).first()
