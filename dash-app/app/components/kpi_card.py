"""KPI Card Component"""
import dash_bootstrap_components as dbc
from dash import html, dcc
import plotly.graph_objects as go


def create_kpi_card(
    title: str,
    value: float,
    unit: str,
    trend: float = None,
    status: str = 'primary',
    card_id: str = None,
    sparkline_data: list = None
):
    """
    Create a KPI card component
    
    Args:
        title: Card title
        value: KPI value
        unit: Unit of measurement
        trend: Percentage change (optional)
        status: Bootstrap color (primary, success, warning, danger)
        card_id: HTML id for the card
        sparkline_data: List of values for sparkline chart (optional)
    """
    
    # Trend indicator
    trend_content = []
    if trend is not None:
        trend_icon = "↑" if trend > 0 else "↓" if trend < 0 else "→"
        trend_color = "success" if trend > 0 else "danger" if trend < 0 else "secondary"
        trend_content = [
            html.Span(
                [
                    html.I(className=f"bi bi-arrow-{trend_icon}"),
                    f" {abs(trend):.1f}%"
                ],
                className=f"text-{trend_color} ms-2 small"
            )
        ]
    
    # Sparkline chart
    sparkline = None
    if sparkline_data:
        fig = go.Figure()
        fig.add_trace(go.Scatter(
            y=sparkline_data,
            mode='lines',
            line=dict(color='#1f77b4', width=2),
            fill='tozeroy',
            fillcolor='rgba(31, 119, 180, 0.1)'
        ))
        fig.update_layout(
            height=60,
            margin=dict(l=0, r=0, t=0, b=0),
            showlegend=False,
            xaxis=dict(visible=False),
            yaxis=dict(visible=False),
            paper_bgcolor='rgba(0,0,0,0)',
            plot_bgcolor='rgba(0,0,0,0)'
        )
        sparkline = dcc.Graph(figure=fig, config={'displayModeBar': False})
    
    card = dbc.Card(
        dbc.CardBody([
            html.H6(title, className="text-muted mb-2"),
            html.Div([
                html.H3(
                    f"{value:.2f}",
                    className="mb-0 d-inline",
                    style={'fontWeight': 'bold'}
                ),
                html.Span(f" {unit}", className="text-muted ms-1"),
                *trend_content
            ]),
            sparkline if sparkline else html.Div()
        ]),
        id=card_id,
        className=f"mb-3 border-{status}",
        style={'borderLeft': f'4px solid'}
    )
    
    return card


def create_kpi_cards_row(kpi_data: dict):
    """Create a row of KPI cards from dashboard data"""
    
    cards = []
    
    # Recovery
    if 'recovery' in kpi_data:
        cards.append(
            dbc.Col(
                create_kpi_card(
                    title="Recovery Rate",
                    value=kpi_data['recovery'].get('value', 0),
                    unit="%",
                    status="success",
                    card_id="kpi-recovery"
                ),
                md=3
            )
        )
    
    # Availability
    if 'availability' in kpi_data:
        cards.append(
            dbc.Col(
                create_kpi_card(
                    title="Availability",
                    value=kpi_data['availability'].get('value', 0),
                    unit="%",
                    status="info",
                    card_id="kpi-availability"
                ),
                md=3
            )
        )
    
    # Energy
    if 'energy_consumption' in kpi_data:
        cards.append(
            dbc.Col(
                create_kpi_card(
                    title="Energy Consumption",
                    value=kpi_data['energy_consumption'].get('value', 0),
                    unit="kWh",
                    status="warning",
                    card_id="kpi-energy"
                ),
                md=3
            )
        )
    
    # TPH
    if 'tph' in kpi_data:
        cards.append(
            dbc.Col(
                create_kpi_card(
                    title="Throughput (TPH)",
                    value=kpi_data['tph'].get('value', 0),
                    unit="t/h",
                    status="primary",
                    card_id="kpi-tph"
                ),
                md=3
            )
        )
    
    return dbc.Row(cards, className="mb-4")
