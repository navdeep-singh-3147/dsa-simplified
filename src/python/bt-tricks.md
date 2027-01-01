title: All backtracking tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Patterns in one line each
| Pattern | One line | Cost |
|---|---|---|
| [Subsets](#bt-basics) | Without it, then with it | O(n · 2ⁿ) |
| [Combinations](#bt-choose) | Loop from `start`, `go(i)` or `go(i + 1)` | exponential |
| [Equal items](#bt-choose) | Sort, skip `i > start` with the same value | less |
| [Orders](#bt-order) | Loop over all, with a `used` set | O(n · n!) |
| [Valid texts](#bt-build) | Add only what is allowed | O(4ⁿ / √n) for brackets |
| [Cut a text](#bt-build) | First part, check, then the rest | O(n · 2ⁿ) |
| [Word in a grid](#bt-grid) | Mark, four directions, restore | O(R · C · 3ᵐ) |
| [Queens](#bt-grid) | Row by row, sets for columns and diagonals | at most O(n!) |

## Every trick
@@TRICKS Backtracking@@

## Code to write without thinking
```python Lines that save time
out.append(path[:])                                      # a copy
path.append(x); go(i + 1); path.pop()                    # choose, go on, undo
if i > start and nums[i] == nums[i - 1]: continue        # no doubles
if nums[i] > left: break                                 # the list is sorted
letter, grid[r][c] = grid[r][c], "#"                     # mark
grid[r][c] = letter                                      # restore
```

## Before you say "done"
1. Is each result a copy?
2. Does every change have its undo?
3. Did you name the number of results: 2ⁿ or n!?
4. Where do you cut, and is the check before the call?
