title: Which search do I use?
lead: Binary search hides behind many stories. Three questions tell you whether it fits, what you search, and which template to write.
---
## Ask these questions, from top to bottom
@pic search-chooser

## Does binary search fit at all?
@steps
1. **What are the candidates?** Positions in a list, values between two numbers, or places for a cut.
2. **Can I ask each candidate a yes or no question?** For example: "Is this number at least the target?" or "Is this ship large enough?"
3. **Do the answers change only once?** You need a row such as no, no, yes, yes. If yes and no are mixed, binary search does not work.
@end

The third question is the important one. Sorted data is only one way to get such a row.

```text The same row in five problems
problem                candidate       question                     row
First 8 in the list    a position      nums[i] >= 8 ?               no  no  yes yes
Smallest ship          a capacity      enough for 5 days ?          no  no  yes yes
Square root of 17      a number        r × r <= 17 ?                yes yes no  no
Rotated, minimum       a position      nums[i] <= last number ?     no  no  yes yes
k-th smallest in grid  a value         at least k numbers up to v ? no  no  yes yes
```

## Clue words
| Words in the question | First idea |
|---|---|
| "sorted", "O(log n)" | [Exact value or border](#binary-search) |
| "first", "last", "how many times" in a sorted list | [First yes](#binary-search) or [bisect](#bisect) |
| "rotated", "mountain", "peak" | [Compare the middle with an end or a neighbour](#search-rotated) |
| "minimum speed", "smallest capacity", "at most k parts" | [Search the answer](#search-answer) |
| "minimise the largest", "maximise the smallest" | [Search the answer](#search-answer) |
| "median of two", "k-th smallest" in sorted data | [Search the cut or the value](#search-partition) |
| "value at time t", "random with weights" | [bisect](#bisect) on times or running totals |

@trick "Minimise the maximum" means: search the answer
Questions such as "make the largest part as small as possible" sound hard. Turn them around: "Can I do it so that no part is larger than x?" That check is usually an easy loop.
@end

## Which template?
| You want | Loop | Update |
|---|---|---|
| One exact value | `while lo <= hi` | `lo = mid + 1`, `hi = mid - 1` |
| The first yes | `while lo < hi` | `hi = mid`, `lo = mid + 1` |
| The last yes | `while lo < hi`, round **up** | `lo = mid`, `hi = mid - 1` |

You can always avoid the third one: the last yes is one place before the first no.

```python run The last yes with template 2
def first(n, yes):
    lo, hi = 0, n
    while lo < hi:
        mid = (lo + hi) // 2
        if yes(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo

last_ok = first(100, lambda r: r * r > 17) - 1     # first number that is too large, minus 1
print(last_ok)
```

## When it is the wrong tool
- **The list is not sorted and you search once.** A plain loop is O(n). Sorting first costs more, O(n log n).
- **You ask "is it there?" very often.** A [set](#hash-lookup) answers in O(1).
- **You add and remove items all the time.** Keeping a list sorted costs O(n) for each change.
- **The list is a linked list.** You cannot jump to the middle.

## Test it with two elements
Most binary search bugs appear when only two candidates are left. Before you say "done", run your loop by hand with a list of two numbers, once with the target on the left and once on the right.

```text nums = [1, 3], template 2, first number that is at least 3
lo  hi  mid  nums[mid]
0   2   1    3 >= 3  yes   hi = 1
0   1   0    1 >= 3  no    lo = 1
1   1                      stop, answer 1
```

If the same `lo` and `hi` come back twice, the loop never ends.
