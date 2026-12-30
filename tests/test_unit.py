"""Unit tests: check small pieces of logic without running the API."""
import pytest
from fastapi import HTTPException
from pydantic import ValidationError

from app.main import find_book
from app.schemas import BookInput


def test_default_status_is_unread():
    book = BookInput(title="  Dune  ", author="Frank Herbert")
    assert book.status == "unread"
    assert book.title == "Dune"  # extra spaces are removed


def test_invalid_status_is_rejected():
    with pytest.raises(ValidationError):
        BookInput(title="Dune", author="Frank Herbert", status="lost")


def test_find_book_raises_404():
    class EmptyDatabase:
        def get(self, model, book_id):
            return None

    with pytest.raises(HTTPException) as error:
        find_book(1, EmptyDatabase())
    assert error.value.status_code == 404