"""CRUD endpoints of the Book List API."""
from typing import Annotated

from fastapi import Depends, FastAPI, HTTPException, Path, Request
from fastapi.exceptions import RequestValidationError
from fastapi.openapi.utils import get_openapi
from fastapi.responses import JSONResponse
from sqlalchemy import select
from sqlalchemy.orm import Session

from . import models, schemas
from .database import Base, engine, get_db

Base.metadata.create_all(bind=engine)

app = FastAPI(title="Book List API", version="1.1.0",
              description="Manage a personal reading list.")

Db = Annotated[Session, Depends(get_db)]
BookId = Annotated[int, Path(ge=1, le=2**63 - 1)]

BAD_REQUEST = {400: {"model": schemas.ErrorMessage, "description": "Invalid input"}}
ERRORS = {**BAD_REQUEST,
          404: {"model": schemas.ErrorMessage, "description": "Book not found"}}

@app.get("/health")
def health_check():
    """Used to confirm the API is running after deployment."""
    return {"status": "ok"}



@app.exception_handler(RequestValidationError)
def handle_bad_input(request: Request, error: RequestValidationError):
    """Return 400 instead of the default 422."""
    first = error.errors()[0]
    field = ".".join(str(part) for part in first["loc"])
    return JSONResponse(status_code=400,
                        content={"detail": f"{field}: {first['msg']}"})


def find_book(book_id: int, db: Session) -> models.Book:
    """Return the book, or raise 404."""
    book = db.get(models.Book, book_id)
    if book is None:
        raise HTTPException(status_code=404, detail="Book not found")
    return book


@app.post("/api/v1/books", status_code=201,
          response_model=schemas.BookOutput, responses=BAD_REQUEST)
def create_book(data: schemas.BookInput, db: Db):
    """Add a book."""
    book = models.Book(**data.model_dump())
    db.add(book)
    db.commit()
    db.refresh(book)
    return book


@app.get("/api/v1/books", response_model=list[schemas.BookOutput])
def list_books(db: Db):
    """List all books."""
    return db.scalars(select(models.Book)).all()


@app.get("/api/v1/books/{book_id}",
         response_model=schemas.BookOutput, responses=ERRORS)
def get_book(book_id: BookId, db: Db):
    """View one book."""
    return find_book(book_id, db)


@app.put("/api/v1/books/{book_id}",
         response_model=schemas.BookOutput, responses=ERRORS)
def update_book(book_id: BookId, data: schemas.BookInput, db: Db):
    """Replace a book's details."""
    book = find_book(book_id, db)
    for field, value in data.model_dump().items():
        setattr(book, field, value)
    db.commit()
    db.refresh(book)
    return book


@app.delete("/api/v1/books/{book_id}", responses=ERRORS)
def delete_book(book_id: BookId, db: Db):
    """Delete a book."""
    db.delete(find_book(book_id, db))
    db.commit()
    return {"message": "Book deleted"}


def custom_openapi():
    """Remove the unused 422 response from the docs."""
    if app.openapi_schema:
        return app.openapi_schema
    schema = get_openapi(title=app.title, version=app.version,
                         description=app.description, routes=app.routes)
    for path in schema["paths"].values():
        for operation in path.values():
            operation["responses"].pop("422", None)
    for name in ("HTTPValidationError", "ValidationError"):
        schema["components"]["schemas"].pop(name, None)
    app.openapi_schema = schema
    return schema


app.openapi = custom_openapi


@app.get("/version")
def version():
    """Show which commit is running (Render sets RENDER_GIT_COMMIT)."""
    import os
    return {"commit": os.getenv("RENDER_GIT_COMMIT", "local")}
