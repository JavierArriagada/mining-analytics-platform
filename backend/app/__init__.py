from flask import Flask
from .config import config
from .extensions import db, migrate, cors
from .database.factory import DatabaseFactory
import os

def create_app(config_name=None):
    if config_name is None:
        config_name = os.environ.get('FLASK_ENV', 'development')

    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # Initialize Extensions
    init_extensions(app)

    # Register Blueprints
    register_blueprints(app)

    # Register CLI Commands
    from .cli import register_commands
    register_commands(app)

    # Register Error Handlers
    from .utils.errors import register_error_handlers
    register_error_handlers(app)
    
    # Register Models (Import them so Alembic/SQLAlchemy detects them)
    from app.models.user import User
    from app.models.mining import MiningData
    from app.models.kpi import KPISnapshot

    # Register Error Handlers (Optional, if file exists)
    try:
        from .errors import register_error_handlers, configure_logging
        register_error_handlers(app)
        configure_logging(app)
    except ImportError:
        pass

    @app.route('/health')
    def health():
        # Check DB connection
        adapter = DatabaseFactory.create_adapter(app.config.get('DATABASE_TYPE'))
        db_status = adapter.health_check()
        return {
            'status': 'ok',
            'database': 'connected' if db_status else 'disconnected'
        }

    return app

def init_extensions(app):
    # Database Factory Logic for SQLAlchemy
    adapter = DatabaseFactory.create_adapter(app.config.get('DATABASE_TYPE'))
    
    # Ensure URI is set in config for Flask-SQLAlchemy
    # This MUST happen before db.init_app(app)
    if not app.config.get('SQLALCHEMY_DATABASE_URI'):
        conn_info = adapter.get_connection_info()
        app.config['SQLALCHEMY_DATABASE_URI'] = conn_info['url']

    db.init_app(app)
    migrate.init_app(app, db)
    cors.init_app(app)

def register_blueprints(app):
    # Import blueprints here to avoid circular imports
    from .api import register_blueprints as register_api_blueprints
    register_api_blueprints(app)
