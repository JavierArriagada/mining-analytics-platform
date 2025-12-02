from app.repositories.process_data_repository import ProcessDataRepository
from datetime import datetime
import pandas as pd

class ProcessDataService:
    def __init__(self):
        self.repo = ProcessDataRepository()

    def get_time_series(self, start: datetime, end: datetime, columns: list = None) -> pd.DataFrame:
        """Get time series data as DataFrame"""
        data = self.repo.get_by_date_range(start, end)
        
        if not data:
            return pd.DataFrame()
        
        # Convert to DataFrame
        records = [d.to_dict() for d in data]
        df = pd.DataFrame(records)
        
        if columns:
            available_cols = [col for col in columns if col in df.columns]
            df = df[['timestamp'] + available_cols]
        
        return df

    def get_latest_readings(self, limit: int = 100) -> list:
        """Get latest N readings"""
        data = self.repo.model.query.order_by(
            self.repo.model.timestamp.desc()
        ).limit(limit).all()
        return [d.to_dict() for d in data]

    def get_statistics(self, column: str, period: str = 'all') -> dict:
        """Get statistics for a specific column"""
        # For simplicity, get all data (in production, would filter by period)
        data = self.repo.get_all()
        
        if not data:
            return {}
        
        df = pd.DataFrame([d.to_dict() for d in data])
        
        if column not in df.columns:
            return {}
        
        return {
            'column': column,
            'mean': float(df[column].mean()) if not df[column].isna().all() else None,
            'std': float(df[column].std()) if not df[column].isna().all() else None,
            'min': float(df[column].min()) if not df[column].isna().all() else None,
            'max': float(df[column].max()) if not df[column].isna().all() else None,
            'count': int(df[column].count())
        }

    def detect_anomalies(self, column: str, threshold: float = 3.0) -> list:
        """Detect anomalies using z-score method"""
        data = self.repo.get_all()
        
        if not data:
            return []
        
        df = pd.DataFrame([d.to_dict() for d in data])
        
        if column not in df.columns:
            return []
        
        # Calculate z-scores
        mean = df[column].mean()
        std = df[column].std()
        
        if std == 0:
            return []
        
        df['z_score'] = (df[column] - mean) / std
        
        # Find anomalies
        anomalies = df[abs(df['z_score']) > threshold]
        
        return anomalies.to_dict('records')
