import numpy as np

# Features: [French, Python, AI]
stacy = np.array([1, 1, 1])
ai_role = np.array([1, 1, 1])
cooking_blog = np.array([1, 0, 0])

print("Match with AI Role:", np.dot(stacy, ai_role))
print("Match with Cooking Blog:", np.dot(stacy, cooking_blog))