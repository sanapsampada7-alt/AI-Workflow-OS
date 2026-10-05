import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()


class Settings:
    """Application configuration."""

    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")

    # Gemini model used by the LLM service
    GEMINI_MODEL: str = os.getenv(
        "GEMINI_MODEL",
        "gemini-2.5-flash",
    )


settings = Settings()