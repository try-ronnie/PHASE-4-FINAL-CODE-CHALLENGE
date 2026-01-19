"""
Error handling utilities for the Late Show API.
Provides custom exception classes and error response formatting.
"""

from flask import jsonify


class APIError(Exception):
    """Base class for API errors."""
    def __init__(self, message, status_code=400):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class ValidationError(APIError):
    """Raised when data validation fails."""
    def __init__(self, message):
        super().__init__(message, status_code=400)


class NotFoundError(APIError):
    """Raised when requested resource is not found."""
    def __init__(self, message):
        super().__init__(message, status_code=404)


class InvalidRatingError(ValidationError):
    """Raised when appearance rating is out of valid range."""
    def __init__(self):
        super().__init__('Rating must be between 1 and 5')


def error_response(message, status_code=400):
    """Format error response as JSON."""
    return jsonify({'error': message}), status_code


def errors_response(errors, status_code=400):
    """Format errors array response as JSON."""
    return jsonify({'errors': errors}), status_code
