''' Loads environment variables from a .env file and provides access to them. Also provides app wide settings like API keys, JWT secret key, and Redis URL
'''

import os
from dotenv import load_dotenv


load_dotenv() # Load environment variables from .env file

class Settings:
    PROJECT_NAME = "Car Price Prediction"
    API_KEY = os.getenv("API_KEY", "demo-key") # Default value is "demo-key" if not set in .env
    JWT_SECRET_KEY = os.getenv("JWT_SECRET_KEY", "secret") # Default value is "secret" if not set in .env
    JWT_ALGORITHM = "HS256" # Default value is "HS256" for JWT algorithm to be used for signing and verifying tokens and encoding and decoding JWT tokens.
    REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379") # Default value is "redis://localhost:6379" if not set in .env
    MODEL_PATH = 'app/models/model.pkl' # Path to pickled and trained model file


settings = Settings() # Create an instance of the Settings class to access the settings throughout the application.
