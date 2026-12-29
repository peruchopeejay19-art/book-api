# Book List API

## Project Overview
Readers often forget which books they plan to read or have finished. This REST API manages a personal reading list.

## Architecture Diagram
```
Client  -->  API Server (FastAPI)  -->  Database (SQLite)
```

## Setup Instructions (Windows PowerShell)
Run: git clone https://github.com/peruchopeejay19-art/book-api.git then cd book-api, and then:
```
python -m venv venv
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
venv\Scripts\activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```
API reference: http://127.0.0.1:8000/docs

Tests: `python -m pytest -v`

## API Design Choices
- `/v1` allows future versions.
- Plural resource name `/books`, with HTTP methods instead of verbs in URLs.
- Status codes: 200, 201, 400 (invalid input), 404 (not found).
- PUT replaces the whole book.
