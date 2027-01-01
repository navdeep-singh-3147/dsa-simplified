title: PyTorch in one page
lead: If the round is in PyTorch, you need about fifteen functions. Here they are, with the mistakes that interviewers hide.
---
@note You cannot run PyTorch in this page
The editor of this site runs NumPy, not PyTorch. The outputs here were produced with PyTorch when the page was built. To practise, use Google Colab.
@end

## Tensors: NumPy with two extras
A tensor is an array that can live on a GPU and that remembers how it was made, so that gradients can be computed.

| NumPy | PyTorch |
|---|---|
| `x.sum(axis=1, keepdims=True)` | `x.sum(dim=1, keepdim=True)` |
| `x[:, None]` | `x.unsqueeze(1)` or `x[:, None]` |
| `x.transpose(0, 2, 1)` | `x.transpose(1, 2)` or `x.permute(0, 2, 1)` |
| `np.concatenate([a, b], axis=0)` | `torch.cat([a, b], dim=0)` |
| `np.where(m, a, b)` | `torch.where(m, a, b)`, or `x.masked_fill(m, value)` |
| `x[np.arange(n), idx]` | the same, or `x.gather(1, idx[:, None])` |
| `np.argpartition` | `torch.topk(x, k)`: returns values and indexes |
| `x.astype(float)` | `x.float()`, `x.long()` for class numbers |

## The training loop
```python run Learn this loop by heart
import torch
from torch import nn
torch.manual_seed(0)

class Net(nn.Module):
    def __init__(self, d, h, c):
        super().__init__()                      # never forget this line
        self.a = nn.Linear(d, h)
        self.b = nn.Linear(h, c)

    def forward(self, x):
        return self.b(torch.relu(self.a(x)))    # raw scores, no softmax

x = torch.rand(400, 2) * 2 - 1
y = ((x ** 2).sum(1) < 0.5).long()
net = Net(2, 16, 2)
opt = torch.optim.Adam(net.parameters(), lr=0.01)

net.train()
for epoch in range(60):
    for part in torch.randperm(400).split(50):
        loss = nn.functional.cross_entropy(net(x[part]), y[part])
        opt.zero_grad()                         # 1. forget the old gradients
        loss.backward()                         # 2. compute the new ones
        opt.step()                              # 3. move the weights

net.eval()
with torch.no_grad():                           # no gradients needed
    print("accuracy", round((net(x).argmax(1) == y).float().mean().item(), 3))
```

@trick Zero, backward, step
Say these three words while you write. Forgetting `zero_grad` is the most frequent hidden bug: the gradients of all batches are added up.
@end

## Eight bugs that interviewers hide
| Bug | What you see | Fix |
|---|---|---|
| No `zero_grad()` | The loss swings or explodes | Call it in every step |
| Softmax before `cross_entropy` | It learns slowly | Give the raw scores |
| `model.eval()` is missing | The same input gives different answers | `eval()` for tests, `train()` for training |
| Layers in a Python list | The optimizer does not see them | `nn.ModuleList` |
| `loss` is stored in a list | The memory grows in each step | Store `loss.item()` |
| (N, 1) against (N,) | The loss is an average over N × N pairs | `.squeeze(1)` |
| `view` after `transpose` | An error, or wrong numbers with a wrong order | `.reshape`, and check the order of the axes |
| `torch.tensor(x)` of an existing tensor | The gradient stops there | `x`, or `x.clone()` |

```python run Two of them, live
import torch
from torch import nn

class Bad(nn.Module):
    def __init__(self):
        super().__init__()
        self.layers = [nn.Linear(4, 4) for _ in range(3)]               # a plain list

class Good(nn.Module):
    def __init__(self):
        super().__init__()
        self.layers = nn.ModuleList(nn.Linear(4, 4) for _ in range(3))

count = lambda m: sum(p.numel() for p in m.parameters())
print("weights that the optimizer sees:", count(Bad()), "and", count(Good()))

p, y = torch.zeros(3, 1), torch.tensor([1., 2., 3.])
print("shape of the difference:", tuple((p - y).shape))                 # (3, 3), and no error
```

@trick Count the parameters
`sum(p.numel() for p in model.parameters())` is the fastest test that all layers are registered. Compare the number with what you compute by hand.
@end

## Your own gradient check
```python run Compare your NumPy code with PyTorch
import numpy as np, torch

def layer_norm(x, eps=1e-5):
    return (x - x.mean(-1, keepdims=True)) / np.sqrt(x.var(-1, keepdims=True) + eps)

x = np.random.default_rng(0).normal(size=(2, 3, 8))
theirs = torch.nn.functional.layer_norm(torch.tensor(x), (8,)).numpy()
print("the same:", np.allclose(layer_norm(x), theirs))
```

All layers in this topic and in [Transformers and LLMs](#lm-basics) were compared with PyTorch like this.

## Common mistakes
- **Class numbers as floats.** `cross_entropy` wants `long`.
- **`x.var()`** divides by N − 1 in PyTorch and by N in NumPy. Use `unbiased=False`.
- **Tensors on different devices.** Move the model **and** the data with `.to(device)`.
- **`x += 1`** on a tensor that is needed for the gradient. Write `x = x + 1`.
