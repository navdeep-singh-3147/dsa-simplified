title: Evaluate an AI system
lead: "How do you know that the new prompt is better?" This question comes in almost every AI interview. Here is the code for a good answer.
---
## The idea
A cook changes the recipe. To know if it is better, she does not taste it once herself. She gives both versions to the same 50 guests, counts, and asks: can this difference be luck?

@steps
1. **A fixed set of questions** with the right answers, or with rules for a good answer. 50 good ones are better than 1,000 random ones.
2. **A scorer** for each answer. Use the simplest one that works.
3. **Compare on the same questions,** and say how sure you are.
4. **Look at the failures** yourself. Every bug from production becomes a new question.
@end

## Which scorer?
| The answer is | Scorer |
|---|---|
| A label or a number | Equal or not |
| JSON or code | Check the fields, run the tests |
| A list of documents | [Recall at k](#practical), MRR, nDCG |
| A short fact | Words in common (token F1) |
| Free text | A model as judge, checked against people |

## A small test bench
```python run Run, score, and show the failures
def normal(text):
    return " ".join(text.lower().replace(".", "").split())

def equal(answer, want):
    return float(normal(answer) == normal(want))

def word_f1(answer, want):
    from collections import Counter
    a, b = Counter(normal(answer).split()), Counter(normal(want).split())
    both = sum((a & b).values())
    return 2 * both / (sum(a.values()) + sum(b.values())) if both else 0.0

def evaluate(system, cases, scorer):
    rows = []
    for c in cases:
        try:
            out = system(c["q"])
        except Exception as e:
            out = f"error: {e}"                          # one crash must not stop the whole test
        rows.append((scorer(out, c["want"]), c["q"], out))
    mean = sum(r[0] for r in rows) / len(rows)
    return round(mean, 3), [r for r in sorted(rows) if r[0] < 1]

cases = [{"q": "capital of France", "want": "Paris"}, {"q": "capital of Japan", "want": "Tokyo"},
         {"q": "capital of Peru", "want": "Lima"}]
system = {"capital of France": "paris.", "capital of Japan": "The city of Tokyo"}.__getitem__
for scorer in (equal, word_f1):
    print(scorer.__name__, *evaluate(system, cases, scorer))
```

Two things are good here: the scorer is an argument, and the failures come back with the score. The number tells you **if** something is wrong, the failures tell you **what**.

## Can you trust a model as judge?
A model can judge free text quickly. But first compare it with people. Plain agreement is misleading when most answers are good.

@ladder cohen_kappa

@dry cohen_kappa

@trick Agreement minus luck
A judge that always says "good" agrees with people in 90 % of the cases, if 90 % are good. Kappa shows that it knows nothing. Whenever somebody gives you an agreement in percent, ask for kappa.
@end

**A judge has habits:** it prefers the first of two answers, long answers, and its own style. So ask twice with the order changed, and count only if both agree.

```python run Remove the preference for the first place
def compare(judge, a, b):
    """judge(x, y) returns 1 or 2: which one is better?"""
    one, two = judge(a, b), judge(b, a)
    return "a" if (one, two) == (1, 2) else "b" if (one, two) == (2, 1) else "equal"

lazy = lambda x, y: 1                                # always says: the first one
fair = lambda x, y: 1 if len(set(x.split())) >= len(set(y.split())) else 2
print(compare(lazy, "good answer", "bad"), compare(fair, "a good answer", "bad"))
```

## Is the difference real?
Version B is better in 55 of 100 questions. Is that luck? Draw from your results again and again, and see how often B stays better. This is the **bootstrap**, and you can explain it without any formula.

```python run Bootstrap on the same questions
import numpy as np
rng = np.random.default_rng(0)
old = (rng.random(200) < 0.70).astype(float)         # 1 = right, for each question
new = np.where(rng.random(200) < 0.15, 1.0, old)     # mostly the same answers, some are repaired

diff = new - old                                     # question by question
draws = diff[rng.integers(0, len(diff), (10000, len(diff)))].mean(axis=1)
low, high = np.percentile(draws, [2.5, 97.5])
print(f"old {old.mean():.3f}   new {new.mean():.3f}   difference {diff.mean():.3f}, between {low:.3f} and {high:.3f}")
```

If the range does not contain 0, the difference is probably real.

@trick Compare question by question
Both versions answer the **same** questions. Take the difference for each question first, then the average. Easy and hard questions cancel, so you need far fewer of them.
@end

## nDCG: good results should be on top
```python run A ranking with grades
from math import log2

def ndcg(grades, k):
    """grades: how good is each result, in the order of the ranking (0 = useless)"""
    def dcg(g):
        return sum(x / log2(i + 2) for i, x in enumerate(g[:k]))
    best = dcg(sorted(grades, reverse=True))
    return round(dcg(grades) / best, 3) if best else 0.0

print(ndcg([3, 2, 0, 1], 4), ndcg([0, 1, 2, 3], 4))
```

Each place counts less than the one before. The result is divided by the best possible order, so that 1 is perfect.

@say "The score went up by 2 points. Do we ship it?"
"On how many questions? With 100 questions, 2 points are two answers, and that can be luck. I look at the range, at the questions that got worse, and at the price and the speed. Then I would test it on a small part of the users."
@end

## Common mistakes
- **Testing on the examples** that are in the prompt.
- **Only an average.** A model that is better in English and broken in Hindi can have a good average. Look at groups.
- **Changing the test set** and comparing with old numbers.
- **One run.** With a temperature above 0, run each question several times.

## Practise
{{cohen_kappa}} {{recall_at_k}} {{auc}} {{macro_f1}}
