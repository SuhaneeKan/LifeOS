import os
from dotenv import load_dotenv

# Load variables from .env
load_dotenv()


class Settings:
    # AI Configuration
    OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
    OPENROUTER_BASE_URL = "https://openrouter.ai/api/v1"

    # Application Configuration
    APP_NAME = "LifeOS"
    DEBUG = True


settings = Settings()
print("OPENROUTER_API_KEY =", settings.OPENROUTER_API_KEY)
print("Current Working Directory =", os.getcwd())