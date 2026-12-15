from pathlib import Path

import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier


def main() -> None:
    data = pd.DataFrame({
        "hours_studied": [1, 2, 3, 2, 4, 5, 6, 7, 8, 6, 9, 10],
        "practice_tests": [0, 1, 1, 0, 2, 3, 2, 4, 4, 3, 5, 5],
        "passed": [0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1],
    })

    X = data[["hours_studied", "practice_tests"]]
    y = data["passed"]

    # Train the winning model from Lesson 74 on all data
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X, y)

    # Save to disk
    model_path = Path("student_model.joblib")
    joblib.dump(model, model_path)
    print(f"Saved model to {model_path} ({model_path.stat().st_size} bytes)")

    # Load it back and predict on a new student
    loaded_model = joblib.load(model_path)
    new_student = pd.DataFrame({"hours_studied": [7], "practice_tests": [3]})
    prediction = loaded_model.predict(new_student)[0]
    prob_pass = loaded_model.predict_proba(new_student)[0][1]

    print(f"Prediction: {prediction} (Pass probability: {prob_pass:.2%})")


if __name__ == "__main__":
    main()