import pandas as pd
from sklearn.model_selection import train_test_split

df = pd.read_csv("study_data.csv")
df = pd.get_dummies(df, columns=["topic"], dtype=int)

X = df.drop(columns=["score"])
y = df["score"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.30, random_state=42
)

print("Train rows:", len(X_train), "| Test rows:", len(X_test))