import numpy as np

rng = np.random.default_rng(seed=42)
weights = rng.normal(loc=0.0, scale=1.0, size=4)

print("Random weights:", np.round(weights, 3))