"""Data utilities for Dash app"""
from .api_client import APIClient, get_default_date_range
from .processors import (
    process_kpi_trends,
    process_time_series,
    calculate_trend_percentage,
    get_status_color,
    prepare_table_data
)

__all__ = [
    'APIClient',
    'get_default_date_range',
    'process_kpi_trends',
    'process_time_series',
    'calculate_trend_percentage',
    'get_status_color',
    'prepare_table_data',
]
