title: K-means and nearest neighbours
lead: Both need only one thing: distances between vectors. That makes them the most popular warm-up questions, and the base of vector search.
---
## The idea
**K-means** finds groups without labels. Put k flags on a map. Every house belongs to the nearest flag. Then move each flag to the middle of its houses. Some houses are now closer to another flag, so repeat.

**K nearest neighbours** (k-NN) answers with a vote. What is this new animal? Look at the five most similar ones that you know, and take the most frequent name.

## Worked example 1: k-means
@ladder kmeans

@dry kmeans

@trick Two steps, two names
Call them **assign** and **update**, and say these words. Assign is `argmin` over a distance matrix, update is the [mean of each group](#np-loops). Both parts are short NumPy problems that you know already.
@end

### A better start: k-means++
A bad start gives bad groups. K-means++ chooses each new centre with a chance that grows with the squared distance to the centres that exist. So centres start far apart.

```python run k-means++ and the loss
import numpy as np

def plus_plus(x, k, rng):
    centres = [x[rng.integers(len(x))]]
    while len(centres) < k:
        d = ((x[:, None] - np.array(centres)) ** 2).sum(-1).min(axis=1)     # to the nearest centre
        centres.append(x[rng.choice(len(x), p=d / d.sum())])
    return np.array(centres)

rng = np.random.default_rng(1)
x = np.concatenate([rng.normal(c, 0.3, (50, 2)) for c in ((0, 0), (5, 0), (0, 5))])
c = plus_plus(x, 3, rng)
for step in range(4):
    d = ((x[:, None] - c) ** 2).sum(-1)
    labels = d.argmin(1)
    print("loss", round(d.min(1).sum(), 2))                     # never grows
    c = np.array([x[labels == g].mean(0) for g in range(3)])
print(c.round(1))
```

**How do you choose k?** Draw the loss for k = 1, 2, 3, ... and look for the point where it stops falling fast. Or use what you need: "we have five sales teams, so five groups".

## Worked example 2: nearest neighbours
@ladder knn_predict

@dry knn_predict

@trick The root is not needed
If you only compare distances, leave out the square root. The order stays the same.
@end

## From here to vector search
A vector database is k-NN for millions of vectors. Comparing with every one is exact but slow. Two common shortcuts use what you have just written:

| Index | Idea | Uses |
|---|---|---|
| IVF | Put the vectors into groups with k-means. Search only in the few nearest groups | assign, then k-NN |
| HNSW | Each vector knows some neighbours. Walk from neighbour to neighbour towards the question | a graph and a [heap](#hp-topk) |

```python run IVF in a few lines
import numpy as np
rng = np.random.default_rng(0)
x = rng.normal(size=(20000, 16))
q = x[123] + 0.05 * rng.normal(size=16)
c = x[rng.choice(len(x), 100, replace=False)]                               # 100 centres, no training here
far = lambda a, b: (a ** 2).sum(1)[:, None] + (b ** 2).sum(1) - 2 * a @ b.T
group = far(x, c).argmin(1)
near = np.argsort(far(q[None], c)[0])[:5]                                   # look into 5 groups only
rows = np.flatnonzero(np.isin(group, near))
best = rows[far(q[None], x[rows])[0].argmin()]
print("found", best, "after comparing", round(100 * len(rows) / len(x), 1), "% of the vectors")
```

@say The trade-off
"I can look into more groups. Then the search is slower but finds the true nearest one more often. I measure this as recall at k against the exact search."
@end

## Common mistakes
- **An empty cluster** gives `nan`.
- **Not scaling.** Income in dollars beats age in years.
- **(N, k, D) arrays.** Use `a² + b² − 2ab`.
- **Comparing floats with `==`** as a stop rule. Compare the labels.
- **k-means for long or nested shapes.** It only finds round groups.

## Practise
{{kmeans}} {{knn_predict}} {{pairwise_distances}}
