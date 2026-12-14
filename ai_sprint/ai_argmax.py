import numpy as np

labels = ["Cat", "Dog", "Bird"]
probs = np.array([0.10, 0.75, 0.15])

winner_index = np.argmax(probs)
print("Winning index:", winner_index)
print("AI prediction:", labels[winner_index])