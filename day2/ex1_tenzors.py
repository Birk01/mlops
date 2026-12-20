import torch
from torch import Tensor
def normalize_rows(t) -> Tensor:

    norm_t = t / torch.linalg.norm(t, dim=1, ord=2, keepdim=True).clamp(min=1e-8)
    return norm_t



def stats(t) -> tuple:
    mean = torch.mean(t, dim=0)
    max = torch.max(t, dim=1).values
    sum = torch.sum(t)
    return (mean, max, sum)

def to_device_and_back(t: torch.Tensor) -> torch.Tensor:
    if torch.backends.mps.is_available():
        t_mps = t.to("mps")
        assert t_mps.device.type == "mps"
        return t_mps.to("cpu")
    return t
    

if __name__ == "__main__":
    t = torch.tensor([[3.0, 4.0], [0.0, 5.0]])
    n = normalize_rows(t)
    assert torch.allclose(torch.linalg.norm(n, dim=1), torch.ones(2))

    m, mx, s = stats(torch.tensor([[1.0, 2.0], [3.0, 4.0]]))
    assert torch.allclose(m, torch.tensor([2.0, 3.0]))
    assert torch.allclose(mx, torch.tensor([2.0, 4.0]))
    assert s.item() == 10.0

    r = to_device_and_back(torch.ones(2))
    assert r.device.type == "cpu"
    print("✅ ex1 ok")