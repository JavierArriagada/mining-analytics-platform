from .base import BaseRepository
from app.models.kpi import KPISnapshot

class KPIRepository(BaseRepository):
    def __init__(self):
        super().__init__(KPISnapshot)

    def get_latest_by_type(self, kpi_type: str):
        return self.model.query.filter_by(kpi_type=kpi_type).order_by(self.model.timestamp.desc()).first()
