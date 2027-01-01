title: Optimizers and learning rates
lead: The gradient says in which direction to go. The optimizer decides how far.
---
## From SGD to Adam in three steps
@steps
1. **SGD:** `w -= lr * g`. Simple. All weights get the same step size, and it swings in narrow valleys.
2. **Momentum:** `v = 0.9 * v + g`, `w -= lr * v`. Like a ball that rolls. Swings cancel, and steady directions grow.
3. **Adam:** momentum, and each weight also gets its own step size, from the average size of its gradients.
@end

```python run The same valley, and one where all gradients are 100 times smaller
import numpy as np

def run(kind, size, steps=200):
    w, m, v = np.array([5., 5.]), np.zeros(2), np.zeros(2)
    for t in range(1, steps + 1):
        g = size * np.array([0.2 * w[0], 20 * w[1]])      # flat in one direction, steep in the other
        if kind == "sgd":
            w = w - 0.09 * g
        elif kind == "momentum":
            m = 0.8 * m + g
            w = w - 0.05 * m
        else:
            m, v = 0.9 * m + 0.1 * g, 0.999 * v + 0.001 * g * g
            w = w - 0.1 * (m / (1 - 0.9 ** t)) / (np.sqrt(v / (1 - 0.999 ** t)) + 1e-8)
    return np.abs(w).max()                                # distance to the best point, 0 is perfect

for kind in ("sgd", "momentum", "adam"):
    print(f"{kind:9} normal: {run(kind, 1):.3f}   small gradients: {run(kind, 0.01):.3f}")
```

Momentum helps in the narrow valley. But when the gradients become smaller, SGD and momentum hardly move, and you would need a new learning rate. Adam divides by the size of the gradients, so nothing changes for it.

## Worked example 1: Adam
@ladder adam

@dry adam

@trick Three things people forget
The correction of the start, `t` beginning with 1, and `eps` **outside** of the root. Say them aloud while you write.
@end

## Worked example 2: a schedule
@ladder lr_at

@dry lr_at

## Cut large gradients
Sometimes one batch gives a huge gradient, and one step destroys the model. So limit the common length of all gradients, mostly to 1. This is called gradient clipping. You write it in the [drills](#nn-drills).

## A batch that does not fit into memory
Split it. Compute the gradients of four small batches, add them up, and make one step. This is **gradient accumulation**.

```python run Four small batches give the same step as a large one
import numpy as np
rng = np.random.default_rng(0)
x, y, w = rng.random((8, 3)), rng.random(8), rng.random(3)
grad = lambda a, b: 2 / len(a) * a.T @ (a @ w - b)
large = grad(x, y)
small = sum(grad(x[i:i + 2], y[i:i + 2]) / 4 for i in range(0, 8, 2))      # divide by the number of parts
print(np.allclose(large, small))
```

@trick Divide by the number of parts
Without `/ 4`, the step is four times too large. In PyTorch: `(loss / parts).backward()`, and only after the last part `step()` and `zero_grad()`.
@end

@say "The loss does not fall. What do you do with the learning rate?"
"I try 10 times smaller and 10 times larger on a small part of the data. If the loss explodes, it was too large. If it falls very slowly, too small. If nothing helps, it is a bug and not the learning rate." Then go to [debug a training run](#nn-debug).
@end

## Common mistakes
- **Weight decay inside the gradient with Adam.** It is then scaled too. AdamW applies it directly to the weights.
- **A new optimizer in each step.** Its memory is lost.
- **Calling the schedule once per epoch** when it counts in steps.

## Practise
{{adam}} {{lr_at}}
