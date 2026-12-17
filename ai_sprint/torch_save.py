import torch
import torch.nn as nn

def make_model() -> nn.Module:
    return nn.Sequential(nn.Linear(2, 8), nn.ReLU(), nn.Linear(8, 1))

torch.manual_seed(42)
X = torch.tensor([[1.0, 1.0], [1.0, 2.0], [2.0, 2.0], [2.0, 3.0]])
y = torch.tensor([[50.0], [70.0], [80.0], [100.0]])

model = make_model()
opt = torch.optim.Adam(model.parameters(), lr=0.1)
for _ in range(200):
    loss = nn.MSELoss()(model(X), y)
    opt.zero_grad()
    loss.backward()
    opt.step()

torch.save(model.state_dict(), "study_net.pt")

loaded = make_model()
loaded.load_state_dict(torch.load("study_net.pt", weights_only=True))
loaded.eval()

with torch.no_grad():
    print("Loaded prediction:", round(loaded(torch.tensor([[2.0, 3.0]])).item(), 1))