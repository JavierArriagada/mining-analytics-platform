"""Date Picker Component"""
import dash_bootstrap_components as dbc
from dash import html, dcc
from datetime import datetime, timedelta


def create_date_range_picker(
    id_prefix: str = 'date',
    initial_start: datetime = None,
    initial_end: datetime = None,
    show_presets: bool = True
):
    """
    Create a date range picker with optional presets
    
    Args:
        id_prefix: Prefix for component IDs
        initial_start: Initial start date
        initial_end: Initial end date
        show_presets: Show preset buttons
    """
    
    if initial_end is None:
        initial_end = datetime.now()
    if initial_start is None:
        initial_start = initial_end - timedelta(days=7)
    
    date_picker = dcc.DatePickerRange(
        id=f'{id_prefix}-range',
        start_date=initial_start.date(),
        end_date=initial_end.date(),
        display_format='YYYY-MM-DD',
        className='mb-2'
    )
    
    if show_presets:
        presets = dbc.ButtonGroup([
            dbc.Button("24h", id=f'{id_prefix}-preset-24h', size="sm", outline=True, color="primary"),
            dbc.Button("7d", id=f'{id_prefix}-preset-7d', size="sm", outline=True, color="primary"),
            dbc.Button("30d", id=f'{id_prefix}-preset-30d', size="sm", outline=True, color="primary"),
        ], className="mb-2")
        
        return html.Div([
            html.Label("Date Range:", className="form-label"),
            presets,
            html.Br(),
            date_picker
        ])
    
    return html.Div([
        html.Label("Date Range:", className="form-label"),
        date_picker
    ])


def create_period_selector(id_prefix: str = 'period'):
    """Create simple period selector buttons"""
    return dbc.ButtonGroup([
        dbc.Button("24h", id=f'{id_prefix}-24h', size="sm", color="primary", outline=True),
        dbc.Button("7d", id=f'{id_prefix}-7d', size="sm", color="primary", outline=True),
        dbc.Button("30d", id=f'{id_prefix}-30d', size="sm", color="primary", outline=True, active=True),
    ])
