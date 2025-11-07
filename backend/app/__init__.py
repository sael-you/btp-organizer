from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate
from flask_jwt_extended import JWTManager
from flask_cors import CORS
from app.config import config

db = SQLAlchemy()
migrate = Migrate()
jwt = JWTManager()

def create_app(config_name='development'):
    """Application factory pattern"""
    app = Flask(__name__)
    app.config.from_object(config[config_name])

    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    jwt.init_app(app)
    CORS(app)

    # Register blueprints
    from app.routes import auth, projects, tasks, expenses, budgets, calculators

    app.register_blueprint(auth.bp)
    app.register_blueprint(projects.bp)
    app.register_blueprint(tasks.bp)
    app.register_blueprint(expenses.bp)
    app.register_blueprint(budgets.bp)
    app.register_blueprint(calculators.bp)

    # Health check endpoint
    @app.route('/health')
    def health():
        return {'status': 'healthy', 'currency': app.config['DEFAULT_CURRENCY']}

    return app
