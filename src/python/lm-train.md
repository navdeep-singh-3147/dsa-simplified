title: Train and fine-tune
lead: The loss of a language model, LoRA, and learning from preferences. Each is short code with one point where most people go wrong.
---
## Worked example 1: predict the next token
Write the text twice, and move the second copy one place to the left. That is the whole training data of a language model.

```text Input and target
input     the    cat    sat    down
target    cat    sat    down   <end>
```

@ladder lm_loss

@dry lm_loss

@trick Two slices do the shift
`scores[:-1]` and `tokens[1:]`. Say aloud: "The row at place t predicts the token at t + 1." Then check the first loss: a new model must be near `log(V)`.
@end

### Only learn the answer
When you fine-tune a chat model, it should not learn to write the **questions**. Set the targets of the question to −100, so that they do not count.

```python run Targets for fine-tuning
def make_targets(parts):
    """parts: [(role, tokens)]. Only the assistant's tokens are learned."""
    tokens, targets = [], []
    for role, t in parts:
        tokens += t
        targets += t if role == "assistant" else [-100] * len(t)
    return tokens, targets

tokens, targets = make_targets([("user", [5, 6, 7]), ("assistant", [8, 9, 2])])
print(tokens)
print(targets, "   shift comes later, in the loss")
```

Include the end token in the answer (here the 2). If the model never learns it, it never stops talking.

## LoRA: train a small correction
A large matrix has 16 million numbers. In place of changing all of them, keep them fixed and learn a small **correction**, written as the product of two thin matrices.

```text The large matrix and the correction
W      4096 x 4096      16,777,216 numbers, frozen
A      4096 x 8             32,768 numbers, trained
B      8 x 4096             32,768 numbers, trained, starts at 0
output = x @ W + (alpha / r) * x @ A @ B
```

```python run Train a LoRA layer
import numpy as np
rng = np.random.default_rng(0)
d, r = 32, 2
w = rng.normal(size=(d, d))                                             # frozen
wanted = w + rng.normal(size=(d, 2)) @ rng.normal(size=(2, d)) * 0.3    # the task needs a small change
x = rng.normal(size=(256, d))
y = x @ wanted
a, b = rng.normal(size=(d, r)) * 0.1, np.zeros((r, d))                  # b starts at 0

for step in range(1, 1501):
    e = x @ w + (x @ a) @ b - y
    if step in (1, 1500):
        print(f"step {step:4}  loss {(e ** 2).mean():.5f}")
    gb, ga = (x @ a).T @ e / 256, x.T @ (e @ b.T) / 256
    a, b = a - 0.05 * ga, b - 0.05 * gb

print("trained", a.size + b.size, "of", w.size, "numbers")
merged = w + a @ b                                                      # for production: one matrix again
print("merged gives the same:", np.allclose(x @ merged, x @ w + x @ a @ b))
```

@trick One of the two starts at 0
With B = 0, the model is unchanged at the start. If **both** were 0, no gradient could flow, and nothing would ever be learned. Good interviewers ask this.
@end

## Worked example 2: learn from preferences
People compare two answers: "A is better than B". **DPO** turns this into a loss: the good answer should gain more than the bad one, compared with the old model.

@ladder dpo_loss

@dry dpo_loss

@trick logaddexp(0, -z) is the safe −log(sigmoid(z))
It appears in logistic regression, in reward models and in DPO. Writing `np.log(1 / (1 + np.exp(-z)))` breaks for large numbers.
@end

## Which method when?
| You have | Method | The code to know |
|---|---|---|
| Much raw text | Pretraining | `lm_loss` |
| Questions with good answers | Fine-tuning (SFT) | `lm_loss` with masked questions |
| Little memory | LoRA | the layer above |
| Pairs of better and worse | DPO | `dpo_loss` |
| A program that checks the answer | Reinforcement learning, such as GRPO | The advantage below |

```python run GRPO: compare each answer with its group
import numpy as np
rewards = np.array([1., 0., 0., 1., 0., 0., 0., 0.])                    # 8 answers to one question, 2 are right
advantage = (rewards - rewards.mean()) / (rewards.std() + 1e-6)
print(advantage.round(2))                                               # push up the right ones, a bit down the others
```

@say "The loss went down to 0.02. Good?"
"That is a warning. A language model cannot predict normal text that well. I check the shift by one, whether the mask hides the future, and whether the answers are in the input."
@end

## Common mistakes
- **No shift by one.**
- **The padding counts** in the loss.
- **No end token** in the training data.
- **LoRA on all layers with the learning rate for full training.** LoRA usually needs a higher one.

## Practise
{{lm_loss}} {{dpo_loss}} {{cross_entropy}}
