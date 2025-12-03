"""Embedded Dash Application in Flask"""
import dash
import dash_bootstrap_components as dbc
from dash import html, dcc
from flask import Flask


def init_dash(flask_app: Flask) -> dash.Dash:
    """
    Initialize Dash as a sub-application of Flask
    
    Args:
        flask_app: The Flask application instance
    
    Returns:
        Configured Dash application
    """
    
    # Create Dash app
    dash_app = dash.Dash(
        __name__,
        server=flask_app,
        url_base_pathname='/dash/',
        external_stylesheets=[dbc.themes.DARKLY, dbc.icons.BOOTSTRAP],
        title='Mining Analytics Dashboard',
        suppress_callback_exceptions=True
    )
    
    # Simple embedded layout
    dash_app.layout = create_embedded_layout()
    
    # Register callbacks
    register_embedded_callbacks(dash_app)
    
    return dash_app


def create_embedded_layout():
    """Create a simplified dashboard layout for embedding"""
    
    layout = dbc.Container([
        dbc.Row([
            dbc.Col([
                html.H3("Mining Analytics - Embedded Dashboard", className="text-primary"),
                html.P("Real-time KPI monitoring embedded in Flask", className="text-muted")
            ])
        ], className="mb-4"),
        
        # KPI Cards
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H6("Recovery Rate", className="text-muted"),
                        html.H3(id='embed-recovery-value', className="mb-0"),
                        html.Small("Target: 95%", className="text-muted")
                    ])
                ], className="border-success")
            ], md=3),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H6("Availability", className="text-muted"),
                        html.H3(id='embed-availability-value', className="mb-0"),
                        html.Small("Target: 98%", className="text-muted")
                    ])
                ], className="border-info")
            ], md=3),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H6("Energy", className="text-muted"),
                        html.H3(id='embed-energy-value', className="mb-0"),
                        html.Small("kWh", className="text-muted")
                    ])
                ], className="border-warning")
            ], md=3),
            dbc.Col([
                dbc.Card([
                    dbc.CardBody([
                        html.H6("TPH", className="text-muted"),
                        html.H3(id='embed-tph-value', className="mb-0"),
                        html.Small("tons/hour", className="text-muted")
                    ])
                ], className="border-primary")
            ], md=3),
        ], className="mb-4"),
        
        # Chart
        dbc.Row([
            dbc.Col([
                dbc.Card([
                    dbc.CardHeader("KPI Trends"),
                    dbc.CardBody([
                        dcc.Graph(id='embed-trend-chart')
                    ])
                ])
            ], md=12)
        ]),
        
        # Auto-refresh
        dcc.Interval(
            id='embed-interval',
            interval=30*1000,
            n_intervals=0
        ),
        
    ], fluid=True, className="py-4")
    
    return layout


def register_embedded_callbacks(dash_app):
    """Register callbacks for embedded dashboard"""
    from dash import Input, Output
    import plotly.graph_objects as go
    import requests
    import os
    
    # Get API base URL from config
    API_BASE_URL = os.getenv('API_BASE_URL', 'http://localhost:5000/api')
    
    @dash_app.callback(
        [Output('embed-recovery-value', 'children'),
         Output('embed-availability-value', 'children'),
         Output('embed-energy-value', 'children'),
         Output('embed-tph-value', 'children'),
         Output('embed-trend-chart', 'figure')],
        [Input('embed-interval', 'n_intervals')]
    )
    def update_embedded_dashboard(n):
        """Update embedded dashboard data"""
        
        try:
            # Fetch KPI data
            response = requests.get(f"{API_BASE_URL}/kpis/dashboard?period=24h", timeout=5)
            data = response.json().get('data', {}) if response.status_code == 200 else {}
            
            # Extract values
            recovery = f"{data.get('recovery', {}).get('value', 0):.1f}%"
            availability = f"{data.get('availability', {}).get('value', 0):.1f}%"
            energy = f"{data.get('energy_consumption', {}).get('value', 0):.1f}"
            tph = f"{data.get('tph', {}).get('value', 0):.0f}"
            
            # Fetch trend
            trend_response = requests.get(f"{API_BASE_URL}/kpis/trends/recovery?days=7", timeout=5)
            trend_data = trend_response.json().get('data', []) if trend_response.status_code == 200 else []
            
            # Create trend chart
            if trend_data:
                timestamps = [item['timestamp'] for item in trend_data]
                values = [item['value'] for item in trend_data]
                
                fig = go.Figure()
                fig.add_trace(go.Scatter(
                    x=timestamps,
                    y=values,
                    mode='lines+markers',
                    name='Recovery %',
                    line=dict(color='#1f77b4', width=2)
                ))
                
                fig.update_layout(
                    xaxis_title="Date",
                    yaxis_title="Recovery (%)",
                    hovermode='x unified',
                    height=300,
                    template='plotly_dark',
                    margin=dict(l=40, r=20, t=40, b=40)
                )
            else:
                fig = go.Figure()
                fig.add_annotation(
                    text="No data available",
                    xref="paper", yref="paper",
                    x=0.5, y=0.5, showarrow=False
                )
                fig.update_layout(height=300, template='plotly_dark')
            
            return recovery, availability, energy, tph, fig
            
        except Exception as e:
            print(f"Error updating embedded dashboard: {e}")
            return "N/A", "N/A", "N/A", "N/A", go.Figure()
