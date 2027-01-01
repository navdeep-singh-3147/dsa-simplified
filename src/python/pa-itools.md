title: itertools and functools
lead: Ready-made tools for loops and functions. You do not have to know all of them, but these ten save time in every coding round.
---
## itertools
| Tool | Gives |
|---|---|
| `chain(a, b)`, `chain.from_iterable(lists)` | One after the other, as one stream |
| `islice(it, 5)` | The first five of any iterator |
| `accumulate(xs)` | Running sums, or running anything |
| `pairwise(xs)` | Neighbours: (a, b), (b, c) |
| `groupby(xs, key)` | Groups of **neighbours** with the same key |
| `product`, `permutations`, `combinations` | All choices |
| `zip_longest(a, b)` | Like `zip`, but to the end of the longest |
| `count()`, `cycle(xs)`, `repeat(x)` | Endless streams |

```python run All in action
from itertools import accumulate, chain, combinations, count, groupby, islice, pairwise, permutations, product

print(list(chain.from_iterable([[1, 2], [3]])))
print(list(islice(count(10, 5), 3)))                       # 10, 15, 20, ... but only three
print(list(accumulate([1, 2, 3, 4])), list(accumulate([3, 1, 4], max)))
print([b - a for a, b in pairwise([1, 4, 9, 16])])
print([(k, len(list(g))) for k, g in groupby("aaabca")])   # a appears twice
print(len(list(permutations("abc"))), list(combinations("abc", 2)))
print(list(product([0.1, 0.01], [16, 32])))                # a small grid of settings
```

@trick Sort before you group
`groupby` only joins neighbours. For real groups, sort by the **same** key first, or use `defaultdict(list)`, which needs no sorting.
@end

@trick accumulate with max or min
`accumulate(xs, max)` gives the largest value so far for every place. That is half of [Trapping Rain Water](#two-pointers) and of the best time to sell a stock.
@end

### Know what they cost
`permutations` of n items are n!, and `product` of k lists with n items is n to the power of k. They are made one by one, so the **memory** is small, but the time is not. Interviewers often ask you to write them yourself. See [backtracking](#bt-basics).

## Worked example
@ladder round_robin

@dry round_robin

@trick next(it, END) needs no try
With a default value, `next` never raises `StopIteration`. Use an object of your own as the default, so that no real item can be mixed up with it.
@end

## functools
| Tool | For |
|---|---|
| `lru_cache(maxsize=1000)`, `cache` | Store results. `cache` has no limit |
| `cached_property` | Compute a value of an object once |
| `partial(f, x=1)` | Fix some arguments |
| `reduce(f, xs, start)` | One value from many |
| `wraps(f)` | Inside [decorators](#pa-deco) |
| `singledispatch` | One name, another function for each type |
| `total_ordering`, `cmp_to_key` | Comparing |

```python run Three of them
from functools import cached_property, lru_cache, singledispatch

@lru_cache(maxsize=None)
def ways(n):                                 # climb n stairs with steps of 1 or 2
    return 1 if n < 2 else ways(n - 1) + ways(n - 2)
print(ways(80), ways.cache_info().misses)

class Doc:
    def __init__(self, text):
        self.text = text
    @cached_property
    def words(self):
        print("(split)", end=" ")
        return self.text.split()
d = Doc("a b c")
print(len(d.words), len(d.words))            # split only once

@singledispatch
def show(x):
    return str(x)
@show.register
def _(x: float):
    return f"{x:.2f}"
@show.register
def _(x: list):
    return ", ".join(map(show, x))
print(show([1, 2.5, "a"]))
```

@say If you forget a name in the interview
"There is a function in itertools for pairs of neighbours. I do not remember if it is called pairwise, so I write `zip(a, a[1:])`." Nobody takes points away for a forgotten name.
@end

## Common mistakes
- **Saving the groups of `groupby`** for later. Each group is empty as soon as you go to the next one. Write `list(g)` at once.
- **`lru_cache` on a function with lists.** Lists cannot be keys. Give a tuple.
- **`lru_cache` on a method.** The cache keeps every object alive.
- **`list(count())`.** It never ends.

## Practise
{{round_robin}} {{memoize}} {{sliding_windows}}
