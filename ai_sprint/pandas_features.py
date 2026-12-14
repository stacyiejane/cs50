import pandas as pd

df = pd.read_csv("study_data.csv")

df["score_per_min"] = (df["score"] / df["minutes"]).round(2)
df["passed"] = df["score"] >= 90
df["try harder"]=df["score"]<=83
print(df)