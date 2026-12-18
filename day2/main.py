import torch


b = torch.zeros(2, 3)



c = torch.ones(5)
print("\n", c)

d = torch.arange(10, 0, -2)
print("\n", d)

c = torch.linspace(0, 5, 100)
print("\n", c)



print("\n", c.dtype, b.shape, d.device)

x = torch.tensor([[0, 0], 
                  [0, 1]], dtype=torch.float32)

b = torch.tensor([[[1, 2], 
                   [3, 4]]

                      , [[5, 6], 
                        [7, 8]]])
print("\n", x)

print("\n", x.sum(dim=0))

print("\n", x.mean())
f = torch.randn(3, 4)
print(f)