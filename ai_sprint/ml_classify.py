import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# Minutes studied & practice quiz score -> passed_exam (1 = Yes, 0 = No)
df = pd.DataFrame({
    "minutes": [20, 35, 90, 120, 40, 100],
    "quiz": [50, 60, 88, 95, 55, 90],
    "passed": [0, 0, 1, 1, 0, 1],
})

X = df[["minutes", "quiz"]]
y = df["passed"]

model = RandomForestClassifier(random_state=42)
model.fit(X, y)

new_student = pd.DataFrame({"minutes": [95], "quiz": [85]})
print("Prediction (1=Pass, 0=Fail):", model.predict(new_student)[0])
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

df = pd.read_csv("study_data.csv")
X = df[["minutes"]]
y = df["score"] >= 90  # True = High Score, False = Needs Review

model = RandomForestClassifier(random_state=42)
model.fit(X, y)

print("Predict 35 mins:", model.predict([[35]])[0])
print("Predict 85 mins:", model.predict([[85]])[0])