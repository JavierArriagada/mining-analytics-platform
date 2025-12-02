"""Custom exceptions and error handlers for the API"""

class APIError(Exception):
    """Base API exception"""
    status_code = 500
    
    def __init__(self, message, status_code=None, payload=None):
        super().__init__()
        self.message = message
        if status_code is not None:
            self.status_code = status_code
        self.payload = payload

    def to_dict(self):
        rv = dict(self.payload or ())
        rv['success'] = False
        rv['error'] = {
            'code': self.__class__.__name__.upper(),
            'message': self.message,
            'details': dict(self.payload or ())
        }
        return rv


class NotFoundError(APIError):
    """Resource not found"""
    status_code = 404


class ValidationError(APIError):
    """Validation error"""
    status_code = 400


class DatabaseError(APIError):
    """Database error"""
    status_code = 500


class AuthenticationError(APIError):
    """Authentication error"""
    status_code = 401


def register_error_handlers(app):
    """Register error handlers for Flask app"""
    
    @app.errorhandler(APIError)
    def handle_api_error(error):
        response = error.to_dict()
        return response, error.status_code

    @app.errorhandler(404)
    def handle_404(error):
        return {
            'success': False,
            'error': {
                'code': 'NOT_FOUND',
                'message': 'Resource not found'
            }
        }, 404

    @app.errorhandler(500)
    def handle_500(error):
        return {
            'success': False,
            'error': {
                'code': 'INTERNAL_SERVER_ERROR',
                'message': 'Internal server error'
            }
        }, 500
