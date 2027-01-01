title: Linear and logistic regression
lead: Predict, compare, move the weights. These three lines are the heart of almost every model, including the largest language models.
---
## The idea
You stand on a hill in thick fog and want to go down. You cannot see the valley, but you feel the slope under your feet. So you take a small step downhill, feel again, and repeat. This is **gradient descent**. The height is the error of your model, and the place where you stand is the weights.

## The three lines
```python The training loop of every model
for step in range(steps):
    error = predict(x, w) - y            # 1. predict and compare
    grad = x.T @ error / len(x)          # 2. the slope for each weight
    w = w - lr * grad                    # 3. a small step downhill
```

**Why `x.T @ error`?** A weight is guilty of an error only as much as its feature was large. If the feature of a row is 0, its weight did not influence this row at all. So: error times feature, added up over all rows.

## Worked example 1: linear regression
@ladder fit_linear

@dry fit_linear

@trick The gradient has the shape of the weights
`w` is (D,), so its gradient must be (D,). From `x` (N, D) and `error` (N,) there is only one way: `x.T @ error`. Shapes give you the formula back when you have forgotten it.
@end

## Worked example 2: logistic regression
Now the answer is yes or no. The line can give any number, but a probability must be between 0 and 1. The **sigmoid** bends the line into this range.

@ladder fit_logistic

@dry fit_logistic

@trick Limit z before exp
`exp(-z)` overflows if z is below about −700. `np.clip(z, -500, 500)` prevents the warning. In PyTorch, use `BCEWithLogitsLoss`, which takes the raw number z and does this inside.
@end

## Go deeper
### Regularization
Large weights mean that the model depends strongly on single features. Add a penalty to the loss, and the weights stay small.

| Name | Penalty | Extra line in the gradient | Effect |
|---|---|---|---|
| L2 (ridge) | `l2 * (w ** 2).sum()` | `+ 2 * l2 * w` | All weights become smaller |
| L1 (lasso) | `l1 * abs(w).sum()` | `+ l1 * np.sign(w)` | Many weights become exactly 0 |

Do not put a penalty on `b`. It only moves the whole line.

### Mini-batches
With a million rows, one step over all of them is slow. Take a random part of 32 or 256 rows for each step. The direction is a bit noisy, but you make thousands of steps in the same time.

```python run Training with mini-batches
import numpy as np
rng = np.random.default_rng(0)
x = rng.random((1000, 2))
y = x @ np.array([3., -2.]) + 0.5                       # the answer we want to find again
w, b = np.zeros(2), 0.0
for epoch in range(60):
    order = rng.permutation(len(x))                     # a new order in each round
    for i in range(0, len(x), 50):
        part = order[i:i + 50]
        e = x[part] @ w + b - y[part]
        w -= 0.5 * 2 / len(part) * x[part].T @ e
        b -= 0.5 * 2 * e.mean()
print(w.round(3), round(b, 3))
```

### Boosting: learn from the mistakes
**Gradient boosting** adds many tiny models. Each one learns what the sum of the others still gets wrong. With trees that ask only one question, it fits into a few lines:

```python run Gradient boosting with one-question trees
import numpy as np

def best_stump(x, r):
    """One feature: the threshold that leaves the smallest squared error."""
    best = None
    for t in np.unique(x)[:-1]:
        left, right = r[x <= t], r[x > t]
        loss = ((left - left.mean()) ** 2).sum() + ((right - right.mean()) ** 2).sum()
        if best is None or loss < best[0]:
            best = (loss, t, left.mean(), right.mean())
    return best[1:]

x = np.arange(8.)
y = np.array([1., 1., 1., 5., 5., 5., 2., 2.])
p = np.full(8, y.mean())
for step in range(1, 41):
    t, a, b = best_stump(x, y - p)                      # learn what is still missing
    p += 0.5 * np.where(x <= t, a, b)                   # add only a half of it
    if step in (1, 5, 40):
        print(step, "error", round(((y - p) ** 2).mean(), 3))
```

XGBoost and LightGBM are this idea with deeper trees, regularization and many tricks for speed.

@say "Why not use the closed solution?"
"For a few hundred features I would. It is exact and needs no learning rate. But it costs D³, it needs all data in memory, and it works only for squared error. Gradient descent works for every loss and in small batches."
@end

## Common mistakes
- **`w += lr * grad`.** That goes uphill.
- **Features with very different sizes.** One learning rate cannot fit all of them. [Standardize](#ml-data) first.
- **y with the shape (N, 1) and a prediction with (N,).** The difference becomes (N, N) without an error.
- **Forgetting `/ N`.** Then the best learning rate depends on the number of rows.

## Practise
{{fit_linear}} {{fit_logistic}}
