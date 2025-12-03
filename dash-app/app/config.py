"""Dash Application Configuration"""
import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    """Base configuration"""
    DEBUG = os.getenv('DASH_DEBUG', 'False').lower() == 'true'
    HOST = os.getenv('DASH_HOST', '0.0.0.0')
    PORT = int(os.getenv('DASH_PORT', 8050))
    
    # Backend API
    API_BASE_URL = os.getenv('API_BASE_URL', 'http://backend:5000/api')
    
    # Refresh intervals (milliseconds)
    REFRESH_INTERVAL = int(os.getenv('REFRESH_INTERVAL', 30000))  # 30 seconds
    
    # Theme
    THEME = os.getenv('DASH_THEME', 'DARKLY')  # Bootstrap theme
    
    # App title
    APP_TITLE = 'Mining Analytics Dashboard'
    
    # Date range defaults
    DEFAULT_PERIOD_DAYS = 7
