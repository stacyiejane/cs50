import pandas as pd

data = {
    "topic": ["French", "Python", "NumPy", "French"],
    "minutes": [30, 90, 60, 45],
    "score": [85, 92, 88, 95],
}

df = pd.DataFrame(data)
print(df)
print("\nSummary:\n", df.describe())