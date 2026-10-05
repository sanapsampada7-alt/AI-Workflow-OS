from app.database.base import Base
from app.database.session import engine

# Register all SQLAlchemy models
from app.models.project import Project
from app.models.artifact import Artifact


def init_db():
    """Create all database tables."""
    Base.metadata.create_all(bind=engine)
    print("Database initialized successfully!")


if __name__ == "__main__":
    init_db()