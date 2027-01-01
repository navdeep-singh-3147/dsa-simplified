title: lambda, map, filter and sort keys
lead: Small functions without a name, and the tools that take a function as an argument. The sort key is the one you need in almost every interview.
---
## lambda
A `lambda` is a function with one expression and no name. It returns the value of this expression.

```python run The same function twice
def double(x):
    return 2 * x

also_double = lambda x: 2 * x
print(double(4), also_double(4), (lambda a, b=10: a + b)(1))
```

Use it where a short function is needed **once**, mostly as a `key`. If it needs a name, write `def`. There can be no `return`, no loop and no assignment with `=` inside.

## The five tools
| Tool | Gives | Comprehension |
|---|---|---|
| `map(f, xs)` | `f(x)` for each item | `[f(x) for x in xs]` |
| `filter(f, xs)` | the items where `f(x)` is true | `[x for x in xs if f(x)]` |
| `zip(a, b)` | pairs from both | |
| `enumerate(xs, 1)` | pairs of number and item | |
| `reduce(f, xs, start)` | one value from all items | mostly `sum`, `max`, `any` are better |

```python run One job, two styles
words = ["tea", "", "milk", "coffee"]
print(list(map(len, filter(None, words))))          # filter(None, ...) drops everything that counts as false
print([len(w) for w in words if w])

from functools import reduce
print(reduce(lambda total, x: total * x, [1, 2, 3, 4], 1))     # ((((1 * 1) * 2) * 3) * 4)
print(list(map(lambda a, b: a + b, [1, 2], [10, 20])))         # map can take two lists
```

@trick map for a function that exists, comprehension for the rest
`list(map(int, line.split()))` is short and clear. `map(lambda x: x * 2, xs)` is longer than the comprehension. Say this rule when they ask which one is better.
@end

### They are lazy
`map`, `filter`, `zip` and `enumerate` compute nothing until you ask. They return an [iterator](#pa-iter), which is empty after one pass.

```python run Used up
m = map(str.upper, ["a", "b"])
print(list(m), list(m))

def check(x):
    print("check", x, end="  ")
    return x > 1
print(any(map(check, [1, 2, 3])))             # stops at 2: nobody asked for 3
```

## Sort keys
`key` takes a function. It is called **once** for each item, and the results are compared.

```python run Keys you need all the time
people = [("Ann", 31), ("bob", 25), ("Cat", 31)]
print(sorted(people, key=lambda p: p[1]))                     # by age
print(sorted(people, key=lambda p: (-p[1], p[0])))            # oldest first, then by name
print(sorted(["b", "A", "c"], key=str.lower))                 # ignore upper case
print(max(people, key=lambda p: p[1]))                        # the first of the oldest
counts = {"x": 3, "y": 7}
print(max(counts, key=counts.get))                            # the key with the largest value
```

@trick A tuple as key, and a minus for "down"
Python compares tuples from left to right. So the most important thing comes first. The minus works only for numbers.
@end

**Two texts in different directions?** Sort twice, and begin with the less important one. Equal items keep their order, because the sort is stable.

```python run City up, name down
rows = [("Rome", "Ann"), ("Oslo", "Bob"), ("Rome", "Cat")]
rows.sort(key=lambda r: r[1], reverse=True)      # first the less important key
rows.sort(key=lambda r: r[0])                    # then the more important one
print(rows)
```

**Your own comparison of two items?** `functools.cmp_to_key` makes a key from a function that returns a negative number, 0, or a positive number. The classic is "join the numbers to the largest one":

```python run cmp_to_key
from functools import cmp_to_key
nums = ["3", "30", "34", "5", "9"]
nums.sort(key=cmp_to_key(lambda a, b: int(b + a) - int(a + b)))       # should b stand before a?
print("".join(nums))
```

## Worked example
@ladder rank_rows

@dry rank_rows

@say "Why not always lambda?"
"A lambda has no name in an error message, and it cannot be documented or tested alone. For a sort key it is perfect. For more than one short expression, I write a function."
@end

## Common mistakes
- **`list.sort()` returns `None`.** `sorted(x)` returns a new list.
- **`len(map(...))`.** An iterator has no length.
- **`key=-score`.** The key must be a function.
- **A lambda in a loop** that uses the loop variable. See [closures](#py-func).
- **Pickling a lambda.** `multiprocessing` cannot send it to another process.

## Practise
{{rank_rows}} {{pipeline}}
