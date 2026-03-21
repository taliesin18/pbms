from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# Health check endpoint
@app.get("/health")
def health():
    return {"status": "ok"}

# Sample model
class Job(BaseModel):
    name: str
    quantity: int

@app.post("/jobs")
def create_job(job: Job):
    return {
        "message": "Job created",
        "data": job
    }

DATABASE_URL = "sqlite:///./data/db.sqlite"