from flask import Flask
from .config import Config
from .extensions import db, migrate

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)

    # Register Models
    from app.models.user import User
    from app.models.mining import MiningData

    # Register Commands
    from .cli import register_commands
    register_commands(app)

    # Register Error Handlers & Logging
    from .errors import register_error_handlers, configure_logging
    register_error_handlers(app)
    configure_logging(app)

    @app.route('/health')
    def health():
        return {'status': 'ok'}

    return app
