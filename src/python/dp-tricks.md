title: All dynamic programming tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Patterns in one line each
| Pattern | The formula | Cost |
|---|---|---|
| [Stairs](#dp-basics) | `f(i) = f(i-1) + f(i-2)` | O(n), O(1) |
| [Take it or leave it](#dp-line) | `max(f(i-1), f(i-2) + x)` | O(n), O(1) |
| [Split a text](#dp-line) | `ok[j] = ok[i] and s[i:j] is a word` | O(n · L²) |
| [Fewest coins](#dp-pick) | `1 + min(f(a - coin))` | O(a · k) |
| [Each item once](#dp-pick) | `can[s] or can[s - x]`, from high to low | O(n · sum) |
| [Grid](#dp-grid) | above and left | O(R · C) |
| [Common subsequence](#dp-two) | equal: diagonal + 1, else max | O(m · n) |
| [Edit distance](#dp-two) | equal: diagonal, else 1 + min of three | O(m · n) |
| [Rising sequence](#dp-seq) | smallest end for each length, `bisect_left` | O(n log n) |
| [States](#dp-seq) | one value for each state | O(n) |
| [Viterbi](#dp-ai) | the best way into each state | O(n · k²) |
| [Knapsack](#dp-knap) | Backwards: each item once. Forwards: as often as you like | O(n · limit) |
| [Intervals](#dp-inter) | i backwards, j forwards, try every last choice | O(n²) to O(n³) |
| [Stocks](#dp-stock) | `hold, free = max(hold, free - p), max(free, hold + p)` | O(n) |
| [On a tree](#dp-more) | Return (with me, without me) | O(n) |
| [Sets](#dp-more) | A bitmask of the used things, for n up to 20 | O(2ⁿ · n) |

## Every trick
@@TRICKS Dynamic programming@@

## Code to write without thinking
```python Lines that save time
@cache                                                   # memory in one line
t = [[0] * (n + 1) for _ in range(m + 1)]                # a table
a, b = b, max(b, a + x)                                  # take it or leave it
for s in range(goal, x - 1, -1): can[s] |= can[s - x]    # each item once
best = [0] + [float("inf")] * amount                     # smallest number
k = bisect_left(ends, x)                                 # rising sequence
```

## Before you say "done"
1. Can you say in one sentence what `f(i)` means?
2. What was the last step?
3. Are the start values right: 1 way, 0 cost, True?
4. Cost: number of questions times work for one. Can you save a row?
