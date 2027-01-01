title: Replace the loop
lead: "Now without Python loops" is the most common follow-up in an ML coding round. There are only about eight loops to replace.
---
## The idea
Do not think "for each row, do this". Think "which array holds the answer for **all** rows, and how do I build it from the others?". Write the shape of the result first. Then look for the operation that gives it.

## The eight loops
| The loop does | Use | Example |
|---|---|---|
| Something with each number | the operation itself | `x * 2 + 1`, `np.exp(x)` |
| `if` for each number | `np.where`, or a mask | `np.where(x > 0, x, 0)` |
| Add up, largest, mean | `sum`, `max`, `mean` with `axis` | `x.mean(axis=0)` |
| Take one number from each row | two index lists | `x[np.arange(n), idx]` |
| Count labels | `np.bincount` | `np.bincount(labels, minlength=k)` |
| Add up by group | `np.add.at` | `np.add.at(sums, labels, x)` |
| Every pair | a new axis, or `@` | `a[:, None] - b` |
| Running sum | `np.cumsum` | `np.cumsum(x)` |

```python run Four of them, next to the loop
import numpy as np
x = np.array([[3., 9., 1.], [4., 2., 8.]])
idx = np.array([1, 2])
print(x[np.arange(2), idx], [x[i][idx[i]] for i in range(2)])          # one per row
print(np.where(x > 2, x, 0))                                           # if for each number
print(np.bincount(np.array([0, 2, 2, 1, 2]), minlength=4))             # count labels
print(np.cumsum([1, 2, 3, 4]))                                         # running sum
```

@trick Say the shape of the answer first
"I want one mean for each of the k groups with D numbers, so (k, D)." With this sentence, half of the solution is clear: you need an array of zeros with this shape, and something that adds into it.
@end

## Worked example 1: the mean of each group
@ladder group_means

@dry group_means

@trick np.add.at counts doubles
`a[idx] += 1` adds only once if an index appears twice. `np.add.at(a, idx, 1)` adds every time.
@end

## Worked example 2: remove overlapping boxes
This is the standard question for vision roles. First the overlap of two boxes, then the loop over the best ones.

```text Overlap (IoU) of two boxes
left  = the larger of both left sides          width  = right - left, at least 0
right = the smaller of both right sides        height = the same for top and bottom

IoU = shared area / (area A + area B - shared area)
```

@ladder nms

@dry nms

@trick A loop can be fine
NMS keeps its `while`, because each round depends on the one before. But inside the round there is no loop. Say it: "This loop runs once per kept box, so only a few times." Not every loop has to go.
@end

## Rolling windows
**Task.** The mean of every window of 3. A running sum does it without a loop, as in [prefix sums](#prefix-sums).

```python run Mean of each window
import numpy as np
x = np.array([1., 2., 6., 4., 5.])
k = 3
s = np.concatenate([[0], np.cumsum(x)])
print((s[k:] - s[:-k]) / k)
w = np.lib.stride_tricks.sliding_window_view(x, k)       # (3, 3): a view, no copy
print(w.mean(axis=1), w.max(axis=1))
```

## When is a loop better?
- **Each step needs the result of the one before**, as in gradient descent or text generation.
- **The array with all pairs does not fit into memory.** Then work in blocks: a loop over blocks of 1,000 rows, with NumPy inside.

```python run Work in blocks
import numpy as np

def nearest(a, b, block=1000):
    """Index of the nearest row of b for each row of a, without the full distance matrix."""
    out = []
    bb = (b ** 2).sum(1)
    for i in range(0, len(a), block):
        q = a[i:i + block]
        d = (q ** 2).sum(1)[:, None] + bb - 2 * q @ b.T
        out.append(d.argmin(axis=1))
    return np.concatenate(out)

rng = np.random.default_rng(0)
a, b = rng.random((5000, 16)), rng.random((300, 16))
print(nearest(a, b)[:5], nearest(a, b).shape)
```

@say The answer to "what if it does not fit into memory?"
"I keep the same code, but I call it for blocks of rows. The time stays the same, and the memory falls from N · M to block · M."
@end

## Common mistakes
- **`np.vectorize`.** It is only a Python loop with a nicer name. It is not faster.
- **`for row in x`** with a large array. Each row becomes a Python object.
- **Masks with a changing length.** `x[mask]` is flat, so the rows are lost. Use `np.where` if the shape must stay.

## Practise
{{group_means}} {{nms}} {{pairwise_distances}}
