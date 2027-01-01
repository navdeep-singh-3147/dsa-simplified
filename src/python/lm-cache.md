title: KV cache and smaller weights
lead: How to generate fast. Do not compute the same thing twice, and store numbers in fewer bits.
---
## The idea of the cache
You read a long report and take notes. For each new page, you do not read everything again from page 1. You read the new page and look at your notes.

During generation, one token is added at a time. The `k` and `v` of the old tokens never change, because no token can see the future. So keep them.

```text Work for token number t
without a cache     compute t rows again, t x t scores         t²
with a cache        compute 1 row, 1 x t scores                t
```

## Worked example 1: the cache
@ladder kv_cache

@dry kv_cache

@trick The best test: both ways must agree
Run the full attention over the whole text, and the cached one token by token. The results must be equal. Say this first, then write the cache.
@end

### How much faster is it?
```python run 400 tokens, with and without a cache
import numpy as np, time
rng = np.random.default_rng(0)
d, n = 64, 400
x = rng.normal(size=(n, d))

def full(x):
    s = x @ x.T / np.sqrt(d)
    s[np.triu_indices(len(x), 1)] = -np.inf
    e = np.exp(s - s.max(1, keepdims=True))
    return (e / e.sum(1, keepdims=True) @ x)[-1]

a = time.perf_counter()
slow = [full(x[:t + 1]) for t in range(n)]
b = time.perf_counter()
k = np.empty((n, d))                              # reserve the full length once
fast = []
for t in range(n):
    k[t] = x[t]                                   # write, do not grow
    s = k[:t + 1] @ x[t] / np.sqrt(d)
    e = np.exp(s - s.max())
    fast.append(e / e.sum() @ k[:t + 1])
c = time.perf_counter()
print("same result:", np.allclose(slow, fast), "  more than 10 times faster:", b - a > 10 * (c - b))
```

The gap grows with the length of the text.

@trick Reserve the full length
`np.concatenate` in every step copies the whole cache. Create the array with the maximum length once, and only write into it.
@end

## Two phases
| Phase | What happens | Limit |
|---|---|---|
| **Prefill** | The whole question goes through the model at once and fills the cache. Here you need the mask | Computing power |
| **Decode** | One token at a time. No mask | Memory speed |

That is why the first token takes longer, and why both times are measured separately.

## Memory of the cache
`2 · layers · heads for k and v · size of a head · tokens · bytes`. It grows with every token and every user. Ways to make it smaller: [grouped queries](#lm-heads), fewer bits, a window of the last tokens, or sharing the cache of an equal beginning.

## Worked example 2: weights in 8 bits
A weight needs 4 bytes, or 2 in half precision. With 8 bits it needs only 1. Think of a ruler: 255 marks between the smallest and the largest value. Each weight moves to the nearest mark.

@ladder quantize

@dry quantize

@trick One scale for each row
A single large value would make the steps for all other numbers large. With one scale per row, it only hurts its own row.
@end

```python run One outlier, two ways
import numpy as np
rng = np.random.default_rng(0)
w = rng.normal(size=(64, 64)) * 0.1
w[3, 5] = 8.0                                                   # one very large weight
def error(scale):
    return np.abs(np.clip(np.round(w / scale), -127, 127) * scale - w).mean()
print("one scale for all:  ", round(error(np.abs(w).max() / 127), 5))
print("one scale per row:  ", round(error(np.abs(w).max(1, keepdims=True) / 127), 5))
```

@say "The model should answer twice as fast. What do you do?"
"First I measure: is the first token slow, or the speed after it? For a slow first token, I share the cache of the common beginning. For slow generation, I use smaller weights, larger batches, and a small model that guesses several tokens which the large one checks (speculative decoding)."
@end

## Common mistakes
- **Positions that start at 0 again.** See [RoPE](#lm-position).
- **A mask in the decode phase** with the wrong shape. It is (1, t + 1) and not (T, T), or not needed at all.
- **Growing arrays** in every step.
- **Forgetting to empty the cache** between two texts.

## Practise
{{kv_cache}} {{quantize}}
