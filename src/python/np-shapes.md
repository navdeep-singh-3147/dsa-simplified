title: Reshape, transpose, einsum
lead: Most bugs in ML code are wrong shapes. Three tools move the axes around: reshape cuts, transpose turns, einsum names them.
---
## Reshape only cuts
An array is one long row of numbers in memory. The shape tells NumPy where to cut it. `reshape` changes the cuts, not the order.

```python run Cut the same 12 numbers in different ways
import numpy as np
x = np.arange(12)
print(x.reshape(3, 4))
print(x.reshape(2, 2, 3).shape, x.reshape(-1, 6).shape)    # -1: work it out yourself
```

## Transpose turns
`x.T` turns rows into columns. With more than two axes, `x.transpose(0, 2, 1)` gives the new order of the old axes, and `np.swapaxes(x, 1, 2)` swaps two of them.

@trick Reshape when you split or join axes, transpose when you reorder them
If you use `reshape` to swap two axes, the shape is right and every number is in the wrong place. No error appears. This is the classic bug in multi-head attention.
@end

```python run The silent bug
import numpy as np
x = np.array([["a1", "a2"], ["b1", "b2"], ["c1", "c2"]])    # (3 tokens, 2 heads)
print("transpose:", x.T.tolist())                           # per head: correct
print("reshape:  ", x.reshape(2, 3).tolist())               # same shape, mixed up
```

## Split a vector into heads, step by step
Multi-head attention cuts each vector of D numbers into H parts. This example appears in almost every transformer interview.

@steps
1. **Start:** (T, D), for example 3 tokens with 4 numbers.
2. **Split the last axis:** `reshape(T, H, D // H)` gives (3, 2, 2). Each token has 2 heads with 2 numbers.
3. **Move the heads to the front:** `transpose(1, 0, 2)` gives (2, 3, 2). Now each head has its own small table of tokens.
4. **Back again:** the same transpose, then `reshape(T, D)`.
@end

```python run There and back
import numpy as np
T, D, H = 3, 4, 2
x = np.arange(T * D).reshape(T, D)
heads = x.reshape(T, H, D // H).transpose(1, 0, 2)
print("head 0:\n", heads[0])
back = heads.transpose(1, 0, 2).reshape(T, D)
print("same again:", (back == x).all())
```

## einsum: give the axes names
`einsum` describes a product with letters. The rule is short:

- Each input gets one letter for each axis.
- The same letter means: these axes go together.
- A letter that is **not** in the output is summed.

| You want | einsum | Without it |
|---|---|---|
| Matrix product | `"ij,jk->ik"` | `a @ b` |
| Dot product of each pair of rows | `"nd,nd->n"` | `(a * b).sum(1)` |
| Every row with every row | `"nd,md->nm"` | `a @ b.T` |
| Sum of each row | `"ij->i"` | `a.sum(1)` |
| Attention scores with a batch and heads | `"bhqd,bhkd->bhqk"` | `q @ k.swapaxes(-1, -2)` |

```python run Read it from left to right
import numpy as np
q = np.random.rand(2, 4, 5, 8)        # batch, heads, queries, numbers
k = np.random.rand(2, 4, 7, 8)        # batch, heads, keys, numbers
s = np.einsum("bhqd,bhkd->bhqk", q, k)
print(s.shape, np.allclose(s, q @ k.swapaxes(-1, -2)))
```

@trick @ works on the last two axes
`a @ b` with more than two axes does one matrix product for each batch. So (B, H, Q, D) @ (B, H, D, K) gives (B, H, Q, K). You do not need a loop over batches or heads.
@end

## Puzzle: what is the shape?
Interviewers like short questions like these. Say the answer before you look.

```python run Six small puzzles
import numpy as np
a, b = np.ones((5, 1, 3)), np.ones((4, 3))
print("1:", (a + b).shape)
print("2:", (a @ b.T).shape)
print("3:", a.squeeze(1).shape)
print("4:", b[:, [0, 2]].shape)
print("5:", b[b > 0].shape)
print("6:", np.stack([b, b]).shape, np.concatenate([b, b]).shape)
```

1. Compare from the right: 3 and 3, 1 and 4, 5 and nothing. So (5, 4, 3).
2. (5, 1, 3) @ (3, 4) is one product for each of the 5 blocks: (5, 1, 4).
3. `squeeze` removes an axis of size 1.
4. A list of indexes selects two columns.
5. A mask always gives a flat array.
6. `stack` makes a **new** axis, `concatenate` extends an existing one.

## Common mistakes
- **`reshape` in place of `transpose`.** See above.
- **`reshape` after `transpose` in PyTorch:** `view` fails, because the memory is not in order any more. Use `.reshape(...)` or `.contiguous().view(...)`.
- **(N,) in place of (N, 1).** A flat array has no direction. `x.T` does nothing to it.
- **`squeeze()` without an axis.** With a batch of one, it also removes the batch.

## Practise
{{pairwise_distances}} {{group_means}}
