import pandas as pd

df = pd.read_csv("study_data.csv")

summary = df.groupby("topic").agg(
    total_minutes=("minutes", "sum"),
    avg_score=("score", "mean"),
)

print(summary)