title: Debug a transformer
lead: You get a working-looking transformer with four to five hidden bugs. Candidates report this format from several AI labs. Here is a method, and a real one to practise.
---
## Why it is hard
Almost every bug in a transformer still gives the right **shapes**. Nothing crashes, and the numbers look normal. So reading the code is not enough. You need tests that a wrong transformer cannot pass.

## Five tests, each in one or two lines
| Test | It must hold | Finds |
|---|---|---|
| **Sum** | Each row of the attention weights adds up to 1 | Wrong softmax axis |
| **Future** | Change the last token, and earlier results stay the same | No mask, wrong mask, wrong axis |
| **One head** | `heads=1` gives the same as the simple attention | Wrong split or join, wrong scale |
| **Order** | Mix up the tokens, and the result changes | Positions are missing |
| **First loss** | About log(V) | Wrong start, wrong shift |

@trick The future test first
It costs two lines and finds most mistakes at once. If you write only one test in the interview, write this one.
@end

```python run The future test finds three different bugs
import numpy as np

def attention(x, bug=None):
    s = x @ x.T / np.sqrt(x.shape[1])
    if bug != "no mask":
        part = np.tril if bug == "past hidden" else np.triu
        s = np.where(part(np.ones(s.shape, dtype=bool), 1 if part is np.triu else -1), -np.inf, s)
    axis = 0 if bug == "softmax axis" else 1
    e = np.exp(s - s.max(axis, keepdims=True))
    return e / e.sum(axis, keepdims=True) @ x

rng = np.random.default_rng(0)
a = rng.normal(size=(5, 4))
b = a.copy()
b[-1] = 3
for bug in (None, "no mask", "past hidden", "softmax axis"):
    ok = np.allclose(attention(a, bug)[:-1], attention(b, bug)[:-1])
    print(f"{str(bug):13} future test passed: {ok}")
```

## Your turn: 40 minutes
Set a timer. Open the problem and find the five bugs **before** you look at the solution. Say aloud what you test and why.

{{fix_transformer}}

@more The solution, bug by bug
@ladder fix_transformer

@dry fix_transformer
@end

## The list of usual suspects
| Where | The bug | What you see |
|---|---|---|
| Softmax | `axis=0`, or no axis | Rows do not add up to 1 |
| Scale | Missing, or √D in place of √(D / H) | Learns slowly |
| Mask | Missing, turned around, after the softmax, or `triu(…, 0)` | The loss is too good, or `nan` |
| Split | `reshape` without `transpose` | Learns badly |
| Join | `reshape` before the transpose back | Learns badly |
| Way around | `x = f(x)` in place of `x + f(x)` | Deep models do not learn |
| Positions | Missing, or start at 0 with a cache | Good first token, then nonsense |
| Norm | Over the batch in place of the last axis | The result depends on the other texts |
| Loss | No shift by one | The loss goes to 0 |
| Padding | It counts in the loss | The loss depends on the length of the batch |
| Dropout | Active in `eval` | The same input gives different answers |
| Weights | Tied weights copied in place of shared | Two different matrices after the first step |

## How the round usually goes
@steps
1. **Read for three minutes** and name the parts: "embedding, attention, network, head".
2. **Run it once.** Look at the shape and at the first loss.
3. **Write the tests** from the table above, one after the other.
4. **Repair one bug at a time,** and run the tests again after each one.
5. **The follow-up** is mostly: "Now add a [KV cache](#lm-cache)", or [grouped queries](#lm-heads).
@end

@say If you find nothing for five minutes
"The future test passes, so the mask is right. The one-head test fails, so the bug is in the split or in the scale. I look only there." Tell the interviewer what you have already **excluded**. That shows method, and often they help you then.
@end

## Common mistakes
- **Repairing what is not broken.** First a failing test, then the repair.
- **Changing several lines at once.**
- **Believing that code without an error is correct.**

## Practise
{{fix_transformer}} {{fix_training}} {{kv_cache}}
