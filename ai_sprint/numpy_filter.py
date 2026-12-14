import numpy as np

scores = np.array([65, 82, 91, 74, 88])

print("First two:", scores[:2])
print("Passing (>= 80):", scores[scores >= 80])
print("Highest score:", scores.max())