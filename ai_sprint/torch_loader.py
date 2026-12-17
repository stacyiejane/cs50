import torch
from torch.utils.data import DataLoader, TensorDataset

X = torch.tensor([[1.0, 1.0], [1.0, 2.0], [2.0, 2.0], [2.0, 3.0]])
y = torch.tensor([[50.0], [70.0], [80.0], [100.0]])

dataset = TensorDataset(X, y)
loader = DataLoader(dataset, batch_size=2, shuffle=True)

for batch_num, (bx, by) in enumerate(loader, start=1):
    print(f"Batch {batch_num} | X shape: {bx.shape} | y: {by.squeeze().tolist()}")