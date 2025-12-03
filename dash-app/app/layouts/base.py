"""Base Layout for Dash App"""
import dash_bootstrap_components as dbc
from dash import html


def create_navbar():
    """Create the navigation bar"""
    return dbc.Navbar(
        dbc.Container([
            dbc.Row([
                dbc.Col([
                    html.Img(src="/assets/logo.png", height="30px", className="me-2"),
                    dbc.NavbarBrand("Mining Analytics", className="ms-2"),
                ], width="auto"),
            ], align="center", className="g-0"),
            dbc.NavbarToggler(id="navbar-toggler"),
            dbc.Collapse(
                dbc.Nav([
                    dbc.NavItem(dbc.NavLink("Dashboard", href="/", active="exact")),
                    dbc.NavItem(dbc.NavLink("Recovery", href="/recovery")),
                    dbc.NavItem(dbc.NavLink("Availability", href="/availability")),
                    dbc.NavItem(dbc.NavLink("Energy", href="/energy")),
                    dbc.NavItem(dbc.NavLink("TPH", href="/tph")),
                ], navbar=True),
                id="navbar-collapse",
                navbar=True,
            ),
        ], fluid=True),
        color="dark",
        dark=True,
        className="mb-4"
    )


def create_base_layout(content):
    """Wrap content with navbar"""
    return html.Div([
        create_navbar(),
        content
    ])
