import torch
import torch.nn as nn

torch.manual_seed(42)

layer = nn.Linear(in_features=2, out_features=3)
relu = nn.ReLU()

x = torch.tensor([[1.0, 2.0]])
raw_out = layer(x)
activated = relu(raw_out)

print("Raw layer output:", raw_out.detach().numpy().round(3))
print("After ReLU:", activated.detach().numpy().round(3))