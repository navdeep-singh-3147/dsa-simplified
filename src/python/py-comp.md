title: Comprehensions and collections
lead: Shorter code for building lists, dicts and sets, and the four containers that save you ten lines in an interview.
---
## Comprehensions
Read them from the middle: **for** each item, **if** the test holds, put in the **first part**.

```python run Four kinds
words = ["tea", "milk", "tea", "coffee"]
print([w.upper() for w in words if len(w) > 3])      # list
print({w: len(w) for w in words})                    # dict: a key appears only once
print({len(w) for w in words} == {3, 4, 6})          # set
print(sum(len(w) for w in words))                    # generator: no list in memory
```

### Two places for `if`
```python run Filter, or choose
nums = [1, -2, 3]
print([x for x in nums if x > 0])               # at the end: leave items out
print([x if x > 0 else 0 for x in nums])        # at the front: every item stays, its value changes
```

### Two loops
Write them in the same order as normal loops: the outer one first.

```python run Flatten, and a grid
rows = [[1, 2], [3]]
print([x for row in rows for x in row])                    # for row ...: for x in row: ...
print([[r * c for c in range(1, 4)] for r in range(1, 3)]) # a list of lists
```

@trick Stop at two
More than two `for` or a long condition: write a normal loop. Interviewers like short code only as long as they can read it.
@end

`:=` gives a name to a value in the middle of an expression. So an expensive function runs only once:

```python run The walrus
slow = lambda x: x * x - 4
print([y for x in range(5) if (y := slow(x)) > 0])
```

## The `collections` module
| Container | For | In one line |
|---|---|---|
| `Counter` | Counting | `Counter(words).most_common(2)` |
| `defaultdict` | Groups | `groups[key].append(x)` without a check |
| `deque` | Both ends in one step | `queue.popleft()`, `deque(maxlen=n)` |
| `namedtuple` | Small records | `p.x` in place of `p[0]` |

```python run All four
from collections import Counter, defaultdict, deque, namedtuple

c = Counter("banana")
print(c.most_common(2), c["z"])                          # a missing key counts as 0
print(Counter("aab") - Counter("ab"), Counter("ab") & Counter("bc"))

groups = defaultdict(list)
for w in ["tea", "toy", "cup"]:
    groups[w[0]].append(w)
print(dict(groups))

last = deque(maxlen=2)
for x in range(4):
    last.append(x)                                       # the oldest one falls out
print(list(last))

Point = namedtuple("Point", "x y")
p = Point(1, y=2)
print(p.x + p.y, p)
```

@trick defaultdict also creates keys when you only look
`if d["x"]:` makes the key "x". To look without creating it, write `d.get("x")` or `"x" in d`.
@end

## Dict tricks
```python run Small things that save time
d = {"a": 1}
print(d.get("b", 0), d.setdefault("b", []), d)          # setdefault also stores the value
print({**d, "a": 2}, d | {"c": 3})                      # join two dicts, the right one wins
print({v: k for k, v in {"x": 1, "y": 2}.items()})      # turn it around
(first, *middle, last) = [1, 2, 3, 4]
print(first, middle, last)
```

Since Python 3.7, a dict keeps the order in which the keys were added. So `list(dict.fromkeys(xs))` removes duplicates and keeps the order.

## Worked example
@ladder flatten_dict

@dry flatten_dict

@say "List comprehension or generator?"
"With round brackets, nothing is stored, each value is made when it is needed. I use it inside `sum`, `any` or `max`. I use a list when I need the values twice, or need the length."
@end

## Common mistakes
- **`{}` is an empty dict.** An empty set is `set()`.
- **A comprehension only for its side effect:** `[print(x) for x in xs]`. Write a loop.
- **Changing a dict while looping over it:** `RuntimeError`. Loop over `list(d)`.
- **`x in list`** inside a loop. Make a set first.

## Practise
{{flatten_dict}} {{rank_rows}}
