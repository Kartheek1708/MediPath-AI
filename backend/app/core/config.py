from dotenv import load_dotenv
import os

# Load environment variables from .env file
load_dotenv()


# Application settings
class Settings:

    PROJECT_NAME = "MediPath AI"
    PROJECT_VERSION = "1.0.0"
    API_PREFIX = "/api/v1"

    # Application environment
    ENVIRONMENT = os.getenv("ENVIRONMENT", "development")

    # Getting API Key
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")

    # Getting Tesseract
    TESSERACT_CMD = os.getenv("TESSERACT_CMD")

# Create settings object
settings = Settings()
