title: NumPy arrays
lead: ML coding rounds ask you to compute something over whole arrays without Python loops. Think in shapes, and the code becomes short.
---
## Why not a normal list?
A Python list stores addresses of separate objects. A NumPy array stores the raw numbers next to each other, all of one type, and runs its loops in compiled code.

```python run The same dot product, measured
import numpy as np, timeit
n = 1_000_000
a, b = np.random.rand(n), np.random.rand(n)
la, lb = a.tolist(), b.tolist()
slow = min(timeit.repeat(lambda: sum(x * y for x, y in zip(la, lb)), number=1, repeat=3)) * 1000
fast = min(timeit.repeat(lambda: a @ b, number=10, repeat=3)) * 100
print(f"Python loop {slow:.1f} ms    NumPy {fast:.2f} ms")
```

The exact times depend on the machine, but the gap is always large. **Vectorised** code replaces the loop by one array operation.

## Shapes come first
The **shape** says how many items each direction has. Write it as a comment on every line. This one habit prevents most NumPy bugs.

```python run Shape, axis, dtype
import numpy as np
x = np.array([[1., 2., 3.],
              [4., 5., 6.]])        # (2, 3): 2 rows, 3 columns
print(x.shape, x.dtype)
print(x.sum(axis=0))                # (3,)  one sum per column
print(x.sum(axis=1))                # (2,)  one sum per row
print(x.sum(axis=1, keepdims=True).shape)
```

@trick The axis you name is the one that disappears
`(2, 3)` summed over `axis=0` gives `(3,)`. Over `axis=1` it gives `(2,)`. So for "one value per row", name the column axis: `axis=1`.
@end

## Broadcasting
NumPy can combine arrays with different shapes. It compares the shapes **from the right**. Two sizes fit if they are equal or if one of them is 1. Missing sizes count as 1.

```text Do these shapes fit?
(4, 3)  and     (3,)      ->  (4, 3)      yes: 3 = 3
(4, 3)  and  (4, 1)       ->  (4, 3)      yes: 1 is stretched
(4, 3)  and     (4,)      ->  error       3 and 4 differ
(4, 1, 3) and (5, 3)      ->  (4, 5, 3)   yes: every pair of rows
```

**Example.** Bring each row to the length 1, as you do with embeddings:

```python run The bug and the fix
import numpy as np
x = np.array([[3., 4.], [6., 8.], [0., 5.]])     # (3, 2)
length = np.linalg.norm(x, axis=1)               # (3,)
try:
    x / length                                   # (3, 2) and (3,)
except ValueError as e:
    print("error:", e)
length = np.linalg.norm(x, axis=1, keepdims=True)   # (3, 1)
print(x / length)
```

@trick keepdims=True keeps the shape usable
After `sum`, `max` or `norm` along an axis, `keepdims=True` leaves a 1 in its place, so the result fits the original again. It is worst when the array is square: then the wrong version gives no error, only wrong numbers.
@end

## Build a new axis with None
`a[:, None]` adds a direction of size 1. It is the standard way to compare **everything with everything**:

```python run All differences between two lists
import numpy as np
a = np.array([10, 20, 30])          # (3,)
b = np.array([1, 2])                # (2,)
print(a[:, None] - b)               # (3, 1) - (2,) -> (3, 2)
```

## Select with a condition
```python run Masks, where, argsort
import numpy as np
s = np.array([0.2, 0.9, 0.5, 0.7])
print(s[s > 0.4])                   # values that pass
print((s > 0.4).sum(), (s > 0.4).mean())   # how many, and which share
print(np.where(s > 0.4, 1, 0))      # choose per element
print(np.argsort(-s)[:2])           # indexes of the 2 best
s[(s > 0.4) & (s < 0.8)] = 0        # & and brackets, not 'and'
print(s)
```

@trick Use & with brackets, not "and"
`a > 0 and a < 5` raises "The truth value of an array ... is ambiguous". Write `(a > 0) & (a < 5)`. The brackets are needed.
@end

## View or copy?
```python run A slice shares its memory
import numpy as np
a = np.arange(5)
v = a[1:4]             # a slice is a view
v[0] = 99              # so this changes a
c = a[[1, 2, 3]]       # an index list makes a copy
c[0] = -1              # so this does not
print(a)
```

This is the opposite of Python lists, where a slice is a copy. If you will change the slice, use `.copy()`.

## Worked example 1: the k most similar documents
**Task.** One query vector and N document vectors. Return the k best by **cosine similarity**, best first.

@steps
1. **Shapes.** `query` is (D,), `docs` is (N, D). The scores must be (N,).
2. **Dot products.** `docs @ query` gives (N,): one per document.
3. **Lengths.** Divide by the length of each document and of the query.
4. **Order.** `argsort` sorts from small to large, so sort the negative scores.
@end

```python run Top-k in five lines
import numpy as np

def top_k_docs(query, docs, k):
    lengths = np.linalg.norm(docs, axis=1) * np.linalg.norm(query)   # (N,)
    scores = docs @ query / np.maximum(lengths, 1e-12)               # (N,)
    return np.argsort(-scores, kind="stable")[:k]

query = np.array([1.0, 0.0])
docs = np.array([[0.0, 1.0],        # a different direction
                 [2.0, 0.0],        # the same direction, longer
                 [1.0, 1.0]])       # half way
print(top_k_docs(query, docs, 2))
```

**Follow-ups to expect:**

- **A document of only zeroes?** Its length is 0. `np.maximum(lengths, 1e-12)` avoids the division by zero.
- **Many searches on the same documents?** Bring all documents to length 1 once. After that, the dot product is the cosine similarity.

From plain loops to the version for 10 million documents:

@ladder top_k_docs

@dry top_k_docs

## Worked example 2: softmax
**Task.** Turn scores into probabilities that add up to 1. The formula is `exp(x)` divided by the sum of all `exp(x)`.

```python run The simple version breaks
import numpy as np
np.seterr(all="ignore")
simple = lambda x: np.exp(x) / np.exp(x).sum(axis=1, keepdims=True)

def softmax(x):                              # (rows, classes)
    x = x - x.max(axis=1, keepdims=True)     # the largest becomes 0
    e = np.exp(x)
    return e / e.sum(axis=1, keepdims=True)

x = np.array([[1000., 1001.]])
print("simple:", simple(x))
print("safe:  ", softmax(x).round(4))
```

`exp(1000)` is larger than the largest number that fits, so it becomes infinity. Infinity divided by infinity gives `nan`, "not a number".

@dry softmax

@trick Subtract the maximum before exp
Subtracting the same number from all scores does not change the probabilities, because it cancels at the top and bottom. The largest exponent is then 0, and `exp(0) = 1` never overflows.
@end

## Worked example 3: all distances
**Task.** Distances between N points and M centres. This is the inner step of k-means and of nearest neighbours.

```python run From two loops to none
import numpy as np
a = np.array([[0., 0.], [3., 4.]])              # (N, D) = (2, 2)
b = np.array([[0., 0.], [0., 4.], [6., 8.]])    # (M, D) = (3, 2)

diff = a[:, None, :] - b                        # (2, 1, 2) - (3, 2) -> (2, 3, 2)
dist = np.sqrt((diff ** 2).sum(axis=-1))        # (2, 3)
print(dist)
print("nearest centre:", dist.argmin(axis=1))   # (2,)
```

Compare the versions. The step from "better" to "best" is about memory and not about time:

@ladder pairwise_distances

@dry pairwise_distances

## Common mistakes
| Mistake | Fix |
|---|---|
| `(3,)` where you need `(3, 1)` | `x[:, None]` or `keepdims=True` |
| `*` for a matrix product | `@`. The star multiplies element by element |
| Whole-number array cuts off decimals | `np.zeros(3)` is float, `np.array([0, 0])` is int |
| `a == b` for decimals | `np.allclose(a, b)` |
| Growing with `np.append` in a loop | collect in a list, then `np.array(list)` |

@say How to talk while you write NumPy
"The query is D, the documents are N by D, so this product gives N scores." When you say the shape of each line, the interviewer can follow, and you find your own mistakes.
@end

## Practise
{{top_k_docs}} {{softmax}} {{pairwise_distances}}
