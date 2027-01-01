title: The ML coding round
lead: You write a small model without a library, in 30 to 45 minutes. It tests whether you understand what the library does.
---
## What they ask
Public candidate reports describe four kinds of tasks. Prepare all four.

| Kind | Example | Where to prepare |
|---|---|---|
| Write an algorithm | "k-means with NumPy" | This topic |
| Write a part of a network | "Multi-head attention, then add a cache" | [Transformers and LLMs](#lm-basics) |
| Find the bugs | "This training does not learn. Why?" | [Debug a training run](#nn-debug), [debug a transformer](#lm-debug) |
| Build a small tool | "Chunk documents, then search them" | [AI tools](#practical) |

@note How sure is this?
These are reports by candidates, not official information. Companies change their rounds. Ask your recruiter two questions: "Is it from scratch or debugging?" and "NumPy or PyTorch?". They usually answer.
@end

## Do these first
If you have only one week, do these twelve. They cover most of the reported tasks.

{{top_k_docs}} {{softmax}} {{fit_logistic}} {{kmeans}} {{auc}} {{cross_entropy}} {{mlp_gradients}} {{causal_attention}} {{multi_head}} {{kv_cache}} {{sampling_probs}} {{fix_transformer}}

## The five steps
@steps
1. **Shapes and rules (3 minutes).** "x is (N, D), y is (N,). Should I return classes or probabilities?" Write the shapes as comments.
2. **The mathematics in words (2 minutes).** "I predict, compare, and move the weights against the gradient."
3. **The simplest correct version (15 minutes).** Loops are allowed. A correct slow version is better than a fast broken one.
4. **A test that you can check by hand (5 minutes).** Two or three rows with an answer that you know.
5. **Make it better (10 minutes).** No loops, a stop rule, strange inputs, and the cost.
@end

@trick Build the answer, then find it again
Choose `w = 2` and `b = 1`, make `y = 2x + 1`, and check that your training finds 2 and 1. This is the best test for every model that learns, and it takes one line.
@end

## One shape for every model
Libraries use the same two methods for all models. Use them too, and the interviewer knows at once where to look.

```python run fit and predict
import numpy as np

class MeanByClass:
    """The simplest classifier: the nearest class mean."""

    def fit(self, x, y):
        self.classes = np.unique(y)
        self.means = np.array([x[y == c].mean(axis=0) for c in self.classes])    # (classes, D)
        return self                                       # so that you can write Model().fit(x, y)

    def predict(self, x):
        d = ((x[:, None] - self.means) ** 2).sum(-1)      # (N, classes)
        return self.classes[d.argmin(axis=1)]

x = np.array([[0., 0.], [1., 0.], [9., 9.], [8., 9.]])
y = np.array(["cat", "cat", "dog", "dog"])
print(MeanByClass().fit(x, y).predict(np.array([[0., 1.], [7., 7.]])))
```

## How do you check code that learns?
There is no single right output, so check **rules that must always hold**:

- The loss falls. If it grows, the sign or the learning rate is wrong.
- The model can learn 5 rows by heart. If it cannot, there is a bug.
- The gradient agrees with a small change: `(f(w + h) - f(w - h)) / 2h`.
- Probabilities add up to 1.
- The result does not change if you change the order of the rows.

```python run The gradient check
import numpy as np

def loss(w, x, y):
    return ((x @ w - y) ** 2).mean()

def gradient(w, x, y):
    return 2 / len(x) * x.T @ (x @ w - y)

def check(f, grad, w, h=1e-6):
    out = np.zeros_like(w)
    for i in range(len(w)):
        step = np.zeros_like(w)
        step[i] = h
        out[i] = (f(w + step) - f(w - step)) / (2 * h)
    return np.abs(out - grad).max()

rng = np.random.default_rng(0)
x, y, w = rng.random((5, 3)), rng.random(5), rng.random(3)
print("largest difference:", check(lambda v: loss(v, x, y), gradient(w, x, y), w) < 1e-6)
```

@say While you write
"I start with the loop version, so that we can check it. Then I replace the loop." This tells the interviewer that the slow code is a plan and not a lack of knowledge.
@end

## Common mistakes
- **Starting with the fast version** and losing ten minutes in a broadcasting error.
- **No test.** Running the code once on three rows finds most mistakes.
- **Random results.** Set a seed, or you cannot repeat an error.
- **Silence.** Say the shape of each line while you write it.

@refs
1. [ML coding interviews, Exponent](https://www.tryexponent.com/courses/ml-engineer/ml-coding/ml-coding-intro). Describes the "write an algorithm from scratch" format with NumPy, for example k-means and k nearest neighbours.
2. [OpenAI research engineer guide, Exponent](https://www.tryexponent.com/guides/openai-research-engineer-interview-guide). Describes a round where you fix bugs in a transformer and then add a KV cache.
3. [Recent ML interview loops, Blind](https://www.teamblind.com/post/recent-ml-interview-loops-at-openai-anthropic-databricks-mercor-what-i-learned-xl3yizf4). A candidate's summary: multi-head attention without the library module, sometimes with a KV cache and grouped queries in the same hour.
4. [Candidate report, PracHub](https://prachub.com/interview-experiences/openai-machine-learning-engineer-interview-experience-transformer-bug-hunt-with-kv-cache-from-scratch-and-a-five-part-plant-infection-problem). Lists a transformer with four to five hidden bugs and a KV cache from scratch.
@end
