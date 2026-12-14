import pandas as pd

df = pd.DataFrame({
    "topic": ["French", "Python", "NumPy"],
    "score": [85.0, None, 95.0],
})

print("Missing per column:\n", df.isna().sum())

df["score"] = df["score"].fillna(df["score"].mean())
print("\nAfter filling with average:\n", df)