title: Names, objects and copies
lead: A variable is a label on an object, not a box with a value. If you understand this one sentence, most "what does this print?" questions are easy.
---
## What they ask about Python itself
Interviews for AI and ML roles can include questions on the language itself, next to the coding problem. Candidates report these (see the references):

| They ask | Prepare here |
|---|---|
| "What does this print?" with a default list | This page |
| "What is a closure? Why do all lambdas give the same?" | [Functions and closures](#py-func) |
| "Sort by two things", "rewrite it with map" | [lambda, map, filter](#py-lambda) |
| "`@classmethod` or `@staticmethod`?" | [Classes](#py-class) |
| "Write a decorator" | [Decorators](#pa-deco) |
| "Generator or iterator?" | [Iterators](#pa-iter), [generators](#pa-gen) |
| "What is a context manager?" | [Context managers](#pa-ctx) |
| "What is the GIL? Threads or async?" | [Threads, processes, async](#pa-conc) |

## The idea
Think of a suitcase with a name label. `a = [1, 2]` puts the label "a" on a suitcase. `b = a` does **not** pack a second suitcase. It only adds a second label "b" to the same one. If you put something in through "b", you also find it through "a".

```python run Two labels, one suitcase
a = [1, 2]
b = a              # a second name for the same list
c = a.copy()       # a second list
b.append(3)
print(a, b, c)
print(a is b, a is c)
```

### `==` or `is`?
- `==` asks: do they have the same **value**?
- `is` asks: are they the same **object**?

Use `is` only for `None`, `True`, `False` and your own [sentinels](#pa-iter). For numbers and texts, `is` can be true or false by chance, because Python reuses some small values.

## What can change?
| Cannot change (immutable) | Can change (mutable) |
|---|---|
| `int`, `float`, `bool`, `str`, `tuple`, `frozenset`, `None` | `list`, `dict`, `set`, most own classes |

Only values that cannot change can safely be a key in a dict. That is why `{(1, 2): "x"}` works and `{[1, 2]: "x"}` does not.

@note Is a tuple really fixed?
The tuple is, but not what is inside. `t = ([], 1)` allows `t[0].append(5)`. Such a tuple cannot be a key, because its list has no hash.
@end

## What happens in a function call?
The function gets another **label** for the same object. So:

```python run Change it, or give the name away
def change(x):
    x.append(99)         # changes the object that both names share

def replace(x):
    x = [0]              # moves only the local name to a new object

a = [1]
change(a)
replace(a)
print(a)
```

@trick New object or the same one?
Ask this for every line. `append`, `sort`, `x[0] = 1` and `+=` on a list change the same object. `a + b`, `a[:]`, `sorted(a)` and a comprehension make a new one.
@end

## The default value that remembers
One candidate called this the trap that came up most often in his AI engineer interviews.

```python run Before and after
def add(x, out=[]):              # the list is made once, when def runs
    out.append(x)
    return out

def add_ok(x, out=None):
    out = [] if out is None else out     # a new list for each call
    out.append(x)
    return out

print(add(1), add(2))
print(add_ok(1), add_ok(2))
```

**How does it work?** `def` is a line that runs, like any other. When it runs, Python computes the default values and stores them in the function. Every call without this argument uses the stored object.

## Shallow and deep copies
A shallow copy makes a new outer list, but the inner lists are still shared. A deep copy also copies everything inside.

```python run Three kinds of "copy"
import copy
a = [[1], [2]]
same, shallow, deep = a, a.copy(), copy.deepcopy(a)
a[0].append(9)           # change something inside
a.append([3])            # change the outer list
print("same   ", same)
print("shallow", shallow)
print("deep   ", deep)
```

@ladder deep_copy

@dry deep_copy

@trick Remember before you go in
Store the new object in `seen` **before** you copy its content. The same trick copies a [graph with cycles](#gr-basics) and a linked list with random pointers.
@end

## Five traps in one problem
Find them yourself first. This is how the question is asked in a real round.

{{fix_python}}

@more The five fixes
@ladder fix_python

@dry fix_python
@end

@say When they ask "is Python call by value or call by reference?"
"Neither word fits exactly. The function gets a new name for the same object. If the object can change, the caller sees the change. If I assign to the name, the caller sees nothing."
@end

## Common mistakes
- **`[[0] * 3] * 3`** makes three names for one row. See [matrix](#matrix).
- **`x == None`.** Write `x is None`.
- **`a = a.sort()`.** `sort` changes the list and returns `None`.
- **Changing a list while looping over it.** Loop over a copy, or build a new list.

## References
@refs
1. [The Python questions that came up in my senior AI engineer interviews](https://python.plainenglish.io/the-python-questions-that-actually-came-up-in-my-senior-ai-engineer-interviews-9efb3a6a528b). One candidate's report on several AI engineer interviews. The default list was the trap asked most often, and a used-up generator was another one.
2. [AI engineer interview at micro1, Taro](https://www.jointaro.com/interviews/companies/micro1/experiences/ai-engineer-december-11-2025-no-offer-positive-75b0fced/). A short report from December 2025: a talk about decorators, memory, and sync against async, then a problem on stacks.
3. [Decorator, generator and context manager in a first round, Glassdoor](https://www.glassdoor.com/Interview/1st-tech-interview-python-Q1-write-a-simple-python-decorator-and-a-generator-Q2-what-is-a-context-manager-2nd-tech-i-QTN_7371276.htm). The candidate had to write the first two and explain the third.
4. [Python FAQ: default values](https://docs.python.org/3/faq/programming.html#why-are-default-values-shared-between-objects). The official explanation of the shared list.
@end

## Practise
{{deep_copy}} {{fix_python}}
