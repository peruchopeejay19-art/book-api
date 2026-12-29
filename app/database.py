"""Database setup: connects the API to a SQLite file."""
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

engine = create_engine("sqlite:///./books.db",
                       connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    """Parent class for database models."""


def get_db():
    """Open a session for one request, then close it."""
    with SessionLocal() as db:
        yield db
