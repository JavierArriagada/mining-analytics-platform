"""Main Dash Application"""
import dash
import dash_bootstrap_components as dbc
from app.config import Config
from app.layouts import create_base_layout, create_kpi_dashboard_layout
from app.callbacks import register_kpi_callbacks


def create_app():
    """Create and configure the Dash application"""
    
    # Initialize Dash app with Bootstrap theme
    app = dash.Dash(
        __name__,
        external_stylesheets=[dbc.themes.DARKLY, dbc.icons.BOOTSTRAP],
        title=Config.APP_TITLE,
        update_title='Loading...',
        suppress_callback_exceptions=True
    )
    
    # Set layout
    dashboard_content = create_kpi_dashboard_layout()
    app.layout = create_base_layout(dashboard_content)
    
    # Register callbacks
    register_kpi_callbacks(app)
    
    return app


def run_app():
    """Run the Dash application"""
    app = create_app()
    app.run_server(
        debug=Config.DEBUG,
        host=Config.HOST,
        port=Config.PORT
    )


if __name__ == '__main__':
    run_app()
