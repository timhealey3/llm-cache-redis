from flask import Flask
from src.llm_cache.config import get_config

def create_app():
    """Creates a Flask application instance."""
    app = Flask(__name__)
    
    # Load configuration
    app.config.from_object(get_config())
    
    # Register blueprints
    from src.llm_cache.api.routes import api_bp
    app.register_blueprint(api_bp)
    
    return app
