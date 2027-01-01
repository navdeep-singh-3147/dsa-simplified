title: Graphs in machine learning
lead: A neural network is a graph of small calculations, and training walks over it backwards. Being able to write this in 40 lines is a strong signal in an ML interview.
---
## The idea
`y = a * b + b` is a graph: `a` and `b` go into a multiplication, and its result and `b` go into an addition.

To learn, you ask for each input: if I change it a little, how much does `y` change? That number is the **gradient**. You find it with one walk backwards, from `y` to the inputs.

```text The two rules you need
n = a + b      a gets grad(n) * 1       b gets grad(n) * 1
n = a * b      a gets grad(n) * b       b gets grad(n) * a
A node that is used twice adds up both parts.
```

## Worked example: backpropagation
@ladder backprop

@dry backprop

@trick Add, never set
`grad[a] += ...`. If you write `=`, a node that is used twice loses one part. That is the mistake that interviewers wait for. It is also why PyTorch needs `zero_grad()`: gradients are added up until you reset them.
@end

## As a class, like PyTorch
```python run A tiny autograd
import math

class Value:
    def __init__(self, data, parents=(), back=lambda g: ()):
        self.data, self.grad = data, 0.0
        self.parents, self.back = parents, back          # back: one gradient for each parent

    def __add__(self, o):
        return Value(self.data + o.data, (self, o), lambda g: (g, g))

    def __mul__(self, o):
        return Value(self.data * o.data, (self, o), lambda g: (g * o.data, g * self.data))

    def tanh(self):
        t = math.tanh(self.data)
        return Value(t, (self,), lambda g: (g * (1 - t * t),))

    def backward(self):
        order, seen = [], set()
        def visit(v):                                    # topological order
            if id(v) not in seen:
                seen.add(id(v))
                for p in v.parents:
                    visit(p)
                order.append(v)
        visit(self)
        self.grad = 1.0
        for v in reversed(order):
            for p, g in zip(v.parents, v.back(v.grad)):
                p.grad += g

w, x, b = Value(0.5), Value(2.0), Value(-0.3)
y = (w * x + b).tanh()                                   # one neuron
y.backward()
print(round(y.data, 4), round(w.grad, 4), round(x.grad, 4), round(b.grad, 4))

h = 1e-6                                                 # check with a small change
f = lambda w: math.tanh(w * 2.0 - 0.3)
print(round((f(0.5 + h) - f(0.5 - h)) / (2 * h), 4))
```

@say Always offer the check
"I test a gradient with a small change: (f(x + h) − f(x − h)) / 2h. If both numbers agree to several digits, the backward pass is correct." The last two lines do this.
@end

## PageRank: who is important?
**Task.** Pages link to each other. A page is important if important pages link to it. Start with equal importance. In each round, every page gives its importance in equal parts to the pages it links to. With a probability of 15 %, a reader jumps to a random page.

```python run PageRank in a few lines
def pagerank(links, rounds=50, follow=0.85):
    n = len(links)
    rank = {p: 1 / n for p in links}
    for _ in range(rounds):
        new = {p: (1 - follow) / n for p in links}
        for p, out in links.items():
            for q in out or links:                       # a page without links gives to all
                new[q] += follow * rank[p] / len(out or links)
        rank = new
    return {p: round(r, 3) for p, r in rank.items()}

print(pagerank({"home": ["docs", "blog"], "docs": ["home"], "blog": ["home", "docs"], "old": ["home"]}))
```

One round costs O(n + E). The numbers always add up to 1, and that is a good test. Retrieval systems with a knowledge graph use the same idea to find the important facts near a question.

## Where else?
| Topic | The graph |
|---|---|
| Training pipelines | Steps and their conditions: [topological sort](#gr-topo) |
| Near-duplicates in data | Similar pairs: [union-find](#gr-union) |
| Vector search (HNSW) | Each vector knows some near ones. The search walks greedily with a heap |
| Agents and workflows | Tools and states as nodes |
| Graph neural networks | Each node collects the vectors of its neighbours, then changes its own |

## Common mistakes
- **`=` in place of `+=`** for gradients.
- **Going backwards in any order.** A node must wait for all its users.
- **Numbers that do not add up to 1** in PageRank, because pages without links lose their importance.

## Where to go next
The same gradients with whole matrices in place of single numbers: [A network by hand](#nn-basics).

## Practise
{{backprop}}
