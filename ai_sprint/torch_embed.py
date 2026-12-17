import torch
import torch.nn as nn

torch.manual_seed(42)
vocab = {"bonjour": 0, "avenir": 1, "python": 2}

embed = nn.Embedding(num_embeddings=3, embedding_dim=4)
word_ids = torch.tensor([vocab["bonjour"], vocab["python"]])

vectors = embed(word_ids)
print("Word IDs:", word_ids.tolist())
print("Embedding shape:", vectors.shape)
print("Vectors:\n", vectors.detach().numpy().round(2))