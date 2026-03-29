git# FastAPI Project

A simple FastAPI application with CI/CD pipeline.

## Setup

1. Install dependencies: `pip install -r requirements.txt`

2. Run the app: `uvicorn app.main:app --reload`

3. Open http://127.0.0.1:8000/docs for API docs.

## Testing

Run tests: `pytest`

## CI/CD

GitHub Actions workflow in `.github/workflows/ci.yml`

Includes linting, formatting check, type checking, and tests.