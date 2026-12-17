import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import StratifiedKFold, cross_val_score

df = pd.DataFrame({
    "french_hrs": [0.2, 0.5, 1.0, 1.2, 1.5, 2.0, 0.3, 1.8],
    "python_hrs": [0.5, 1.0, 1.5, 2.0, 2.0, 3.0, 0.8, 2.5],
    "passed":     [0,   0,   1,   1,   1,   1,   0,   1],
})

X = df[["french_hrs", "python_hrs"]]
y = df["passed"]

cv = StratifiedKFold(n_splits=3, shuffle=True, random_state=42)
scores = cross_val_score(RandomForestClassifier(random_state=42), X, y, cv=cv, scoring="accuracy")

print("Fold scores:", scores.round(2))
print("Average CV accuracy:", round(scores.mean(), 2))