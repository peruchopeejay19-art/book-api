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

## CI/CD Pipeline
- **CI/CD platform:** GitHub Actions (`.github/workflows/ci-cd.yml`)
- **Deployment target:** Render (free web service)
- **Live API:** https://book-api-7e95.onrender.com/docs

### What the pipeline does
Push to main → Install → Build → Run tests → Create zip artifact → Deploy to Render → Health check

1. **Trigger:** runs on pushes to `main` and `feature/**`, and on pull requests to `main`.
2. **Build:** installs dependencies, compiles the code and imports the app.
3. **Test:** runs unit and integration tests. The pipeline stops if any test fails.
4. **Artifact:** uploads `book-api.zip`, a snapshot of the tested code.
5. **Deploy:** only from `main`, after tests pass. A secret Render Deploy Hook tells Render to build and deploy that same commit.
6. **Verification:** waits until `/version` shows the new commit, then checks `/health`.

### How to manually trigger the pipeline
GitHub repository → **Actions** → **CI-CD** → **Run workflow** → branch `main` → **Run workflow**.

### Note
The free Render instance has no persistent disk, so SQLite data is reset on redeploy or restart.
