import json
from pathlib import Path
from fastapi import FastAPI
from pydantic import BaseModel

LOG_FILE = Path("study_logs.json")
app = FastAPI(title="Stacy's Study Sprint API v2")

class StudyEntry(BaseModel):
    topic: str
    minutes: int

@app.get("/")
def home() -> dict[str, str]:
    return {"message": "Bonjour Stacy! Your Study API is live."}

@app.get("/logs")
def get_logs() -> list[dict]:
    if not LOG_FILE.exists():
        return []
    return json.loads(LOG_FILE.read_text())

@app.post("/logs")
def add_log(entry: StudyEntry) -> dict[str, str]:
    logs = json.loads(LOG_FILE.read_text()) if LOG_FILE.exists() else []
    logs.append({"topic": entry.topic, "minutes": entry.minutes})
    LOG_FILE.write_text(json.dumps(logs, indent=2))
    return {"status": f"Saved {entry.minutes} min of {entry.topic}!"}