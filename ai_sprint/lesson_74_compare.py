import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import StratifiedKFold, cross_val_score


def main() -> None:
    data = pd.DataFrame({
        "hours_studied": [1, 2, 3, 2, 4, 5, 6, 7, 8, 6, 9, 10],
        "practice_tests": [0, 1, 1, 0, 2, 3, 2, 4, 4, 3, 5, 5],
        "passed": [0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1],
    })

    X = data[["hours_studied", "practice_tests"]]
    y = data["passed"]

    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

    models = {
        "LogisticRegression": LogisticRegression(),
        "RandomForest_50": RandomForestClassifier(n_estimators=50, random_state=42),
        "RandomForest_100": RandomForestClassifier(n_estimators=100, random_state=42),
    }

    for name, model in models.items():
        auc_scores = cross_val_score(model, X, y, cv=skf, scoring="roc_auc")
        print(f"{name:18s} -> ROC-AUC: {auc_scores.mean():.3f} ± {auc_scores.std():.3f}")


if __name__ == "__main__":
    main()