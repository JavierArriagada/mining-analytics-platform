"""Main KPI Dashboard Layout"""
import dash_bootstrap_components as dbc
from dash import html, dcc, dash_table
import plotly.graph_objects as go
from app.components import create_kpi_cards_row, create_period_selector


def create_kpi_dashboard_layout():
    """Create the main KPI dashboard layout"""
    
    layout = dbc.Container([
        # Header
        dbc.Row([
            dbc.Col([
                html.H2("Mining Analytics Dashboard", className="text-primary mb-0"),
                html.P("Real-time KPI Monitoring", className="text-muted")
            ], md=8),
            dbc.Col([
                html.Label("Period:", className="form-label small mb-1"),
                create_period_selector('period')
            ], md=4, className="text-end")
        ], className="mb-4 mt-3"),
        
        html.Hr(),
        
        # KPI Cards Row (will be populated by callback)
        html.Div(id='kpi-cards-container'),
        
        # Main Charts Row
        dbc.Row([
            # Trends Chart
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("KPI Trends", className="mb-0")),
                    dbc.CardBody([
                        dcc.Graph(
                            id='trend-chart',
                            config={'displayModeBar': True, 'displaylogo': False}
                        )
                    ])
                ])
            ], md=8),
            
            # Recovery Gauge
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("Recovery Rate", className="mb-0")),
                    dbc.CardBody([
                        dcc.Graph(
                            id='recovery-gauge',
                            config={'displayModeBar': False}
                        )
                    ])
                ])
            ], md=4),
        ], className="mb-4"),
        
        # Secondary Charts Row
        dbc.Row([
            # Process Variables Chart
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("Process Variables", className="mb-0")),
                    dbc.CardBody([
                        dcc.Graph(
                            id='process-vars-chart',
                            config={'displayModeBar': True, 'displaylogo': False}
                        )
                    ])
                ])
            ], md=6),
            
            # Iron Feed vs Concentrate Scatter
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("Iron Feed vs Concentrate", className="mb-0")),
                    dbc.CardBody([
                        dcc.Graph(
                            id='scatter-chart',
                            config={'displayModeBar': True, 'displaylogo': False}
                        )
                    ])
                ])
            ], md=6),
        ], className="mb-4"),
        
        # Latest Readings Table
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader(html.H5("Latest Readings", className="mb-0")),
                    dbc.CardBody([
                        dash_table.DataTable(
                            id='latest-readings-table',
                            style_table={'overflowX': 'auto'},
                            style_cell={
                                'textAlign': 'left',
                                'padding': '10px',
                                'fontSize': '12px',
                            },
                            style_header={
                                'backgroundColor': 'rgb(30, 64, 175)',
                                'color': 'white',
                                'fontWeight': 'bold'
                            },
                            style_data_conditional=[
                                {
                                    'if': {'row_index': 'odd'},
                                    'backgroundColor': 'rgb(248, 248, 248)'
                                }
                            ],
                            page_size=10,
                            export_format='csv',
                            export_headers='display',
                        )
                    ])
                ])
            ], md=12)
        ], className="mb-4"),
        
        # Auto-refresh interval
        dcc.Interval(
            id='interval-component',
            interval=30*1000,  # 30 seconds
            n_intervals=0
        ),
        
        # Store for period selection
        dcc.Store(id='selected-period', data='30d'),
        
    ], fluid=True)
    
    return layout
