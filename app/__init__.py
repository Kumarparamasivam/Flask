from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_migrate import Migrate

db = SQLAlchemy()
migrate = Migrate()

def create_app():
    """
    Flask application factory.
    Configures the app, initializes extensions, and registers blueprints.
    """
    app = Flask(__name__)
    
    # Load configuration from config.py
    app.config.from_object('config.Config')
    
    # Initialize database and migration extensions
    db.init_app(app)
    migrate.init_app(app, db)
    
    # Import and register blueprints for routes
    from app.routes.product_routes import product_bp
    from app.routes.location_routes import location_bp
    from app.routes.movement_routes import movement_bp
    from app.routes.dashboard_routes import dashboard_bp
    
    app.register_blueprint(product_bp, url_prefix='/products')
    app.register_blueprint(location_bp, url_prefix='/locations')
    app.register_blueprint(movement_bp, url_prefix='/movements')
    app.register_blueprint(dashboard_bp, url_prefix='/dashboard')
    
    from flask import render_template

    @app.errorhandler(404)
    def page_not_found(e):
        return render_template('404.html'), 404

    return app
