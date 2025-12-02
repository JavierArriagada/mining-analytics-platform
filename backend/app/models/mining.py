from app.extensions import db
from datetime import datetime

class MiningData(db.Model):
    __tablename__ = 'mining_data'

    id = db.Column(db.Integer, primary_key=True)
    timestamp = db.Column(db.DateTime, index=True, nullable=False)
    
    # Feed
    iron_feed = db.Column(db.Float)
    silica_feed = db.Column(db.Float)
    
    # Reagents & Pulp
    starch_flow = db.Column(db.Float)
    amina_flow = db.Column(db.Float)
    ore_pulp_flow = db.Column(db.Float)
    ore_pulp_ph = db.Column(db.Float)
    ore_pulp_density = db.Column(db.Float)
    
    # Flotation Columns (1-7) - Simplified for this demo, or could be separate table
    # Storing key metrics for columns
    flotation_column_01_air_flow = db.Column(db.Float)
    flotation_column_01_level = db.Column(db.Float)
    flotation_column_02_air_flow = db.Column(db.Float)
    flotation_column_02_level = db.Column(db.Float)
    flotation_column_03_air_flow = db.Column(db.Float)
    flotation_column_03_level = db.Column(db.Float)
    flotation_column_04_air_flow = db.Column(db.Float)
    flotation_column_04_level = db.Column(db.Float)
    flotation_column_05_air_flow = db.Column(db.Float)
    flotation_column_05_level = db.Column(db.Float)
    flotation_column_06_air_flow = db.Column(db.Float)
    flotation_column_06_level = db.Column(db.Float)
    flotation_column_07_air_flow = db.Column(db.Float)
    flotation_column_07_level = db.Column(db.Float)
    
    # Output / Concentrate
    iron_concentrate = db.Column(db.Float)
    silica_concentrate = db.Column(db.Float)
    
    # Calculated KPIs (Optional, can be computed on fly)
    recovery = db.Column(db.Float) # Example KPI

    def to_dict(self):
        return {
            'id': self.id,
            'timestamp': self.timestamp.isoformat(),
            'iron_feed': self.iron_feed,
            'iron_concentrate': self.iron_concentrate,
            'silica_concentrate': self.silica_concentrate,
            'recovery': self.recovery
        }
