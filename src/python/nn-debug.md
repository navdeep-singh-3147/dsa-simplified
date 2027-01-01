title: Debug a training run
lead: "This model does not learn. Find out why." Do not read the code from top to bottom. Test one part after the other.
---
## The idea
A lamp does not light up. A good electrician does not take the whole house apart. She checks the bulb, then the switch, then the fuse. Each check removes half of the possible reasons. Do the same with a training.

## Six checks, in this order
@steps
1. **Look at the data.** Print three rows with their labels. Do they belong together? This finds more bugs than anything else.
2. **Look at the first loss.** For C classes it should be near log(C). If it is 5 in place of 0.69, the start or the loss is wrong.
3. **Learn a tiny batch by heart.** Take 5 to 10 rows and train only on them. The loss must go to almost 0. If not, there is a bug in the model or in the loop.
4. **Look at the gradients.** All 0? `nan`? Very large?
5. **Look at the weights.** Do they change after one step? In which direction does the loss go?
6. **Only now** change the learning rate and the model.
@end

@trick Learn five rows by heart
A healthy network can always do it. If yours cannot, stop tuning: it is a bug. This one test separates "bad settings" from "broken code" in a minute.
@end

## What the loss tells you
| You see | Most likely |
|---|---|
| The loss does not move at all | Weights start at 0, the gradient is not connected, or the learning rate is far too small |
| It goes up from the first step | The sign of the update, or the learning rate is far too large |
| It falls, then suddenly `nan` | `log(0)`, division by 0, `exp` of a large number, or no clipping |
| It stays near log(C) | The model learns nothing from the input: labels shuffled, or the input is always the same |
| It swings in a regular way | No `zero_grad`, or the data is sorted by class |
| Very low from the start | The answer is in the input |
| Good in training, bad in testing | Overfitting, `eval()` is missing, or the data is prepared differently |

## Your turn: five bugs in 30 lines
Open the problem, read the code, and find the bugs yourself before you look at the solution. This is a real interview format.

{{fix_training}}

@more The solution, step by step
@ladder fix_training

@dry fix_training
@end

## Find the place where nan begins
```python run Check every step
import numpy as np

def check(name, a):
    if not np.isfinite(a).all():
        raise ValueError(f"{name}: not finite, shape {a.shape}, largest value {np.nanmax(np.abs(a)):.3g}")
    return a

x = np.array([[1.0, 800.0]])
try:
    with np.errstate(all="ignore"):
        s = check("scores", x * 1.0)
        e = check("exp", np.exp(s))
        p = check("softmax", e / e.sum())
except ValueError as err:
    print(err)
```

The first step that fails is the one to repair. Here it is `exp`, and the fix is to subtract the maximum.

## Is it the code or the settings?
```python run One batch, many steps
import numpy as np
rng = np.random.default_rng(0)
x, y = rng.normal(size=(8, 4)), rng.integers(0, 2, 8)        # random labels: nothing to understand, only to learn by heart

def fit(shuffle_bug):
    r = np.random.default_rng(1)
    w1, w2 = r.normal(size=(4, 32)), r.normal(size=(32, 2)) * 0.1
    for _ in range(1500):
        t = r.permutation(y) if shuffle_bug else y           # the bug: labels do not belong to the rows
        z = x @ w1
        h = np.maximum(0, z)
        s = h @ w2
        p = np.exp(s - s.max(1, keepdims=True))
        p /= p.sum(1, keepdims=True)
        loss = -np.log(p[np.arange(8), t]).mean()
        g = p.copy()
        g[np.arange(8), t] -= 1
        g /= 8
        gh = (g @ w2.T) * (z > 0)
        w2 -= 0.3 * h.T @ g
        w1 -= 0.3 * x.T @ gh
    return loss

print("correct code:   ", round(fit(False), 4))
print("shuffled labels:", round(fit(True), 4))
```

@say What to say while you search
"My first guess is the data, because it is the most frequent reason. I print three rows. They look right. Now I check the first loss." Interviewers give points for the **order** of your checks, also if you do not find every bug.
@end

## Common mistakes
- **Changing three things at once.** Then you do not know what helped.
- **Starting with the learning rate.** It hides bugs.
- **Trusting a falling loss.** The accuracy on new data is what counts.
- **No seed.** You cannot repeat the error.

## Practise
{{fix_training}} {{fix_transformer}}
