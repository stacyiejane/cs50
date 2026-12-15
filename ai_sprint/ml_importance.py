import pandas as pd
from sklearn.ensemble import RandomForestRegressor

df = pd.read_csv("study_data.csv")
df = pd.get_dummies(df, columns=["topic"], dtype=int)

X = df.drop(columns=["score"])
y = df["score"]

model = RandomForestRegressor(random_state=42)
model.fit(X, y)

for name, score in zip(X.columns, model.feature_importances_):
    print(f"{name}: {round(score * 100, 1)}%")