from flask import jsonify

from app.exceptions.custom_exceptions import (
    ValidationException,
    UserNotFoundException,
    InsufficientBalanceException
)


def register_error_handlers(app):

    @app.errorhandler(UserNotFoundException)
    def handle_user_not_found(error):
        return jsonify({
            "error": str(error)
        }), 404

    @app.errorhandler(ValidationException)
    def handle_validation(error):
        return jsonify({
            "error": str(error)
        }), 400

    @app.errorhandler(InsufficientBalanceException)
    def handle_balance(error):
        return jsonify({
            "error": str(error)
        }), 400

    @app.errorhandler(Exception)
    def handle_exception(error):
        return jsonify({
            "error": str(error)
        }), 500