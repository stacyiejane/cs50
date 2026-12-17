import torch
import torch.nn as nn

torch.manual_seed(42)
# Classes: 0 = Rest, 1 = French Focus, 2 = AI Focus
X = torch.tensor([[0.0, 0.0], [2.0, 0.0], [0.0, 2.0]])
y = torch.tensor([0, 1, 2], dtype=torch.long)

model = nn.Sequential(nn.Linear(2, 8), nn.ReLU(), nn.Linear(8, 3))
loss_fn = nn.CrossEntropyLoss()
opt = torch.optim.Adam(model.parameters(), lr=0.1)

for _ in range(150):
    loss = loss_fn(model(X), y)
    opt.zero_grad()
    loss.backward()
    opt.step()

preds = model(X).argmax(dim=1).tolist()
print("Predicted classes:", preds)