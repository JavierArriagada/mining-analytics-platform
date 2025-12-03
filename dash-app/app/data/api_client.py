"""API Client for Backend Communication"""
import requests
from typing import Dict, List, Optional
from datetime import datetime, timedelta
import pandas as pd


class APIClient:
    """Client to interact with the Flask backend API"""
    
    def __init__(self, base_url: str):
        self.base_url = base_url.rstrip('/')
        self.session = requests.Session()
        self.session.headers.update({'Content-Type': 'application/json'})
    
    def _get(self, endpoint: str, params: Optional[Dict] = None) -> Dict:
        """Make GET request to API"""
        url = f"{self.base_url}{endpoint}"
        try:
            response = self.session.get(url, params=params, timeout=10)
            response.raise_for_status()
            return response.json()
        except requests.exceptions.RequestException as e:
            print(f"API Error: {e}")
            return {'success': False, 'data': None, 'error': str(e)}
    
    def get_kpi_dashboard(self, period: str = '24h') -> Dict:
        """Get KPI dashboard data"""
        return self._get('/kpis/dashboard', {'period': period})
    
    def get_kpi_trends(self, kpi_type: str, days: int = 30) -> Dict:
        """Get KPI trends over time"""
        return self._get(f'/kpis/trends/{kpi_type}', {'days': days})
    
    def get_process_data(self, page: int = 1, per_page: int = 100, 
                        start_date: Optional[str] = None,
                        end_date: Optional[str] = None) -> Dict:
        """Get process data with optional date filters"""
        params = {'page': page, 'per_page': per_page}
        if start_date:
            params['start_date'] = start_date
        if end_date:
            params['end_date'] = end_date
        return self._get('/process-data', params)
    
    def get_latest_readings(self, limit: int = 10) -> Dict:
        """Get latest process data readings"""
        return self._get('/process-data/latest', {'limit': limit})
    
    def get_time_series(self, start_date: str, end_date: str, 
                       columns: Optional[List[str]] = None) -> Dict:
        """Get time series data"""
        params = {'start_date': start_date, 'end_date': end_date}
        if columns:
            params['columns'] = ','.join(columns)
        return self._get('/process-data/time-series', params)
    
    def get_statistics(self, column: str) -> Dict:
        """Get statistics for a specific column"""
        return self._get('/process-data/statistics', {'column': column})


def get_default_date_range(days: int = 7) -> tuple:
    """Get default date range (end: now, start: days ago)"""
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)
    return start_date.strftime('%Y-%m-%d'), end_date.strftime('%Y-%m-%d')
