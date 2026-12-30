"""Unit tests for the Book List API."""
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.database import Base, get_db
from app.main import app

BOOK = {"title": "Noli Me Tangere", "author": "Jose Rizal"}


@pytest.fixture
def client():
    """Give each test an empty database in memory."""
    engine = create_engine("sqlite://", poolclass=StaticPool,
                           connect_args={"check_same_thread": False})
    Base.metadata.create_all(bind=engine)
    session = sessionmaker(bind=engine)

    def override_get_db():
        with session() as db:
            yield db

    app.dependency_overrides[get_db] = override_get_db
    yield TestClient(app)
    app.dependency_overrides.clear()


def create(client):
    return client.post("/api/v1/books", json=BOOK)


def test_create_book(client):
    assert create(client).status_code == 201


def test_read_books(client):
    create(client)
    assert len(client.get("/api/v1/books").json()) == 1


def test_update_book(client):
    book_id = create(client).json()["id"]
    response = client.put(f"/api/v1/books/{book_id}",
                          json={**BOOK, "status": "finished"})
    assert response.json()["status"] == "finished"


def test_delete_book(client):
    book_id = create(client).json()["id"]
    assert client.delete(f"/api/v1/books/{book_id}").status_code == 200
    assert client.get(f"/api/v1/books/{book_id}").status_code == 404


def test_missing_title_returns_400(client):
    response = client.post("/api/v1/books", json={"author": "Jose Rizal"})
    assert response.status_code == 400

    
def test_health_check(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}