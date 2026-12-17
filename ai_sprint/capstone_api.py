import torch
import torch.nn as nn
from fastapi import FastAPI
from pydantic import BaseModel

class StudyQuery(BaseModel):
    french_hrs: float
    python_hrs: float

model = nn.Sequential(nn.Linear(2, 8), nn.ReLU(), nn.Linear(8, 1))
model.load_state_dict(torch.load("study_net.pt", weights_only=True))
model.eval()

app = FastAPI(title="Stacy's PyTorch AI Inference API")

@app.get("/")
def status() -> dict[str, str]:
    return {"status": "online", "model": "StudyNet PyTorch v1"}

@app.post("/predict")
def predict_score(query: StudyQuery) -> dict[str, float]:
    features = torch.tensor([[query.french_hrs, query.python_hrs]])
    with torch.no_grad():
        score = model(features).item()
    return {"predicted_score": round(score, 1)}