import pandas as pd

df = pd.read_csv("study_data.csv")

top_sessions = df[df["score"] >= 90]
french_only = df[df["topic"] == "French"]

print("High scores:\n", top_sessions)
print("\nFrench sessions:\n", french_only)