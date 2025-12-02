from flask import jsonify
import logging

def register_error_handlers(app):
    @app.errorhandler(404)
    def not_found_error(error):
        return jsonify({'error': 'Not Found', 'message': str(error)}), 404

    @app.errorhandler(500)
    def internal_error(error):
        db = app.extensions['sqlalchemy'].db
        db.session.rollback()
        app.logger.error(f"Server Error: {error}")
        return jsonify({'error': 'Internal Server Error', 'message': 'An unexpected error occurred'}), 500

    @app.errorhandler(Exception)
    def handle_exception(e):
        app.logger.error(f"Unhandled Exception: {e}")
        return jsonify({'error': 'Internal Server Error', 'message': str(e)}), 500

def configure_logging(app):
    if not app.debug and not app.testing:
        # In production, we would log to a file or external service
        # For Docker, stdout is fine (gunicorn handles it)
        pass
    
    # Ensure logger level is set
    app.logger.setLevel(logging.INFO)
