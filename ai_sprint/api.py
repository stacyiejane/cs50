import json
from pathlib import Path
from fastapi import FastAPI

LOG_FILE = Path("study_logs.json")
app = FastAPI(title="Stacy's Study Sprint API")

@app.get("/")
def home() -> dict[str, str]:
    return {"message": "Bonjour Stacy! Your Study API is live."}

@app.get("/logs")
def get_logs() -> list[dict]:
    if not LOG_FILE.exists():
        return []
    return json.loads(LOG_FILE.read_text())