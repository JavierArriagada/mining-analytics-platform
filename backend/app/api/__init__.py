"""API blueprint registration"""

def register_blueprints(app):
    """Register all blueprints"""
    from .health import bp as health_bp
    from .process_data import bp as process_data_bp
    from .kpis import bp as kpis_bp
    from .analytics import bp as analytics_bp
    
    app.register_blueprint(health_bp)
    app.register_blueprint(process_data_bp)
    app.register_blueprint(kpis_bp)
    app.register_blueprint(analytics_bp)
