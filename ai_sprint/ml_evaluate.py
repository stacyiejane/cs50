import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import train_test_split

df = pd.read_csv("study_data.csv")
df = pd.get_dummies(df, columns=["topic"], dtype=int)

X = df.drop(columns=["score"])
y = df["score"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42
)

model = RandomForestRegressor(random_state=42)
model.fit(X_train, y_train)
preds = model.predict(X_test)

mae = mean_absolute_error(y_test, preds)
print("Mean Absolute Error:", round(mae, 2))

submission = pd.DataFrame({"row_id": X_test.index, "predicted_score": preds.round(1)})
submission.to_csv("submission.csv", index=False)
print("Saved submission.csv!")