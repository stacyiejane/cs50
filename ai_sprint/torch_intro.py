import torch

study_hours = torch.tensor([[1.0, 2.0], [2.0, 3.0]])
weights = torch.tensor([[1.0], [2.0]])

scores = study_hours @ weights
print("Tensor:\n", scores)
print("Shape:", scores.shape)
print("Device:", scores.device)