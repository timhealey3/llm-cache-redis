import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

class Config:
    """Application configuration."""
    SECRET_KEY = os.environ.get('SECRET_KEY', 'dev-key-very-secret')
    DEBUG = True
    
    # Redis configuration
    REDIS_HOST = os.environ.get('REDIS_HOST', 'localhost')
    REDIS_PORT = int(os.environ.get('REDIS_PORT', 6379))
    REDIS_PASSWORD = os.environ.get('REDIS_PASSWORD', None)
    
    # Vector Cache configuration
    CACHE_THRESHOLD = float(os.environ.get('CACHE_THRESHOLD', 0.85))
    EMBEDDING_MODEL = os.environ.get('EMBEDDING_MODEL', 'msmarco-distilbert-base-v4')

def get_config():
    """Returns the application configuration class."""
    return Config
