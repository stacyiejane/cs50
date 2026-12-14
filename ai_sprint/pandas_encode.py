import pandas as pd

df = pd.read_csv("study_data.csv")
encoded = pd.get_dummies(df, columns=["topic"], dtype=int)

print(encoded)