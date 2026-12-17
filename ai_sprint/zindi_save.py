import joblib
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

df = pd.DataFrame({
    "french_hrs": [0.2, 0.5, 1.5, 2.0],
    "python_hrs": [0.5, 1.0, 2.0, 3.0],
    "passed":     [0,   0,   1,   1],
})

clf = RandomForestClassifier(random_state=42).fit(df[["french_hrs", "python_hrs"]], df["passed"])
joblib.dump(clf, "study_clf.joblib")

loaded_clf = joblib.load("study_clf.joblib")
sample = pd.DataFrame({"french_hrs": [1.5], "python_hrs": [2.5]})
print("Loaded prediction:", loaded_clf.predict(sample)[0])