title: Attention
lead: Every token asks a question, and every earlier token answers as loudly as it fits. Seven lines of code, and the most asked task for LLM roles.
---
## The idea
You are at a party and look for somebody who knows about Japan.

- Your **query** (q) is what you are looking for: "Japan".
- Everybody wears a badge, the **key** (k): "travel", "cooking", "football".
- What a person tells you is the **value** (v).

You listen to everybody at the same time, but louder to those whose badge fits your question. What you take home is a **weighted average** of all stories.

## The formula in four steps
@steps
1. **Scores:** `q @ k.T`. How well does each question fit each badge?
2. **Scale:** divide by `sqrt(D)`.
3. **Mask, then softmax:** hide the future, and turn each row into weights that add up to 1.
4. **Average:** `weights @ v`.
@end

```text The score table for "the cat sat", after the mask
          the   cat   sat
the        ok    -     -          the first token sees only itself
cat        ok    ok    -
sat        ok    ok    ok         the last one sees everything
```

## Worked example
@ladder causal_attention

@dry causal_attention

@trick Minus infinity before the softmax
`exp(-inf)` is exactly 0, and the rest still adds up to 1. This one trick works for every kind of mask: the future, padding, or tokens that are not allowed.
@end

@trick Test the mask by changing the future
Change the last token and compute again. All earlier rows must stay **exactly** the same. This test takes two lines and finds every mask bug.
@end

```python run The two lines
import numpy as np

def attention(q, k, v):
    s = q @ k.T / np.sqrt(q.shape[1])
    s[np.triu_indices(len(s), 1)] = -np.inf
    e = np.exp(s - s.max(1, keepdims=True))
    return e / e.sum(1, keepdims=True) @ v

rng = np.random.default_rng(0)
x = rng.normal(size=(5, 4))
y = x.copy()
y[-1] += 10                                                  # a different last token
print(np.allclose(attention(x, x, x)[:-1], attention(y, y, y)[:-1]))
```

## Why divide by √D?
The dot product of two random vectors with D numbers has a spread of about √D. For D = 512, scores of ±20 are normal. Then the softmax gives almost 100 % to one token, and the gradient for all others is almost 0.

```python run With and without the scale
import numpy as np
rng = np.random.default_rng(0)
q, k = rng.normal(size=(1, 512)), rng.normal(size=(8, 512))
def softmax(x):
    e = np.exp(x - x.max())
    return (e / e.sum()).round(3)
s = (q @ k.T)[0]
print("without:", softmax(s))
print("with:   ", softmax(s / np.sqrt(512)))
```

## Padding
Texts in a batch have different lengths, so the short ones are filled up. Nobody may look at the filler. Use the same trick for the **columns**:

```python run Both masks together
import numpy as np
real = np.array([1, 1, 1, 0])                                # the last token is padding
t = len(real)
ok = np.tril(np.ones((t, t), dtype=bool)) & (real == 1)      # not the future, and a real token
print(ok.astype(int))
```

Be careful: with padding on the **left**, the first rows see nothing. All scores are minus infinity, and the softmax gives `nan`. Let each token at least see itself.

## Self-attention or cross-attention?
In **self-attention**, q, k and v come from the same text. In **cross-attention**, the questions come from one place and the answers from another, for example from an image or from a text to translate. The code is the same: `q` is (Q, D), `k` and `v` are (K, D), and there is no causal mask.

@say When they ask "what does it cost?"
"T² · D for the scores. Twice as much text costs four times as much, and the table needs T² memory. Flash attention computes the same result in blocks without storing the whole table. Other methods only look at a window of the last tokens."
@end

## Common mistakes
- **The mask after the softmax.**
- **Softmax over the wrong axis.** Each **row** must add up to 1.
- **`triu` without the 1.** Then a token cannot see itself, and the first row becomes `nan`.
- **Forgetting the scale.** No error, but slow learning.

## Practise
{{causal_attention}} {{softmax}}
