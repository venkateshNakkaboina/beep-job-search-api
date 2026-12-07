"""HTTP API for searching the job feed."""
from pathlib import Path

from fastapi import FastAPI, Query

from .feed import load, search

app = FastAPI(title="Job Feed Search API", version="1.0.0")
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "jobs.json"


@app.get("/jobs")
def get_jobs(
    city: str | None = Query(default=None, description="Filter by city"),
    q: str | None = Query(default=None, description="Text to find in the job title"),
    fresher_only: bool = Query(default=True, description="Only show fresher-friendly jobs"),
):
    jobs = load(DATA_FILE)
    return search(jobs, city=city, role_contains=q, fresher_only=fresher_only)
