import torch
import torch.nn as nn

torch.manual_seed(42)

# Inputs: [French_hrs, Python_hrs] -> Target: study score
X = torch.tensor([[1.0, 1.0], [1.0, 2.0], [2.0, 2.0], [2.0, 3.0]])
y = torch.tensor([[50.0], [70.0], [80.0], [100.0]])

model = nn.Sequential(nn.Linear(2, 8), nn.ReLU(), nn.Linear(8, 1))
loss_fn = nn.MSELoss()
optimizer = torch.optim.Adam(model.parameters(), lr=0.1)

for epoch in range(200):
    preds = model(X)
    loss = loss_fn(preds, y)

    optimizer.zero_grad()
    loss.backward()
    optimizer.step()

    if (epoch + 1) % 50 == 0:
        print(f"Epoch {epoch + 1:3d} | Loss: {loss.item():.4f}")

print("Final predictions:", model(X).detach().squeeze().numpy().round(1))