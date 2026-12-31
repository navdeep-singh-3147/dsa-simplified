title: Python tricks for arrays
lead: The small tools that make your code shorter and safer. Each one replaces a loop that people often get wrong.
---
## Loop without index mistakes
```python run Five ways to walk through a list
prices = [30, 45, 20]

print(list(enumerate(prices)))                  # index and value
print(list(enumerate(prices, 1)))               # count from 1
print(list(zip(prices, prices[1:])))            # neighbours
print(list(range(len(prices) - 1, -1, -1)))     # from the last index to 0
print(list(reversed(prices)))                   # values, backwards

for i, price in enumerate(prices):              # how you use it
    print(i, price)
```

@trick zip(a, a[1:]) gives all neighbours
It never runs past the end. "Is it sorted?" becomes `all(x <= y for x, y in zip(a, a[1:]))`. The slice is a copy, so it uses O(n) space.
@end

## Slices
```python run a[start:stop:step], where stop is not included
a = [10, 20, 30, 40, 50]
print(a[:2], a[2:])      # first 2, everything after them
print(a[-2:])            # last 2
print(a[::-1])           # reversed copy
print(a[1:4])            # indexes 1, 2, 3
print(a[3:99])           # no error past the end
a[1:3] = [0]             # replace two items by one
print(a)
```

`a[i:j]` has exactly `j - i` items, because `stop` is not included. That makes window lengths easy.

@trick a[-0:] is the whole list
`a[-k:]` gives the last `k` items, but with `k = 0` it gives everything, because `-0` is `0`. Use `a[len(a) - k:]` when `k` can be 0.
@end

## Swap and unpack
```python run No temporary variable needed
a = [1, 2, 3]
a[0], a[2] = a[2], a[0]
first, *rest = a
*start, last = a
print(a, first, rest, start, last)
```

@trick Python works out the right side first, then assigns from left to right
`a, b = b, a + b` is safe. But `nums[i], nums[nums[i]] = nums[nums[i]], nums[i]` is a bug: `nums[i]` has already changed when Python looks for the second place. Save the index first: `j = nums[i]`.
@end

## Sort with a key
```python run Sort by any rule
docs = [("intro", 0.71), ("pricing", 0.93), ("faq", 0.71)]
print(sorted(docs, key=lambda d: d[1], reverse=True))    # by score, best first
print(sorted(docs, key=lambda d: (-d[1], d[0])))         # by score, then name
a = [3, 1, 2]
order = sorted(range(len(a)), key=lambda i: a[i])        # indexes in sorted order
print(order)
```

- `sorted(a)` returns a new list. `a.sort()` changes `a` and returns `None`, so `a = a.sort()` destroys your list.
- A tuple as the key sorts by the first part, then by the second. A minus sign reverses one number.
- The sort is stable: equal items keep their order.

## Count and group
```python run Counter and defaultdict
from collections import Counter, defaultdict
c = Counter(["cat", "dog", "cat"])
print(c, c["bird"], c.most_common(1))     # a missing key counts as 0

groups = defaultdict(list)                # a missing key starts as []
for word in ["ant", "bee", "ape"]:
    groups[word[0]].append(word)
print(dict(groups))
```

Without imports, `d[x] = d.get(x, 0) + 1` counts just as well.

@trick Reading a defaultdict creates the key
`if d[x]:` adds `x` to a `defaultdict`. Use `if x in d:` when you only want to check. `Counter` does not have this problem.
@end

## Running totals, best values and binary search
```python run accumulate, any, all, bisect
from itertools import accumulate
from bisect import bisect_left, bisect_right
a = [3, 1, 4, 1, 5]
print(list(accumulate(a)))                 # running sum
print(list(accumulate(a, max)))            # largest so far
print(any(x > 4 for x in a), all(x > 0 for x in a))
print(max(range(len(a)), key=a.__getitem__))   # INDEX of the largest
s = [10, 20, 20, 30]
print(bisect_left(s, 20), bisect_right(s, 20)) # first place of 20, place after the last 20
```

`bisect` works only on a sorted list. `bisect_right - bisect_left` counts how often a value occurs, in O(log n).

## Start values
| You look for | Start with | Not with |
|---|---|---|
| The largest value | `float('-inf')` or `nums[0]` | `0`, wrong if all are negative |
| The smallest value | `float('inf')` or `nums[0]` | `0` |
| A sum | `0` | |
| A product | `1` | `0`, the product stays 0 |

## Negative numbers in division
```python run Rounding and remainder
print(7 // 2, -7 // 2, int(-7 / 2))
print(-1 % 5)
```

`//` rounds down, so `-7 // 2` is −4. `int()` cuts towards zero. The remainder `%` takes the sign of the right number, so `-1 % 5` is 4. That is useful for circles:

@trick % makes an array circular
`a[(i + 1) % n]` goes from the last item back to the first, and `a[(i - 1) % n]` goes from the first to the last.
@end

## Default values that remember
```python run The list is created once, not per call
def add(x, items=[]):
    items.append(x)
    return items
print(add(1), add(2))

def add_ok(x, items=None):
    items = [] if items is None else items
    items.append(x)
    return items
print(add_ok(1), add_ok(2))
```

Both calls of `add` return the same list, so you even see `[1, 2]` twice. Interviewers use this one as a quick question.

## How much Python is too much?
Short code is good if you can explain it. `[x for x in a if x > 0]` is fine. A line with three nested loops is not. When a library call **is** the question, such as `sorted` in "write merge sort", ask first: "May I use the built-in sort?"
