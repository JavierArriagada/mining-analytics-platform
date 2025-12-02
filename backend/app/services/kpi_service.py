from app.repositories.process_data_repository import ProcessDataRepository
from app.repositories.kpi_repository import KPIRepository
from datetime import datetime, timedelta
import pandas as pd

class KPIService:
    def __init__(self):
        self.data_repo = ProcessDataRepository()
        self.kpi_repo = KPIRepository()

    def calculate_recovery(self, start: datetime, end: datetime) -> float:
        """Calculate average recovery percentage"""
        data = self.data_repo.get_by_date_range(start, end)
        
        if not data:
            return 0.0
        
        df = pd.DataFrame([d.to_dict() for d in data])
        return float(df['recovery'].mean()) if 'recovery' in df.columns else 0.0

    def calculate_availability(self, start: datetime, end: datetime) -> float:
        """Calculate equipment availability (placeholder calculation)"""
        # In real scenario, would calculate uptime vs total time
        # For now, return a mock value based on data completeness
        data = self.data_repo.get_by_date_range(start, end)
        
        if not data:
            return 0.0
        
        # Simple calculation: % of expected readings
        expected_readings = (end - start).total_seconds() / 3600  # Hourly readings
        actual_readings = len(data)
        
        return min((actual_readings / expected_readings) * 100, 100.0) if expected_readings > 0 else 0.0

    def calculate_energy_consumption(self, start: datetime, end: datetime) -> float:
        """Calculate total energy consumption (placeholder)"""
        # In real scenario, would sum energy columns
        # For mock, return a calculated value
        data = self.data_repo.get_by_date_range(start, end)
        
        if not data:
            return 0.0
        
        # Placeholder: return count * average factor
        return len(data) * 150.5

    def calculate_tph(self, start: datetime, end: datetime) -> float:
        """Calculate average TPH (Tons Per Hour)"""
        data = self.data_repo.get_by_date_range(start, end)
        
        if not data:
            return 0.0
        
        df = pd.DataFrame([d.to_dict() for d in data])
        
        # Calculate TPH from ore_pulp_flow and density
        if 'ore_pulp_flow' in df.columns and 'ore_pulp_density' in df.columns:
            df['tph'] = df['ore_pulp_flow'] * df['ore_pulp_density'] / 1000  # Convert to tons
            return float(df['tph'].mean())
        
        return 0.0

    def get_kpi_dashboard_data(self, period: str = '24h') -> dict:
        """Get all KPI data for dashboard"""
        if period == '24h':
            start = datetime.utcnow() - timedelta(hours=24)
        elif period == '7d':
            start = datetime.utcnow() - timedelta(days=7)
        elif period == '30d':
            start = datetime.utcnow() - timedelta(days=30)
        else:
            start = datetime.utcnow() - timedelta(hours=24)
        
        end = datetime.utcnow()
        
        return {
            'recovery': {
                'value': self.calculate_recovery(start, end),
                'unit': '%',
                'period': period
            },
            'availability': {
                'value': self.calculate_availability(start, end),
                'unit': '%',
                'period': period
            },
            'energy_consumption': {
                'value': self.calculate_energy_consumption(start, end),
                'unit': 'kWh',
                'period': period
            },
            'tph': {
                'value': self.calculate_tph(start, end),
                'unit': 't/h',
                'period': period
            }
        }

    def get_kpi_trends(self, kpi_type: str, days: int = 30) -> list:
        """Get KPI trends over time"""
        end = datetime.utcnow()
        start = end - timedelta(days=days)
        
        # Get data and calculate KPI for each day
        trends = []
        
        for i in range(days):
            day_start = start + timedelta(days=i)
            day_end = day_start + timedelta(days=1)
            
            if kpi_type == 'recovery':
                value = self.calculate_recovery(day_start, day_end)
            elif kpi_type == 'availability':
                value = self.calculate_availability(day_start, day_end)
            elif kpi_type == 'energy':
                value = self.calculate_energy_consumption(day_start, day_end)
            elif kpi_type == 'tph':
                value = self.calculate_tph(day_start, day_end)
            else:
                value = 0.0
            
            trends.append({
                'date': day_start.isoformat(),
                'value': value
            })
        
        return trends
