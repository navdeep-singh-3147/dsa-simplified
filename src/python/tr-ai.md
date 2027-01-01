title: Decision trees from scratch
lead: "Write a decision tree without a library" is a classic question for ML roles. The core is one function: find the best split.
---
## The idea
A decision tree asks yes-or-no questions about the data, such as "is the age at most 30?". Each question splits the rows into two groups. A good question makes the groups **pure**: mostly one label in each.

**Gini** measures how mixed a group is. Take two random rows from the group: how likely is it that their labels are different?

```text Gini of a group
all rows have the label 1        p = 1.0      1 - 1 - 0        = 0.0     pure
three of four have it            p = 0.75     1 - 0.56 - 0.06  = 0.375
half and half                    p = 0.5      1 - 0.25 - 0.25  = 0.5     as mixed as possible
```

For a split, take the Gini of both sides, weighted by their number of rows. Lower is better.

## Worked example: the best split
@ladder best_split

@dry best_split

@trick Sort once, then only update
Between two neighbouring thresholds only one row changes its side. So two counts are enough. The same idea gives the best split for regression: keep the sum and the sum of squares of the left side.
@end

## From one split to a whole tree
```python run A small decision tree
def gini(y):
    p = sum(y) / len(y)
    return 1 - p * p - (1 - p) ** 2

def best_split(X, y):
    """Try every feature and every threshold. Returns (score, feature, threshold)."""
    best = (gini(y), None, None)
    for f in range(len(X[0])):
        for t in sorted({row[f] for row in X})[:-1]:
            left = [b for row, b in zip(X, y) if row[f] <= t]
            right = [b for row, b in zip(X, y) if row[f] > t]
            score = (len(left) * gini(left) + len(right) * gini(right)) / len(y)
            if score < best[0]:
                best = (score, f, t)
    return best

def grow(X, y, depth=0, max_depth=3):
    score, f, t = best_split(X, y)
    if f is None or depth == max_depth:                  # a leaf: the most frequent label
        return max(set(y), key=y.count)
    L = [i for i, row in enumerate(X) if row[f] <= t]
    R = [i for i, row in enumerate(X) if row[f] > t]
    part = lambda idx: grow([X[i] for i in idx], [y[i] for i in idx], depth + 1, max_depth)
    return {"feature": f, "threshold": t, "left": part(L), "right": part(R)}

def predict(node, row):
    while isinstance(node, dict):
        node = node["left"] if row[node["feature"]] <= node["threshold"] else node["right"]
    return node

# age, income -> bought it?
X = [[22, 20], [25, 60], [47, 25], [52, 70], [46, 80], [56, 30]]
y = [0, 1, 0, 1, 1, 0]
model = grow(X, y)
print(model)
print(predict(model, [30, 75]), predict(model, [30, 22]))
```

Here the tree needs only one question: the income. This version counts new for each threshold. Say that you would use the sorted version from above for large data.

@say How to present it
"A tree has three functions. `best_split` finds the best question. `grow` splits the rows and calls itself on both sides until a group is pure or the depth limit is reached. `predict` walks from the root to a leaf." Write `best_split` first, because it is the core.
@end

## Typical questions after the code
| Question | Short answer |
|---|---|
| What does training cost? | O(d · n log n) for one level, with d features |
| What does a prediction cost? | The depth of the tree |
| How do you stop overfitting? | Limit the depth, ask for a minimum number of rows in a leaf, or cut weak branches later |
| Why is it "greedy"? | It takes the best question now and never goes back. The whole tree may not be the best possible one |
| What does a random forest change? | Many trees, each with a random sample of rows and features. Their votes are joined |
| And boosting? | Trees come one after the other, and each one corrects the mistakes before it |

## Common mistakes
- **Splitting between equal values.** They must stay on the same side.
- **An empty side.** The largest value is not a valid threshold.
- **No stop rule.** Without one, the recursion ends only when each group is pure.
- **Gini without weights.** A tiny pure group would look too good.

## Where to go next
More models from scratch: [Classic ML](#ml-basics).

## Practise
{{best_split}}
