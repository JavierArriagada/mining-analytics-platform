"""Data Processing Utilities for Dash Charts"""
import pandas as pd
from typing import List, Dict, Any


def process_kpi_trends(data: List[Dict]) -> pd.DataFrame:
    """Convert KPI trends data to DataFrame"""
    if not data:
        return pd.DataFrame(columns=['timestamp', 'value'])
    
    df = pd.DataFrame(data)
    df['timestamp'] = pd.to_datetime(df['timestamp'])
    return df


def process_time_series(data: List[Dict], columns: List[str] = None) -> pd.DataFrame:
    """Process time series data into DataFrame"""
    if not data:
        return pd.DataFrame()
    
    df = pd.DataFrame(data)
    if 'timestamp' in df.columns:
        df['timestamp'] = pd.to_datetime(df['timestamp'])
        df = df.sort_values('timestamp')
    
    return df


def calculate_trend_percentage(current: float, previous: float) -> float:
    """Calculate percentage change"""
    if previous == 0:
        return 0.0
    return ((current - previous) / previous) * 100


def get_status_color(value: float, thresholds: Dict[str, float]) -> str:
    """Get status color based on value and thresholds"""
    if value >= thresholds.get('good', 95):
        return 'success'
    elif value >= thresholds.get('warning', 85):
        return 'warning'
    else:
        return 'danger'


def prepare_table_data(df: pd.DataFrame, columns: List[str] = None) -> List[Dict]:
    """Prepare DataFrame for Dash DataTable"""
    if df.empty:
        return []
    
    if columns:
        df = df[columns]
    
    # Convert timestamp columns to string
    for col in df.columns:
        if pd.api.types.is_datetime64_any_dtype(df[col]):
            df[col] = df[col].dt.strftime('%Y-%m-%d %H:%M:%S')
    
    return df.to_dict('records')
