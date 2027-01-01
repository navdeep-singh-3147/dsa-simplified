title: Split, scale, leak
lead: Most models in production fail because of the data and not because of the algorithm. Interviewers hide these mistakes in their questions.
---
## The rule
**Everything that learns something from the data is part of the model.** The mean for scaling, the words of the vocabulary, the value for gaps: all of them may only see the training data.

@flow The safe order
col: a | Split | first of all | b | Before anything else. The test rows are put away.
col: f | Fit | training rows only | a | Mean, deviation, vocabulary, and the model itself.
col: u | Apply | both parts | g | The same numbers are used for training and test rows.
col: m | Measure | test rows, once | g | Only now look at the test result.
edge: a>f, f>u, u>m
@end

First split the data and put the test rows away. Then fit everything on the training rows. Apply the same numbers to both parts. Measure on the test rows only at the end.

## Worked example 1: scale without a leak
@ladder standardize

@dry standardize

@trick Fit on train, apply to both
Say this sentence whenever you touch the data. `fit_transform` on the training rows, only `transform` on the test rows.
@end

## Worked example 2: folds with a fair mix
Cross-validation uses each row once for testing. If a class is rare, a random fold may not contain it at all. So spread every class evenly.

@ladder stratified_folds

@dry stratified_folds

## Five leaks that interviewers like
| Leak | Example | Fix |
|---|---|---|
| Scaling before the split | Mean over all rows | Split first |
| The same person in both parts | Two X-rays of one patient | Split by person |
| The future in the training data | Random split of sales data | Split by time |
| A feature that knows the answer | "Date of cancellation" when you predict cancellations | Ask: do I know this at prediction time? |
| Near-duplicates | The same text twice with small changes | [Group them](#gr-union), then split by group |

```python run Split by person
import random

def split_by_group(groups, share, seed=0):
    """Rows of one group always stay together."""
    names = sorted(set(groups))
    random.Random(seed).shuffle(names)
    test = set(names[:max(1, round(len(names) * share))])
    return ([i for i, g in enumerate(groups) if g not in test],
            [i for i, g in enumerate(groups) if g in test])

print(split_by_group(["ana", "ben", "ana", "cy", "ben", "dia"], 0.25))
```

## Random samples from a stream
**Task.** Choose k rows at random from a stream whose length you do not know, with the same chance for each row. Keep the first k. Then row number i (from 0) replaces a random one with the chance k / (i + 1).

```python run Reservoir sampling
import random
from collections import Counter

def sample(stream, k, rng):
    kept = []
    for i, x in enumerate(stream):
        if i < k:
            kept.append(x)
        else:
            j = rng.randrange(i + 1)
            if j < k:
                kept[j] = x
    return kept

rng = random.Random(0)
count = Counter(x for _ in range(20000) for x in sample(range(5), 2, rng))
print({x: round(count[x] / 20000, 2) for x in range(5)})        # each one should be near 0.4
```

@trick Test random code with many runs
You cannot check one random result. Run it 20,000 times and compare the shares with what you expect. Do this in the interview. It takes three lines.
@end

@say "The model is great offline and bad in production"
"I check three things in this order. Does a feature use information from the future? Is the same value computed differently in production? And has the data changed since the training?" 
@end

## Common mistakes
- **Choosing the model by its test result** many times. Use a validation part for this.
- **Balancing the classes in the test data.** The test must look like reality.
- **Shuffling data with a time order.**

## Practise
{{standardize}} {{stratified_folds}}
