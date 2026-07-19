from flask import Flask

from app.config.config import Config
from app.database.db import db
from app.extensions import migrate

# Import Models
from app.models import User, Sale, Payout, Withdrawal

# Import APIs
from app.api import (
    user_bp,
    sale_bp,
    payout_bp,
    withdrawal_bp
)

# Import Scheduler
from app.scheduler import start_scheduler

# Import Exception Handlers
from app.exceptions import register_error_handlers


def create_app():

    app = Flask(__name__)

    app.config.from_object(Config)

    db.init_app(app)

    migrate.init_app(app, db)

    # Register Blueprints
    app.register_blueprint(user_bp)
    app.register_blueprint(sale_bp)
    app.register_blueprint(payout_bp)
    app.register_blueprint(withdrawal_bp)

    # Register Global Exception Handler
    register_error_handlers(app)

    # Start Scheduler
    start_scheduler()

    @app.route("/")
    def home():

        return {
            "message": "User Payout Management System API is Running 🚀"
        }

    return app