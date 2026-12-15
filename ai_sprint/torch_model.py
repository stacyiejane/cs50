import torch
import torch.nn as nn

class StudyNet(nn.Module):
    def __init__(self) -> None:
        super().__init__()
        self.net = nn.Sequential(
            nn.Linear(2, 8),
            nn.ReLU(),
            nn.Linear(8, 1),
        )

    def forward(self, x: torch.Tensor) -> torch.Tensor:
        return self.net(x)

model = StudyNet()
sample = torch.tensor([[1.0, 2.0]])
print("Untrained prediction:", model(sample).item())