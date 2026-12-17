import torch
import torch.nn.functional as F
from transformers import AutoModel, AutoTokenizer

tokenizer = AutoTokenizer.from_pretrained("distilbert-base-uncased", local_files_only=True)
model = AutoModel.from_pretrained("distilbert-base-uncased", local_files_only=True)
model.eval()

def embed(text: str) -> torch.Tensor:
    inputs = tokenizer(text, return_tensors="pt")
    with torch.no_grad():
        out = model(**inputs).last_hidden_state
    return out.mean(dim=1)  # average across all tokens -> [1, 768]

v1 = embed("I am learning Python and artificial intelligence.")
v2 = embed("Studying machine learning and coding in Python.")
v3 = embed("How to bake chocolate chip cookies.")

print("AI vs ML/Python similarity:", round(F.cosine_similarity(v1, v2).item(), 3))
print("AI vs Baking similarity:   ", round(F.cosine_similarity(v1, v3).item(), 3))