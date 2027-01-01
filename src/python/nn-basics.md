title: A network by hand
lead: Two matrix products with a bend in between. If you can write its forward and backward pass, you understand every larger network.
---
## The idea
A factory has two halls. In the first hall, each worker mixes the raw materials in their own way. In the second hall, the results are mixed again into the final products. If a product is bad, the complaint goes back: first to the second hall, then to the first. Each worker changes the mixture a little, in proportion to their part in the mistake.

Going forward is **prediction**. The complaint that goes back is **backpropagation**.

## Forward
```text Shapes of a small network
x        (N, D)      N rows with D numbers
w1       (D, H)      first layer
h        (N, H)      h = relu(x @ w1)
w2       (H, C)      second layer
scores   (N, C)      scores = h @ w2
```

**Why the bend?** Without `relu`, the two products are only one product: `x @ w1 @ w2 = x @ (w1 @ w2)`. Then ten layers can do no more than one. The bend makes layers useful.

| Function | Formula | Where |
|---|---|---|
| ReLU | `max(0, z)` | The standard. Very cheap |
| GELU | a soft version of ReLU | Transformers such as GPT-2 |
| SiLU | `z · sigmoid(z)` | Newer language models, in the SwiGLU layer |
| Sigmoid, tanh | S-shaped | Gates. In deep layers the gradient becomes very small |

## Backward: four rules
Call the gradient that arrives `g`. It has the shape of the output of this step.

| Step | Goes back as |
|---|---|
| `s = h @ w` | `w` gets `h.T @ g`, `h` gets `g @ w.T` |
| `h = relu(z)` | `z` gets `g * (z > 0)` |
| `s = h + b` | `b` gets `g.sum(axis=0)`, `h` gets `g` |
| softmax and cross-entropy | `scores` get `(p - one_hot) / N` |

@trick The gradient has the shape of its weight
`w2` is (H, C). You have `h` (N, H) and `g` (N, C). Only `h.T @ g` gives (H, C). So you can build most formulas from the shapes.
@end

## Worked example
@ladder mlp_gradients

@dry mlp_gradients

@say Offer the check at once
"I compare these gradients with small changes of the weights on a tiny example. That is slow, but it finds every mistake." Then write the brute force version as the test. It is already in the first tab.
@end

## The whole training
```python run Learn a circle
import numpy as np
rng = np.random.default_rng(0)
x = rng.uniform(-1, 1, (400, 2))
y = ((x ** 2).sum(1) < 0.5).astype(int)                 # inside the circle or not
w1, b1 = rng.normal(size=(2, 16)), np.zeros(16)
w2, b2 = rng.normal(size=(16, 2)) * 0.1, np.zeros(2)

for step in range(1, 2001):
    z = x @ w1 + b1                                     # forward
    h = np.maximum(0, z)
    s = h @ w2 + b2
    p = np.exp(s - s.max(1, keepdims=True))
    p /= p.sum(1, keepdims=True)
    if step in (1, 100, 2000):
        loss = -np.log(p[np.arange(400), y]).mean()
        print(step, "loss", round(loss, 3), "accuracy", (p.argmax(1) == y).mean())
    g = p.copy()                                        # backward
    g[np.arange(400), y] -= 1
    g /= 400
    gh = (g @ w2.T) * (z > 0)
    w2 -= h.T @ g                                       # learning rate 1
    b2 -= g.sum(0)
    w1 -= x.T @ gh
    b1 -= gh.sum(0)
```

The first loss is near log(2) = 0.693, as it should be for two classes and a model that knows nothing.

## Why not start with zeros?
If all weights are equal, all neurons compute the same, get the same gradient, and stay equal for ever. Random numbers make them different. Their size matters too: with too large numbers the values explode from layer to layer, with too small ones they vanish. A common rule for ReLU is a standard deviation of `sqrt(2 / number of inputs)` (He initialization).

```python run What happens to the values in 20 layers
import numpy as np
rng = np.random.default_rng(0)
for name, size in (("too small", 0.05), ("He", (2 / 256) ** 0.5), ("too large", 0.2)):
    h = rng.normal(size=(100, 256))
    for _ in range(20):
        h = np.maximum(0, h @ (rng.normal(size=(256, 256)) * size))
    print(f"{name:10} {h.std():.2e}")
```

## Common mistakes
- **Changing `w2` before you use it** for the gradient of `w1`. Compute all gradients first, then change all weights.
- **Forgetting `/ N`.**
- **Starting with zeros.**
- **A ReLU after the last layer.** Then no score can be negative.

## Practise
{{mlp_gradients}} {{backprop}}
