import numpy as np

# 2 study days: [French_hours, Python_hours]
days = np.array([
    [1, 2],
    [2, 3],
])

# Weights: Python counts 2x toward your AI goal
weights = np.array([1, 2])

scores = days @ weights
print("Day scores:", scores)