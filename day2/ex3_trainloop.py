import torch
from torch import nn


class LinearModel(nn.Module):
    def __init__(self):
        super().__init__()
        self.lin = nn.Linear(1, 1)

    def forward(self, x):
        return self.lin(x)


torch.manual_seed(42)
x = torch.linspace(0, 10, 100).unsqueeze(1)
y = 3 * x + 3 + 0.1 * torch.randn(100, 1)


model = LinearModel()
critterion = nn.MSELoss()
optimizer = torch.optim.SGD(model.parameters(), lr=0.02)


history = []

for i in range(1000):
    optimizer.zero_grad()
    y_pred = model(x)
    loss = critterion(y_pred, y)
    loss.backward()
    optimizer.step()

    if (i + 1) % 100 == 0:
        history.append(loss.item())

print(history)


torch.save(model.state_dict(), "model_day2.pt")