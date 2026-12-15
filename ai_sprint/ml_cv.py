import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import cross_val_score

df = pd.DataFrame({
    "minutes": [20, 30, 45, 60, 75, 90, 100, 120],
    "sleep_hrs": [5, 6, 7, 6, 8, 7, 8, 8],
    "passed": [0, 0, 1, 0, 1, 1, 1, 1],
})

X = df[["minutes", "sleep_hrs"]]
y = df["passed"]

model = RandomForestClassifier(random_state=42)
scores = cross_val_score(model, X, y, cv=3)

print("3-fold scores:", scores.round(2))
print("Average accuracy:", round(scores.mean(), 2))