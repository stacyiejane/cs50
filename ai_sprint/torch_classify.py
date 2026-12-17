import torch
import torch.nn as nn

torch.manual_seed(42)
# [French_hrs, Python_hrs] -> 1 = Pass, 0 = Fail
X = torch.tensor([[0.5, 0.5], [0.5, 1.0], [1.5, 2.0], [2.0, 3.0]])
y = torch.tensor([[0.0], [0.0], [1.0], [1.0]])

model = nn.Sequential(nn.Linear(2, 6), nn.ReLU(), nn.Linear(6, 1))
loss_fn = nn.BCEWithLogitsLoss()
opt = torch.optim.Adam(model.parameters(), lr=0.1)

for _ in range(150):
    loss = loss_fn(model(X), y)
    opt.zero_grad()
    loss.backward()
    opt.step()

probs = torch.sigmoid(model(X)).detach().squeeze().numpy().round(2)
print("Pass probabilities:", probs)