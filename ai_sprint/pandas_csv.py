import pandas as pd

df = pd.DataFrame({
    "topic": ["French", "Python", "NumPy", "French"],
    "minutes": [30, 90, 60, 45],
    "score": [85, 92, 88, 95],
})

df.to_csv("study_data.csv", index=False)

loaded = pd.read_csv("study_data.csv")
print("Rows & cols:", loaded.shape)
print(loaded.head(4))