title: Metrics you must be able to write
lead: Short functions, often asked, and easy to get wrong at the edges. Always start with the three counts.
---
## Three counts are enough
Your smoke alarm rings. Was there a fire?

| | There was a fire | There was no fire |
|---|---|---|
| **It rang** | right alarm (TP) | false alarm (FP) |
| **It did not ring** | missed (FN) | quiet night (TN) |

- **Precision:** of all alarms, how many were real? `TP / (TP + FP)`
- **Recall:** of all fires, how many were found? `TP / (TP + FN)`
- **F1:** both in one number. It is low if **one** of them is low. `2 · TP / (2 · TP + FP + FN)`

@trick One denominator each
Precision divides by what the **model** said. Recall divides by what is **true**. If you can say this sentence, you never mix them up.
@end

## Worked example 1: macro F1
@ladder macro_f1

@dry macro_f1

## Worked example 2: AUC
@ladder auc

@dry auc

@trick AUC is a question about pairs
"How often does a random positive get a higher score than a random negative?" This gives you the brute force in two lines, and sorting makes it fast.
@end

## For numbers in place of classes
```python run Errors for regression
import numpy as np

def report(y, p):
    e = p - y
    return {"MAE": np.abs(e).mean(),                                 # typical error, in the unit of y
            "RMSE": np.sqrt((e ** 2).mean()),                        # large errors count more
            "R2": 1 - (e ** 2).sum() / ((y - y.mean()) ** 2).sum()}  # 1 is perfect, 0 is "always the mean"

y = np.array([10., 20., 30., 40.])
print({k: round(float(v), 3) for k, v in report(y, np.array([12., 18., 33., 41.])).items()})
print({k: round(float(v), 3) for k, v in report(y, np.full(4, 25.)).items()})
```

## Is the probability honest?
If a model says 80 % a hundred times, it should be right about 80 times. This is called **calibration**. Put the predictions into bins and compare the average confidence with the share of right answers.

```python run Expected calibration error
import numpy as np

def calibration_error(sure, right, bins=5):
    which = np.minimum((sure * bins).astype(int), bins - 1)
    total = 0
    for b in range(bins):
        m = which == b
        if m.any():
            total += m.mean() * abs(sure[m].mean() - right[m].mean())    # weighted by the share of rows
    return total

sure = np.array([0.95, 0.9, 0.92, 0.97, 0.55, 0.6])
right = np.array([1, 1, 0, 1, 1, 0])
print(round(calibration_error(sure, right), 3))
```

## Which one should I use?
| Situation | Metric |
|---|---|
| Both classes about equally frequent | Accuracy is fine |
| The positive class is rare | Precision, recall, F1 for this class |
| You will choose the threshold later | AUC, or the precision-recall curve |
| A search returns a list | [Precision and recall at k](#practical) |
| Somebody acts on the probability | Calibration |

@say "Accuracy is 99 %. Is that good?"
"It depends on how frequent the classes are. If 99 % of the rows are negative, a model that always says no has the same number. I would look at the recall of the rare class first."
@end

## Common mistakes
- **Division by zero** if a class is never predicted.
- **Averaging precision over batches.** Add up the counts first, then divide.
- **Equal scores** in AUC.
- **A threshold of 0.5** without asking what a mistake costs.

## Practise
{{macro_f1}} {{auc}} {{recall_at_k}}
