import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split

df = pd.DataFrame({
    "french_hrs": [0.2, 0.5, 1.0, 1.2, 1.5, 2.0, 0.3, 1.8],
    "python_hrs": [0.5, 1.0, 1.5, 2.0, 2.0, 3.0, 0.8, 2.5],
    "passed":     [0,   0,   1,   1,   1,   1,   0,   1],
})

X = df[["french_hrs", "python_hrs"]]
y = df["passed"]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)
clf = RandomForestClassifier(random_state=42).fit(X_train, y_train)

probs = clf.predict_proba(X_test)[:, 1]
print("Actual:", list(y_test))
print("Predicted probabilities:", probs.round(2))