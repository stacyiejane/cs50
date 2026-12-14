import numpy as np

logits = np.array([2.0, 1.0, 0.1])
exp_scores = np.exp(logits)
probs = exp_scores / np.sum(exp_scores)

print("Probabilities:", np.round(probs, 2))
print("Total:", round(probs.sum(), 2))