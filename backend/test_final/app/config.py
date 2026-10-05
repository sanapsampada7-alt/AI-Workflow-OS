import os

from dotenv import load_dotenv

load_dotenv()


class Settings:

    PROJECT_NAME = os.getenv(
        "PROJECT_NAME",
        "Generated AI Project",
    )

    DATABASE_URL = os.getenv(
        "DATABASE_URL",
        "sqlite:///app.db",
    )


settings = Settings()