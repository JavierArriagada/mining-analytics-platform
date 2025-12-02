from app.extensions import db

class MiningData(db.Model):
    __tablename__ = 'mining_data'

    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, nullable=False, index=True)
    
    # KPIs
    recovery_rate = db.Column(db.Float)  # % Recuperación
    tph = db.Column(db.Float)            # Toneladas por hora
    availability = db.Column(db.Float)   # % Disponibilidad
    energy_consumption = db.Column(db.Float) # kWh
    
    # Raw data columns (flexible for the Kaggle dataset)
    silica_feed = db.Column(db.Float)
    iron_feed = db.Column(db.Float)
    silica_concentrate = db.Column(db.Float)
    iron_concentrate = db.Column(db.Float)

    def __repr__(self):
        return f'<MiningData {self.timestamp}>'
