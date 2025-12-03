"""KPI Dashboard Callbacks"""
from dash import Input, Output, State, callback_context
import plotly.graph_objects as go
import plotly.express as px
from datetime import datetime, timedelta

from app.data import APIClient, process_kpi_trends, process_time_series, prepare_table_data
from app.components import create_kpi_cards_row
from app.config import Config


# Initialize API client
api_client = APIClient(Config.API_BASE_URL)


def register_kpi_callbacks(app):
    """Register all KPI dashboard callbacks"""
    
    # Period selection callback
    @app.callback(
        Output('selected-period', 'data'),
        [Input('period-24h', 'n_clicks'),
         Input('period-7d', 'n_clicks'),
         Input('period-30d', 'n_clicks')]
    )
    def update_period(n1, n2, n3):
        """Update selected period based on button clicks"""
        ctx = callback_context
        if not ctx.triggered:
            return '30d'
        
        button_id = ctx.triggered[0]['prop_id'].split('.')[0]
        
        if button_id == 'period-24h':
            return '24h'
        elif button_id == 'period-7d':
            return '7d'
        elif button_id == 'period-30d':
            return '30d'
        
        return '30d'
    
    # Main dashboard update callback
    @app.callback(
        [Output('kpi-cards-container', 'children'),
         Output('trend-chart', 'figure'),
         Output('recovery-gauge', 'figure'),
         Output('process-vars-chart', 'figure'),
         Output('scatter-chart', 'figure'),
         Output('latest-readings-table', 'data'),
         Output('latest-readings-table', 'columns')],
        [Input('selected-period', 'data'),
         Input('interval-component', 'n_intervals')]
    )
    def update_dashboard(period, n_intervals):
        """Update all dashboard components"""
        
        # Get KPI dashboard data
        kpi_response = api_client.get_kpi_dashboard(period)
        kpi_data = kpi_response.get('data', {}) if kpi_response.get('success') else {}
        
        # Create KPI cards
        kpi_cards = create_kpi_cards_row(kpi_data) if kpi_data else None
        
        # Get trend data (default recovery for now)
        days = 1 if period == '24h' else 7 if period == '7d' else 30
        trend_response = api_client.get_kpi_trends('recovery', days)
        trend_data = trend_response.get('data', []) if trend_response.get('success') else []
        
        # Create trend chart
        trend_fig = create_trend_chart(trend_data)
        
        # Create recovery gauge
        recovery_value = kpi_data.get('recovery', {}).get('value', 0) if kpi_data else 0
        gauge_fig = create_recovery_gauge(recovery_value)
        
        # Get latest readings for other charts
        latest_response = api_client.get_latest_readings(limit=50)
        latest_data = latest_response.get('data', []) if latest_response.get('success') else []
        
        # Create process variables chart
        process_fig = create_process_vars_chart(latest_data)
        
        # Create scatter chart
        scatter_fig = create_scatter_chart(latest_data)
        
        # Prepare table data
        table_data, table_columns = prepare_latest_readings_table(latest_data[:10])
        
        return kpi_cards, trend_fig, gauge_fig, process_fig, scatter_fig, table_data, table_columns


def create_trend_chart(data):
    """Create KPI trends line chart"""
    if not data:
        fig = go.Figure()
        fig.add_annotation(
            text="No data available",
            xref="paper", yref="paper",
            x=0.5,y=0.5, showarrow=False
        )
        fig.update_layout(height=350)
        return fig
    
    df = process_kpi_trends(data)
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=df['timestamp'],
        y=df['value'],
        mode='lines+markers',
        name='Recovery %',
        line=dict(color='#1f77b4', width=3),
        marker=dict(size=6)
    ))
    
    fig.update_layout(
        title="Recovery Trend",
        xaxis_title="Timestamp",
        yaxis_title="Recovery (%)",
        hovermode='x unified',
        height=350,
        template='plotly_white'
    )
    
    return fig


def create_recovery_gauge(value):
    """Create recovery gauge chart"""
    fig = go.Figure(go.Indicator(
        mode="gauge+number+delta",
        value=value,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Current Recovery %"},
        delta={'reference': 90},
        gauge={
            'axis': {'range': [None, 100]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, 70], 'color': "lightgray"},
                {'range': [70, 85], 'color': "yellow"},
                {'range': [85, 100], 'color': "lightgreen"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 95
            }
        }
    ))
    
    fig.update_layout(height=300, margin=dict(l=20, r=20, t=50, b=20))
    
    return fig


def create_process_vars_chart(data):
    """Create process variables time series"""
    if not data or len(data) < 2:
        fig = go.Figure()
        fig.add_annotation(
            text="Insufficient data",
            xref="paper", yref="paper",
            x=0.5, y=0.5, showarrow=False
        )
        fig.update_layout(height=300)
        return fig
    
    df = process_time_series(data)
    
    fig = go.Figure()
    
    # Add traces for key variables
    if 'iron_feed' in df.columns:
        fig.add_trace(go.Scatter(x=df['timestamp'], y=df['iron_feed'], name='Iron Feed', mode='lines'))
    if 'ore_pulp_pH' in df.columns:
        fig.add_trace(go.Scatter(x=df['timestamp'], y=df['ore_pulp_pH'], name='pH', mode='lines', yaxis='y2'))
    
    fig.update_layout(
        title="Process Variables",
        xaxis_title="Timestamp",
        yaxis_title="Iron Feed (%)",
        yaxis2=dict(title="pH", overlaying='y', side='right'),
        hovermode='x unified',
        height=300,
        template='plotly_white'
    )
    
    return fig


def create_scatter_chart(data):
    """Create iron feed vs concentrate scatter plot"""
    if not data:
        fig = go.Figure()
        fig.add_annotation(
            text="No data available",
            xref="paper", yref="paper",
            x=0.5, y=0.5, showarrow=False
        )
        fig.update_layout(height=300)
        return fig
    
    df = process_time_series(data)
    
    if 'iron_feed' in df.columns and 'iron_concentrate' in df.columns:
        fig = px.scatter(
            df,
            x='iron_feed',
            y='iron_concentrate',
            title="Iron Feed vs Concentrate",
            labels={'iron_feed': 'Iron Feed (%)', 'iron_concentrate': 'Iron Concentrate (%)'},
            trendline="ols",
            template='plotly_white'
        )
    else:
        fig = go.Figure()
        fig.add_annotation(
            text="Required columns not found",
            xref="paper", yref="paper",
            x=0.5, y=0.5, showarrow=False
        )
    
    fig.update_layout(height=300)
    
    return fig


def prepare_latest_readings_table(data):
    """Prepare latest readings for DataTable"""
    if not data:
        return [], []
    
    # Select columns to display
    display_columns = [
        'timestamp', 'iron_feed', 'silica_feed', 'ore_pulp_pH',
        'ore_pulp_density', 'iron_concentrate', 'recovery'
    ]
    
    table_data = []
    for row in data:
        table_row = {}
        for col in display_columns:
            if col in row:
                value = row[col]
                # Format numbers
                if isinstance(value, (int, float)) and col != 'timestamp':
                    table_row[col] = f"{value:.2f}"
                else:
                    table_row[col] = str(value)
            else:
                table_row[col] = 'N/A'
        table_data.append(table_row)
    
    columns = [{"name": col.replace('_', ' ').title(), "id": col} for col in display_columns]
    
    return table_data, columns
