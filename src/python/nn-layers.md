title: Layers
lead: Normalization, dropout, convolution. Each of them is under ten lines, and each has one classic mistake.
---
## Normalization: keep the numbers in a healthy range
In a deep network, the values can grow or shrink from layer to layer. Normalization brings them back to mean 0 and variance 1 each time.

```text Which numbers are averaged? x has the shape (batch, features)
batch norm    down each column     over the rows of the batch
layer norm    along each row       over the features of one row
```

| | Batch norm | Layer norm | RMSNorm |
|---|---|---|---|
| Averages over | the batch | the features of one vector | the same, without the mean |
| In prediction | needs stored averages | the same as in training | the same as in training |
| Used in | image networks | transformers | newer language models |

@ladder layer_norm

@dry layer_norm

@trick axis=-1 works for every shape
(N, D) or (B, T, D): the features are always the last axis. Write `axis=-1`, and your layer works for both.
@end

## Dropout: do not depend on one neuron
During training, switch off random values, for example 10 %. The network learns to work without any single one. In prediction, everything is on.

```python run Dropout in four lines
import numpy as np

def dropout(x, rate, training, rng):
    if not training or rate == 0:
        return x
    keep = rng.random(x.shape) >= rate
    return x * keep / (1 - rate)             # the average stays the same

rng = np.random.default_rng(0)
x = np.ones((1000, 100))
print(round(dropout(x, 0.2, True, rng).mean(), 3), dropout(x, 0.2, False, rng).mean())
```

## Convolution: the same small pattern everywhere
Move a small stencil over the image. At each place, ask: how well does this pattern fit here? An edge looks the same in every corner, so the same few weights are used everywhere.

@ladder conv2d

@dry conv2d

@trick The size formula
`(H + 2 · pad − K) // stride + 1`. Two shortcuts: kernel 3 with padding 1 keeps the size. With stride 2 it is halved.
@end

### Max pooling
Take the largest number of each window. There is nothing to learn.

```python run Max pooling in one line
import numpy as np
x = np.array([[1, 3, 2, 0], [5, 4, 1, 1], [0, 2, 9, 8], [1, 1, 7, 6]])
print(x.reshape(2, 2, 2, 2).max(axis=(1, 3)))      # (rows, 2, cols, 2): the two 2s are the window
```

## Residual connections: a way around
`x = x + layer(x)`. The layer only learns what should **change**. The gradient can flow back along the `x` without loss. This is why networks with a hundred layers can be trained at all. Every transformer block uses it twice.

```python run The gradient with and without a way around
import numpy as np
rng = np.random.default_rng(0)
mats = [rng.normal(size=(64, 64)) * 0.05 for _ in range(50)]
plain = around = np.ones(64)
for m in mats:
    plain = m.T @ plain                  # back through the layer only
    around = around + m.T @ around       # back through x + layer(x)
print(f"after 50 layers   plain: {np.abs(plain).mean():.1e}   with a way around: {np.abs(around).mean():.1e}")
```

## Common mistakes
- **Forgetting `model.eval()`.** Dropout and batch norm then behave as in training, and the same input gives different answers.
- **Batch norm with a batch of one.** The variance is 0.
- **Turning the kernel.** Deep learning libraries do not turn it.
- **Dropout without `/ (1 - rate)`.**

## Practise
{{layer_norm}} {{conv2d}}
