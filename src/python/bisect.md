title: bisect, the built-in search
lead: Python has binary search in its standard library. It finds the place of a number in a sorted list, and with one small idea it also picks random items and reads old versions.
---
## The idea
`bisect` does not say "found" or "missing". It says **where a number belongs** in a sorted list. With duplicates there are two possible places: before the equal numbers, or after them.

```text Where does 7 belong?
index     0   1   2   3   4   5
nums      5   7   7   7   9   12
              ^           ^
              1           4
         bisect_left   bisect_right
```

- `bisect_left(nums, 7)` is 1: how many numbers are **smaller** than 7.
- `bisect_right(nums, 7)` is 4: how many numbers are **at most** 7.

Read the result as a count, and you never have to guess between the two.

## Four questions, one line each
| Question | Code | If there is none |
|---|---|---|
| First number that is at least x | `i = bisect_left(a, x)` | `i == len(a)` |
| First number that is larger than x | `i = bisect_right(a, x)` | `i == len(a)` |
| Last number that is at most x | `i = bisect_right(a, x) - 1` | `i == -1` |
| Last number that is smaller than x | `i = bisect_left(a, x) - 1` | `i == -1` |

```python run All four on one list
from bisect import bisect_left, bisect_right
a = [5, 7, 7, 7, 9, 12]
x = 7
print("at least 7:   index", bisect_left(a, x))
print("larger than 7: index", bisect_right(a, x))
print("at most 7:    index", bisect_right(a, x) - 1)
print("smaller than 7: index", bisect_left(a, x) - 1)
print("how many 7s:  ", bisect_right(a, x) - bisect_left(a, x))
print("is 8 there?   ", (i := bisect_left(a, 8)) < len(a) and a[i] == 8)
```

@trick Read bisect as a count
`bisect_left` counts the smaller numbers, `bisect_right` counts the smaller and equal ones. So "how many numbers lie between 10 and 20" is `bisect_right(a, 20) - bisect_left(a, 10)`.
@end

## The closest number
The closest number is one of two: the last one before x or the first one after it. So search once and compare two.

```python run Closest number in O(log n)
from bisect import bisect_left

def closest(a, x):
    i = bisect_left(a, x)
    around = a[max(0, i - 1):i + 1]          # at most two numbers
    return min(around, key=lambda v: abs(v - x))

print(closest([10, 20, 30], 24), closest([10, 20, 30], 1), closest([10, 20, 30], 99))
```

`max(0, i - 1)` keeps the slice right when `x` is smaller than everything. At the other end, the slice simply stops.

## Worked example 1: pick a random item with weights
**Task.** Item `i` should come out with the probability `weights[i] / sum(weights)`.

Lay the weights next to each other on a line. A random point falls into a long piece more often than into a short one. The ends of the pieces are running totals, so they are sorted.

```text Weights 1, 3, 2, 4 on a line of length 10
item      0 | 1  1  1 | 2  2 | 3  3  3  3 |
ends        1         4      6            10
point 5.5                 ^ the first end after 5.5 is 6, so item 2
```

@ladder weighted_pick

@dry weighted_pick

@trick Random choice with weights
Running totals plus `bisect_right(ends, random() * ends[-1])`. Language models use the same idea to pick the next token from its probabilities.
@end

## Worked example 2: a store that remembers
**Task.** Save values with a time. Later, read the value that was valid at any time.

@ladder time_map

@dry time_map

This is how feature stores for machine learning read data "as of" a date, so that a model never trains on values from the future.

## Search by a part of each item
Since Python 3.10, `key=` tells `bisect` what to compare. The list must be sorted by the same key. Give the search **the key value**, not a whole item.

```python run Find the first run that costs at least 50
from bisect import bisect_left
runs = [("small", 10), ("medium", 45), ("large", 80)]
i = bisect_left(runs, 50, key=lambda r: r[1])
print(i, runs[i])
```

In an older version, build a list of the keys first: `costs = [r[1] for r in runs]`.

`key=` also turns `bisect` into template 2. `range` acts as a sorted list that needs no memory:

```python run Search the answer in one line
from bisect import bisect_left

piles, h = [3, 6, 7, 11], 8
fast_enough = lambda s: sum((p + s - 1) // s for p in piles) <= h
print(1 + bisect_left(range(1, max(piles) + 1), True, key=fast_enough))
```

`False` counts as smaller than `True`, so the row no, no, yes, yes is sorted. In an interview, write the loop by hand first and mention this version afterwards.

## Keep a list sorted
`insort(a, x)` finds the place in O(log n), but then it moves everything after it: O(n).

```python run insort
from bisect import insort
a = [10, 20, 40]
insort(a, 30)
print(a)
```

It is fine for some thousand items. If you add and remove all the time, say "I would use a heap" or "a balanced tree", and explain why.

## Common mistakes
- **Searching an unsorted list.** There is no error, only a wrong result.
- **Reading `a[i]` without a check.** `i` can be `len(a)`.
- **Forgetting that −1 is a valid index.** `a[bisect_right(a, x) - 1]` returns the **last** item when nothing is small enough.
- **Passing an item together with `key=`.** The search value must already be the key.

@say If they ask "May I use bisect?"
"In real code I would use bisect_left. I can also write the loop, it is six lines. Which one do you want to see?"
@end

## Practise
{{weighted_pick}} {{time_map}} {{search_insert}}
