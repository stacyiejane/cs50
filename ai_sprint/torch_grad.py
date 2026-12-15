import torch

x = torch.tensor(3.0)
w = torch.tensor(2.0, requires_grad=True)
target = torch.tensor(10.0)

prediction = x * w                  # 3 * 2 = 6
loss = (prediction - target) ** 2   # (6 - 10)^2 = 16

loss.backward()
print("Prediction:", prediction.item())
print("Loss:", loss.item())
print("Gradient for w:", w.grad.item())