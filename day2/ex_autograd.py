import torch

x = torch.linspace(0, 10, 100)
y = 2.0 * x + 1.0 + torch.randn(100) * 0.1

w = torch.tensor([0], dtype=torch.float32, requires_grad=True)
b = torch.tensor([0], dtype=torch.float32, requires_grad=True)
lr = torch.tensor([0.02], dtype=torch.float32)
for i in range(11):
    pred = w*x + b
    print(pred)
    loss = ((y - pred)**2).mean()
    print(loss)
    loss.backward()
    with torch.no_grad():
        assert w.grad is not None and b.grad is not None
        
        w -= lr * w.grad
        print(w)
        b -= lr * b.grad
        print(b)

        assert w.grad is not None
        w.grad.zero_()
        assert b.grad is not None
        b.grad.zero_()



    


# if __name__ == "__main__":
#     # после твоего цикла обучения:
#     assert loss.item() < 0.02, f"loss слишком большой: {loss.item()}" # type: ignore
#     assert abs(w.item() - 2.0) < 0.1
#     assert abs(b.item() - 1.0) < 0.3
#     print("✅ ex2 ok, w =", round(w.item(), 3), "b =", round(b.item(), 3))


    

