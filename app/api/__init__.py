from flask import Flask

# Configuration
from app.config.config import Config

# Database
from app.database.db import db
from app.extensions import migrate

# Import Models (Required for Flask-Migrate)
from app.models import User, Sale, Payout, Withdrawal

# Import Blueprints
from app.api.user_routes import user_bp
from app.api.sale_routes import sale_bp
from app.api.payout_routes import payout_bp
from app.api.withdrawal_routes import withdrawal_bp

# Scheduler
from app.scheduler import start_scheduler

# Exception Handlers
from app.exceptions import register_error_handlers


def create_app():

    app = Flask(__name__)

    # Load Configurations
    app.config.from_object(Config)

    # Initialize Database
    db.init_app(app)

    # Initialize Migration
    migrate.init_app(app, db)

    # Register API Blueprints
    app.register_blueprint(user_bp)
    app.register_blueprint(sale_bp)
    app.register_blueprint(payout_bp)
    app.register_blueprint(withdrawal_bp)

    # Register Global Exception Handlers
    register_error_handlers(app)

    # Start Scheduler
    start_scheduler()

    # Home Route
    @app.route("/")
    def home():
        return {
            "message": "User Payout Management System API is Running 🚀"
        }

    return app