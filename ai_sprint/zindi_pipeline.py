import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer
from sklearn.pipeline import Pipeline

train = pd.DataFrame({"hours": [0.5, None, 2.0, 3.0], "passed": [0, 0, 1, 1]})
test = pd.DataFrame({"hours": [0.4, None, 2.5]})

pipe = Pipeline([
    ("fill_missing", SimpleImputer(strategy="mean")),
    ("model", RandomForestClassifier(random_state=42)),
])

pipe.fit(train[["hours"]], train["passed"])
print("Test predictions:", pipe.predict(test[["hours"]]).tolist())