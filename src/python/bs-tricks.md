title: All binary search tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## One line for each kind
| Kind | One line | Cost |
|---|---|---|
| [Exact value](#binary-search) | `lo <= hi`, both ends move past `mid` | O(log n) |
| [Border](#binary-search) | `lo < hi`, keep `mid` when it is a yes | O(log n) |
| [bisect](#bisect) | Left counts smaller ones, right counts smaller and equal | O(log n) |
| [Rotated](#search-rotated) | One half is always sorted. Find out which one | O(log n) |
| [Peak](#search-rotated) | Go to the larger neighbour | O(log n) |
| [Search the answer](#search-answer) | Smallest that is enough: first yes of a check | O(check × log range) |
| [Two lists](#search-partition) | Search how many numbers one list gives | O(log of the shorter one) |

## Every trick
@@TRICKS Binary search@@

## Code to write without thinking
```python First yes, the one template that solves most of them
def first_yes(lo, hi, yes):          # hi means: there is none
    while lo < hi:
        mid = (lo + hi) // 2
        if yes(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo
```

## Before you say "done"
1. Does it work with an empty list, one element and two elements?
2. Does the range become smaller in **every** branch?
3. What do you return when there is no answer?
4. Does the check change only once, and can you say why?
5. Is the range right? For a ship, `lo` is the heaviest package and not 1.
