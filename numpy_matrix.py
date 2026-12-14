import numpy as np

# Rows = Day 1, Day 2 | Columns = [French mins, Python mins]
study = np.array([
    [30, 90],
    [45, 120],
])

print("Shape (rows, cols):", study.shape)
print("Total per subject [French, Python]:", study.sum(axis=0))
print("Total per day [Day 1, Day 2]:", study.sum(axis=1))