import os
from pathlib import Path

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import Session, sessionmaker


# Load environment variables from the nearest .env file.
# If DATABASE_URL is set externally, load_dotenv will not override it.
BASE_DIR = Path(__file__).resolve().parent.parent.parent
load_dotenv(BASE_DIR / ".env")

DATABASE_URL = os.getenv("DATABASE_URL")
if not DATABASE_URL:
    raise RuntimeError(
        "DATABASE_URL must be set in a .env file or environment variable"
    )


# Create the SQLAlchemy engine using SQLAlchemy 2.0 conventions.
# - future=True enables SQLAlchemy 2.0 behavior.
# - pool_pre_ping=True helps avoid stale connections in production.
engine = create_engine(
    DATABASE_URL,
    future=True,
    echo=False,
    pool_pre_ping=True,
)


# Create a configured "SessionLocal" factory for database sessions.
# Sessions created by this factory are not autocommitted and do not autoflush
# automatically, giving explicit control over transaction boundaries.
SessionLocal = sessionmaker(
    bind=engine,
    class_=Session,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False,
    future=True,
)


def get_db():
    """FastAPI dependency that yields a database session and closes it."""
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
