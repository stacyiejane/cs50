import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score


def main() -> None:
    # 12 students: 6 Passed (1), 6 Needs Review (0)
    data = pd.DataFrame({
        "hours_studied": [1, 2, 3, 2, 4, 5, 6, 7, 8, 6, 9, 10],
        "practice_tests": [0, 1, 1, 0, 2, 3, 2, 4, 4, 3, 5, 5],
        "passed": [0, 0, 0, 0, 0, 1, 0, 1, 1, 1, 1, 1],
    })

    X = data[["hours_studied", "practice_tests"]]
    y = data["passed"]

    model = RandomForestClassifier(n_estimators=50, random_state=42)
    skf = StratifiedKFold(n_splits=5, shuffle=True, random_state=42)

    acc_scores = cross_val_score(model, X, y, cv=skf, scoring="accuracy")
    auc_scores = cross_val_score(model, X, y, cv=skf, scoring="roc_auc")

    print("Fold accuracies:", np.round(acc_scores, 3))
    print(f"Mean accuracy:  {acc_scores.mean():.3f} ± {acc_scores.std():.3f}")
    print("Fold ROC-AUCs:  ", np.round(auc_scores, 3))
    print(f"Mean ROC-AUC:   {auc_scores.mean():.3f} ± {auc_scores.std():.3f}")


if __name__ == "__main__":
    main()