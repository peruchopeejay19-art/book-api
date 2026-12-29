"""Validation of the JSON going in and out of the API."""
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field


class BookInput(BaseModel):
    """Data sent to create or update a book."""

    model_config = ConfigDict(str_strip_whitespace=True)

    title: str = Field(min_length=1, max_length=100, examples=["Noli Me Tangere"])
    author: str = Field(min_length=1, max_length=100, examples=["Jose Rizal"])
    status: Literal["unread", "reading", "finished"] = "unread"


class BookOutput(BookInput):
    """Data returned by the API."""

    model_config = ConfigDict(from_attributes=True)

    id: int


class ErrorMessage(BaseModel):
    """Shape of every error response."""

    detail: str
