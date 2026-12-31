title: All tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Patterns in one line each
| Pattern | One line | Cost |
|---|---|---|
| [Hash map](#hash-lookup) | Look up the partner first, store second | O(n) time, O(n) space |
| [Two pointers](#two-pointers) | Sorted: too small moves left, too large moves right | O(n), O(1) |
| [Sliding window](#sliding-window) | Grow right, shrink left while the rule says so | O(n), O(1) or O(k) |
| [Prefix sums](#prefix-sums) | Sum = running total minus an earlier one, start with {0: 1} | O(n), O(n) |
| [Running best](#kadane) | Continue or start again, start with nums[0] | O(n), O(1) |
| [Binary search](#binary-search) | Drop the half that cannot hold the answer | O(log n), O(1) |
| [Search the answer](#search-answer) | Smallest value that is enough: find the first yes | O(check × log range) |
| [Intervals](#intervals) | Join: sort by start. Keep the most: sort by end | O(n log n), O(n) |
| [Sort first](#sort-first) | Related items become neighbours | O(n log n) |
| [In place](#in-place) | Read and write pointers, reversals, index as a table | O(n), O(1) |
| [Matrix](#matrix) | Transpose, four walls, list of directions | O(rows × columns) |

## Every trick
@@TRICKS@@

## Code to write without thinking
```python Eight lines that save time
for i, x in enumerate(nums): ...              # index and value
for a, b in zip(nums, nums[1:]): ...          # neighbours
count[x] = count.get(x, 0) + 1                # count without imports
nums[l], nums[r] = nums[r], nums[l]           # swap
length = right - left + 1                     # both ends included
grid = [[0] * cols for _ in range(rows)]      # a safe grid
best = float('-inf')                          # start value for a maximum
i = (i + 1) % n                               # go around a circle
```

## Before you say "done"
1. Is the empty list handled?
2. Does a list with one element work?
3. Do all branches move a pointer?
4. Is the length `right - left + 1`?
5. Did you change the caller's list by accident?
6. Did you say time **and** space, with the reason?
