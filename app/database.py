"""Database setup: connects the API to a database."""
import os

from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, sessionmaker

# Read the database address from the environment, with a local default
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./books.db")

engine = create_engine(DATABASE_URL,
                       connect_args={"check_same_thread": False})
SessionLocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    """Parent class for database models."""


def get_db():
    """Open a session for one request, then close it."""
    with SessionLocal() as db:
        yield db