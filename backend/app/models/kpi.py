from app.extensions import db
from datetime import datetime
import json

class KPISnapshot(db.Model):
    __tablename__ = 'kpi_snapshots'

    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, default=datetime.utcnow, index=True)
    kpi_type = db.Column(db.String(50), nullable=False, index=True) # e.g., 'daily_recovery', 'hourly_tph'
    value = db.Column(db.Float, nullable=False)
    metadata_json = db.Column(db.Text, default='{}')

    def set_metadata(self, data):
        self.metadata_json = json.dumps(data)

    def get_metadata(self):
        return json.loads(self.metadata_json)

    def to_dict(self):
        return {
            'id': self.id,
            'timestamp': self.timestamp.isoformat(),
            'kpi_type': self.kpi_type,
            'value': self.value,
            'metadata': self.get_metadata()
        }
