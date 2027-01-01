title: Positions and RoPE
lead: Attention does not know the order of the words. "Dog bites man" and "man bites dog" are the same to it, until you tell it the positions.
---
## The problem
Attention is a weighted average. An average does not care about the order.

```python run Mix up the words, and the result is the same
import numpy as np
rng = np.random.default_rng(0)
x = rng.normal(size=(4, 6))                       # four tokens, no mask

def last(x):
    s = x @ x[-1] / np.sqrt(6)
    e = np.exp(s - s.max())
    return e / e.sum() @ x

mixed = x[[2, 0, 1, 3]]                           # the first three in another order
print(np.allclose(last(x), last(mixed)))
```

## Three solutions
| Way | Idea | Used in |
|---|---|---|
| Learned | A table with one vector for each position, added to the token | GPT-2, BERT |
| Sine and cosine | Fixed waves with different speeds, added to the token | The first transformer |
| **RoPE** | Turn `q` and `k` by an angle that grows with the position | Most newer language models |

## RoPE: clocks with different speeds
Take the vector in pairs of numbers. Each pair is a hand of a clock. At position 0 no hand has moved. With each position, every hand turns a bit: the first pair fast, the last one very slowly.

Now compare two tokens. What counts is the **angle between** their hands. And this depends only on how far apart they are, not on where they stand.

@ladder rope

@dry rope

@trick Two quick tests
Position 0 must not change anything. And the length of each vector must stay the same, because turning does not stretch. Both tests are one line each.
@end

```python run Only the distance counts
import numpy as np

def rope(x, start):
    d = x.shape[-1]
    t = np.arange(start, start + len(x))[:, None] * 10000.0 ** (-np.arange(0, d, 2) / d)
    a, b, out = x[:, 0::2], x[:, 1::2], np.empty_like(x)
    out[:, 0::2], out[:, 1::2] = a * np.cos(t) - b * np.sin(t), a * np.sin(t) + b * np.cos(t)
    return out

rng = np.random.default_rng(0)
q, k = rng.normal(size=(1, 8)), rng.normal(size=(1, 8))
for i, j in ((3, 1), (53, 51), (53, 1)):
    print(f"positions {i:2} and {j:2}:", round((rope(q, i) @ rope(k, j).T).item(), 4))
```

@trick With a cache, the position goes on
The new token is at position `len(cache)`, not at 0. That is why `rope` has the argument `start`. This is the first question after you add a KV cache.
@end

## Where does it go in the code?
```python Inside multi-head attention, after the split
q, k, v = split(x @ wq), split(x @ wk), split(x @ wv)
q, k = rope(q, start), rope(k, start)          # not v
```

Only `q` and `k` are turned, because only they decide who looks at whom. The value is the information itself.

@say "Why RoPE and not a learned table?"
"A table has a fixed length. At position 1,025 a table with 1,024 rows has nothing to say. RoPE has no table, it only depends on the distance, and it needs no weights. For much longer texts, one can slow down the clocks, which is what position scaling does."
@end

## Common mistakes
- **Turning `v` too.**
- **Starting at 0** for each new token with a cache.
- **Mixing the two conventions** for the pairs: neighbours, or first half with second half.
- **Applying it before the split.** The pairs belong to one head.

## Practise
{{rope}}
