"""Database model for the books table."""
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from .database import Base


class Book(Base):
    """One book in the list."""

    __tablename__ = "books"

    id: Mapped[int] = mapped_column(primary_key=True)
    title: Mapped[str] = mapped_column(String(100))
    author: Mapped[str] = mapped_column(String(100))
    status: Mapped[str] = mapped_column(String(10))
