from flask import Flask
from database import db, migrate

def create_app():
    """
    Application factory function.
    Creates and configures Flask application instance.
    """
    app = Flask(__name__)
    
    # Configuration
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///late_show.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
    
    # Initialize extensions
    db.init_app(app)
    migrate.init_app(app, db)
    
    with app.app_context():
        # Import models to register with SQLAlchemy
        from models import Episode, Guest, Appearance
        
        # Create database tables
        db.create_all()
        
        # Import and register blueprint after models are ready
        from routes import api_bp
        app.register_blueprint(api_bp)
    
    return app

if __name__ == '__main__':
    app = create_app()
    app.run(debug=True, port=8000, host='0.0.0.0')
