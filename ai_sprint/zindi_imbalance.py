import pandas as pd
from sklearn.ensemble import RandomForestClassifier

df = pd.DataFrame({
    "amount": [10, 15, 12, 20, 18, 950],
    "fraud":  [0,  0,  0,  0,  0,  1],
})

X, y = df[["amount"]], df["fraud"]
clf = RandomForestClassifier(class_weight="balanced", random_state=42).fit(X, y)

print("Fraud prob for $14:", round(clf.predict_proba([[14]])[0][1], 2))
print("Fraud prob for $900:", round(clf.predict_proba([[900]])[0][1], 2))