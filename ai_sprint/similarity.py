import numpy as np

def cosine_similarity(a: np.ndarray, b: np.ndarray) -> float:
    return float(np.dot(a, b) / (np.linalg.norm(a) * np.linalg.norm(b)))

ai_query = np.array([1.0, 1.0, 0.0])
python_doc = np.array([2.0, 2.0, 0.0])   # Same direction, 2x bigger!
cooking_doc = np.array([0.0, 0.0, 1.0])  # Totally different

print("AI vs Python:", round(cosine_similarity(ai_query, python_doc), 2))
print("AI vs Cooking:", round(cosine_similarity(ai_query, cooking_doc), 2))