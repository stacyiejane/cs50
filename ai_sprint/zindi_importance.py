import pandas as pd
from sklearn.ensemble import RandomForestClassifier

df = pd.DataFrame({
    "french_hrs": [0.2, 0.5, 1.0, 1.2, 1.5, 2.0, 0.3, 1.8],
    "python_hrs": [0.5, 1.0, 1.5, 2.0, 2.0, 3.0, 0.8, 2.5],
    "shoe_size":  [38,  40,  37,  39,  41,  38,  42,  39],  # useless noise!
    "passed":     [0,   0,   1,   1,   1,   1,   0,   1],
})

X = df.drop(columns=["passed"])
clf = RandomForestClassifier(random_state=42).fit(X, df["passed"])

for col, imp in zip(X.columns, clf.feature_importances_):
    print(f"{col:12s} -> {imp:.3f}")