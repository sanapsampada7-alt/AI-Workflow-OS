from app.database.session import engine
from app.database.base import Base

# Import all models so SQLAlchemy can register them on the Base metadata.
import app.models  # noqa: F401


def init_db() -> None:
    """Initialize the database by creating all defined tables."""
    try:
        Base.metadata.create_all(bind=engine)
        print("Database initialized successfully.")
    except Exception as error:
        print(f"Error initializing database: {error}")


if __name__ == "__main__":
    init_db()
