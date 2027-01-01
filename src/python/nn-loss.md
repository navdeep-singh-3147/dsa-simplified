title: Losses
lead: The loss tells the model what "wrong" means. Cross-entropy is the one you must be able to write without thinking.
---
## Cross-entropy: how surprised are you?
A weather app says "90 % sunshine". If the sun shines, you are not surprised. If it rains, you are very surprised. Cross-entropy measures this surprise: `-log(probability of what really happened)`.

| Probability of the right answer | Loss |
|---|---|
| 1.0 | 0 |
| 0.9 | 0.11 |
| 0.5 | 0.69 |
| 0.1 | 2.30 |
| 0.001 | 6.91 |

A confident wrong answer is punished very hard. That is what you want.

@ladder cross_entropy

@dry cross_entropy

@trick Join log and softmax
`log(softmax(x)) = x - max - log(sum(exp(x - max)))`. Never compute the softmax first and then take the logarithm. A probability of 0 would give infinity. In PyTorch, `cross_entropy` wants the **raw scores**. Giving it probabilities is a very common bug.
@end

## The gradient is short
For the scores, it is **probability minus target**. If the model gives 0.7 to the right class, this class gets −0.3: "a bit more, please". The others get their probability: "less of this".

## Losses you should know
| Loss | Formula | For |
|---|---|---|
| Mean squared error | `((p - y) ** 2).mean()` | Numbers |
| Cross-entropy | `-log(p[right])` | One of many classes, and the next token |
| Binary cross-entropy | `-(y·log p + (1-y)·log(1-p))` | Yes or no, several labels at once |
| KL divergence | `sum(p · log(p / q))` | A small model learns from a large one |
| Contrastive (InfoNCE) | cross-entropy over similarities | Embedding models |

```python run Contrastive loss: which text belongs to which question?
import numpy as np

def info_nce(q, d, temperature=0.1):
    """Row i of q belongs to row i of d. All other rows of the batch are wrong answers."""
    q = q / np.linalg.norm(q, axis=1, keepdims=True)
    d = d / np.linalg.norm(d, axis=1, keepdims=True)
    s = q @ d.T / temperature                            # (N, N): every question with every text
    s = s - s.max(1, keepdims=True)
    logp = s - np.log(np.exp(s).sum(1, keepdims=True))
    return -np.diag(logp).mean()                         # the right answer is on the diagonal

rng = np.random.default_rng(0)
q = rng.normal(size=(4, 8))
print("good pairs  ", round(info_nce(q, q + 0.1 * rng.normal(size=(4, 8))), 3))
print("random pairs", round(info_nce(q, rng.normal(size=(4, 8))), 3))
```

This is how embedding models for search are trained. It is only cross-entropy with the targets 0, 1, 2, ...

@trick The diagonal is the answer
In a batch of pairs, the right partner of row i is column i. So `targets = np.arange(N)`, and you can use your normal cross-entropy.
@end

## Common mistakes
- **Softmax before `cross_entropy` in PyTorch.** The softmax is then done twice, and the model learns slowly.
- **Counting the padding.** Use the target −100 and divide by the rows that count.
- **The mean of means.** With batches of different length, add up the losses and the counts separately.

## Practise
{{cross_entropy}} {{softmax}}
