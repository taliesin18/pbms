git# FastAPI Project

A simple FastAPI application with Phase 0 database migration support and a lightweight SQLite backend.

## Setup

1. Install dependencies:
   - `pip install -r backend/requirements.txt`

2. Initialize the database and apply Phase 0 migrations:
   - `cd backend`
   - `python -m app.db.init_db`

3. Start the app:
   - `uvicorn app.main:app --reload`

4. Open the API docs:
   - `http://127.0.0.1:8000/docs`

## Database

- SQLite database file is stored in `backend/data/db.sqlite`
- The migration runner is in `backend/app/db/migrate.py`
- The init script is in `backend/app/db/init_db.py`

### Migration commands

From `backend/`:

- `python -m app.db.migrate status`
- `python -m app.db.migrate upgrade`

## Docker

The project includes a `docker-compose.yml` and a backend `Dockerfile`.

- Build and start the backend:
  - `docker compose up --build`

## Testing

Run tests from the project root or backend folder:

- `pytest`

## CI/CD

GitHub Actions workflow in `.github/workflows/ci.yml` includes linting, formatting, type checking, and tests.
