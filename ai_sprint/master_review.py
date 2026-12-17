"""
STACY JANE — 100-LESSON PYTHON, ML, PYTORCH & HUGGING FACE MASTER REVIEW
Run with: python3 master_review.py
"""

from dataclasses import dataclass
import json
from pathlib import Path
import re
import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import torch
import torch.nn as nn
import torch.nn.functional as F
from transformers import AutoModel, AutoTokenizer


# ==============================================================================
# PART 1: CORE PYTHON (Lessons 1–30)
# Variables, functions, lists, dicts, regex, files, and classes
# ==============================================================================

# 1. Functions & Type Hints (Lessons 1-4, 31-32):
# Labels inputs (str, int) and return type (-> str) so bugs are caught early.
def clean_topic(name: str) -> str:
    return name.strip().title()


# 2. Regular Expressions (Lesson 29):
# Checks if an email matches a valid pattern before accepting it.
def is_valid_email(email: str) -> bool:
    return bool(re.search(r"^\w+@\w+\.(com|org|edu)$", email.strip()))


# 3. Classes & @dataclass (Lessons 25-26, 38):
# A blueprint for an object. @dataclass writes __init__ automatically!
@dataclass
class StudySession:
    topic: str
    french_hrs: float
    python_hrs: float

    def summary(self) -> str:
        # "self" refers to THIS specific StudySession object
        return f"{clean_topic(self.topic)}: {self.french_hrs}h French + {self.python_hrs}h Python"


# ==============================================================================
# PART 2: DATA & FILE PIPELINES (Lessons 23-24, 39, 41-42)
# pathlib, JSON, list comprehensions, zip, and Pandas DataFrames
# ==============================================================================

def build_dataset() -> pd.DataFrame:
    # List comprehension (Lesson 41): clean a raw list in 1 line
    raw_topics = ["  french ", "PYTHON", " pytorch ", "ai"]
    topics = [clean_topic(t) for t in raw_topics]

    # zip() pairs lists side-by-side (Lesson 42)
    french_hours = [0.5, 1.0, 1.5, 2.0]
    python_hours = [0.5, 1.5, 2.0, 3.0]
    passed_exam = [0, 1, 1, 1]

    # Save a quick JSON snapshot using pathlib (Lessons 24 & 39)
    log_path = Path("review_snapshot.json")
    snapshot = [
        {"topic": t, "french": f, "python": p}
        for t, f, p in zip(topics, french_hours, python_hours)
    ]
    log_path.write_text(json.dumps(snapshot, indent=2))

    # Load into a Pandas DataFrame (Lessons 61-67)
    df = pd.DataFrame({
        "french_hrs": french_hours,
        "python_hrs": python_hours,
        "passed": passed_exam,
    })
    # Feature engineering: create a new total_hrs column in 1 line
    df["total_hrs"] = df["french_hrs"] + df["python_hrs"]
    return df


# ==============================================================================
# PART 3: NUMPY & SCIKIT-LEARN (Lessons 44-45, 53-60, 68-70, 86-92)
# Arrays, dot products, train_test_split, and RandomForestClassifier
# ==============================================================================

def run_ml_pipeline(df: pd.DataFrame) -> None:
    # NumPy dot product (Lesson 45): how AI scores alignment
    stacy_skills = np.array([1, 1, 1])      # [French, Python, AI]
    dream_role = np.array([1, 2, 2])        # AI weighted 2x
    print("1. NumPy Skill Alignment Score:", np.dot(stacy_skills, dream_role))

    # Split into clues (X) and target answer (y) (Lesson 68)
    X = df[["french_hrs", "python_hrs", "total_hrs"]]
    y = df["passed"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.25, random_state=42
    )

    # Train a Random Forest Classifier (Lessons 69 & 86)
    clf = RandomForestClassifier(random_state=42)
    clf.fit(X_train, y_train)
    prob = clf.predict_proba(X_test)[0][1]
    print(f"2. Sklearn Pass Probability on Test Row: {prob:.2f}")


# ==============================================================================
# PART 4: PYTORCH NEURAL NETWORK (Lessons 76-85, 99)
# Tensors, nn.Module, loss.backward(), optimizer.step(), and torch.no_grad()
# ==============================================================================

class StudyNet(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        # Layer 1 (2 inputs -> 8 neurons) -> ReLU -> Layer 2 (8 -> 1 score)
        self.net = nn.Sequential(
            nn.Linear(2, 8),
            nn.ReLU(),
            nn.Linear(8, 1),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)


def run_pytorch_demo() -> None:
    torch.manual_seed(42)
    X = torch.tensor([[0.5, 0.5], [1.0, 1.5], [1.5, 2.0], [2.0, 3.0]])
    y = torch.tensor([[40.0], [70.0], [85.0], [100.0]])

    model = StudyNet()
    loss_fn = nn.MSELoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=0.1)

    # The 3-line PyTorch training heartbeat (Lesson 80)
    for _ in range(200):
        preds = model(X)
        loss = loss_fn(preds, y)
        optimizer.zero_grad()  # 1. Clear old gradients
        loss.backward()        # 2. Compute new gradients (autograd)
        optimizer.step()       # 3. Update weights

    # Inference mode: turn off gradient tracking for fast prediction (Lesson 81)
    model.eval()
    with torch.no_grad():
        tomorrow = torch.tensor([[2.0, 3.0]])
        pred_score = model(tomorrow).item()
    print(f"3. PyTorch Neural Net Prediction for [2h French, 3h Python]: {pred_score:.1f}")


# ==============================================================================
# PART 5: HUGGING FACE TRANSFORMERS (Lessons 93-98)
# Tokenizing text, running a pre-trained Transformer, and cosine similarity
# ==============================================================================

def run_huggingface_demo() -> None:
    tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased", local_files_only=True)
    encoder = AutoModel.from_pretrained("distilbert-base-uncased", local_files_only=True)
    encoder.eval()

    def sentence_vector(text: str) -> torch.Tensor:
        tokens = tokenizer(text, return_tensors="pt")
        with torch.no_grad():
            hidden = encoder(**tokens).last_hidden_state
        return hidden.mean(dim=1)  # Pool token vectors into 1 sentence vector

    v_goal = sentence_vector("Building AI systems and speaking fluent French.")
    v_match = sentence_vector("Training neural networks and practicing French.")
    v_other = sentence_vector("Buying groceries at the market.")

    print("4. Hugging Face Semantic Match (AI/French):", round(F.cosine_similarity(v_goal, v_match).item(), 3))
    print("   Hugging Face Semantic Match (Unrelated):", round(F.cosine_similarity(v_goal, v_other).item(), 3))


# ==============================================================================
# MAIN ENTRY POINT (Lesson 34)
# Only runs when you execute `python3 master_review.py` directly!
# ==============================================================================

if __name__ == "__main__":
    print("=== STACY'S 100-LESSON MASTER REVIEW ===\n")
    session = StudySession("  ai & french ", 1.0, 2.0)
    print("0. Session Object:", session.summary(), "| Valid email:", is_valid_email("stacy@gmail.com"))

    df = build_dataset()
    run_ml_pipeline(df)
    run_pytorch_demo()
    run_huggingface_demo()
    print("\n=== ALL 5 SYSTEMS VERIFIED ===")