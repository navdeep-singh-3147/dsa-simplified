title: Which pattern do I use?
lead: All backtracking solutions look alike. One question decides the loop: does the order matter?
---
## Ask these questions, from top to bottom
@choose
col: The order does not matter | Subsets, combinations, sums.
bt-basics | Take it or leave it | Two calls for each item
bt-choose | Loop from a start position | Only forward, no doubles
col: The order matters | All orders, schedules.
bt-order | Loop from 0, with a used set | Every free item can be next
col: You build it part by part | Brackets, cutting a text.
bt-build | Only allowed steps | The next part, then the rest
col: It lives on a board | Words in a grid, queens, Sudoku.
bt-grid | Mark and restore | Sets for rows, columns, diagonals
@end

## One template, four loops
| Task | Loop | Next call |
|---|---|---|
| Subsets, each item once | `for i in range(start, n)` | `go(i + 1)` |
| Combinations, items can repeat | `for i in range(start, n)` | `go(i)` |
| Orders | `for i in range(n)` if not used | `go()` |
| With equal items | sort first, skip `i > start and a[i] == a[i - 1]` | `go(i + 1)` |

@trick Start position or used set
Order does not matter: **start position**. Order matters: **used set**. This one decision gives you the right loop.
@end

## Clue words
| Words in the question | First idea |
|---|---|
| "all subsets", "all combinations" | [Choose](#bt-choose) |
| "all orders", "arrange" | [Order](#bt-order) |
| "all valid ...", "generate" | [Build](#bt-build) |
| "split into parts that are ..." | [Build](#bt-build) |
| "find the word in the grid", "place" | [Board](#bt-grid) |
| "how many ways", "minimum" | [Dynamic programming](#dp-map) |

## Where can you cut?
Cutting branches early is the only thing that makes backtracking fast.

1. **The rest is too small.** Sort, and stop the loop with `break`.
2. **The part is already wrong.** Check it before the call, not at the end.
3. **The same thing again.** Skip equal items in one loop.
4. **Hard things first.** Choose the place with the fewest options first, as in Sudoku.

## Three tests for every solution
1. An empty input. Is the result `[]` or `[[]]`?
2. Equal items.
3. An impossible target.
