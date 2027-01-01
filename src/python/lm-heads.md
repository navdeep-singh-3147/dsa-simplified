title: Several heads
lead: One head can look for one thing. With eight small ones, the model can look for eight things at the same cost.
---
## The idea
In place of one person who reads a report, you ask eight. One looks only at the numbers, one at the names, one at the dates. Each has less time, but together they see more. At the end, one editor joins their notes: that is the matrix `wo`.

## The shapes are the whole task
```text From one vector to heads and back
x                     (B, T, D)
q = x @ wq            (B, T, D)
reshape               (B, T, H, D/H)
transpose(0,2,1,3)    (B, H, T, D/H)        each head has its own table of tokens
q @ k^T               (B, H, T, T)
weights @ v           (B, H, T, D/H)
transpose(0,2,1,3)    (B, T, H, D/H)        first back,
reshape               (B, T, D)             then join
@ wo                  (B, T, D)
```

## Worked example
@ladder multi_head

@dry multi_head

@trick Split with reshape, move with transpose
Two steps, always in this order. And on the way back: transpose first, then reshape. If you can say this, you avoid the most frequent bug of the whole topic.
@end

@trick The test with one head
With `heads=1` and identity matrices, the result must be the same as your simple attention. So write the simple function first. Then it is your test for the difficult one.
@end

## Follow-up: grouped queries (GQA)
The [cache](#lm-cache) stores `k` and `v` for each head. That is a lot of memory. So let several heads **share** one `k` and one `v`: 32 heads for the questions, but only 8 for the keys and values.

```python run Grouped-query attention
import numpy as np

def softmax(s):
    e = np.exp(s - s.max(-1, keepdims=True))
    return e / e.sum(-1, keepdims=True)

def grouped(x, wq, wk, wv, wo, heads, groups):
    """wq is (D, D). wk and wv are only (D, groups * n), with n = D / heads."""
    b, t, d = x.shape
    n = d // heads
    q = (x @ wq).reshape(b, t, heads, n).transpose(0, 2, 1, 3)
    k = (x @ wk).reshape(b, t, groups, n).transpose(0, 2, 1, 3)
    v = (x @ wv).reshape(b, t, groups, n).transpose(0, 2, 1, 3)
    k, v = (np.repeat(a, heads // groups, axis=1) for a in (k, v))      # each group serves several heads
    s = q @ k.transpose(0, 1, 3, 2) / np.sqrt(n)
    s = np.where(np.triu(np.ones((t, t), dtype=bool), 1), -np.inf, s)
    return (softmax(s) @ v).transpose(0, 2, 1, 3).reshape(b, t, d) @ wo

rng = np.random.default_rng(0)
d, heads = 16, 8
x = rng.normal(size=(2, 5, d))
for groups in (8, 2, 1):
    k = groups * d // heads
    out = grouped(x, rng.normal(size=(d, d)), rng.normal(size=(d, k)), rng.normal(size=(d, k)), np.eye(d), heads, groups)
    print(f"{groups} groups   result {out.shape}   numbers in the cache per token: {2 * k}")
```

| Groups | Name | Cache |
|---|---|---|
| as many as heads | multi-head | 100 % |
| fewer, such as 8 of 32 | grouped-query | 25 % |
| 1 | multi-query | 3 % |

@trick Only three lines change
Smaller `wk` and `wv`, a reshape with `groups`, and one `np.repeat`. If you say this before you type, the interviewer sees that you understand it.
@end

## Common mistakes
- **`reshape(B, H, T, n)` directly.** The shape is right, the content is mixed.
- **Dividing by √D** in place of √(D / H).
- **Forgetting `wo`**, or the transpose before the last reshape.
- **PyTorch:** `.view()` after `.transpose()` fails. Use `.reshape()`.

## Practise
{{multi_head}} {{causal_attention}}
