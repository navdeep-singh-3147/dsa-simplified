title: Which pattern do I use?
lead: The pattern follows from one thing: what do you have to know to ask the small question? One position, a position and a rest, or two positions?
---
## Ask these questions, from top to bottom
@choose
col: One position | "The best up to item i."
dp-line | One line | Take it or leave it, cut a text
dp-seq | A sequence | Ends here, or a state for each day
col: A position and a rest | Coins, weights, sums.
dp-pick | Pick items | One row for all sums
col: Two positions | A grid, or two texts.
dp-grid | Grid | From above or from the left
dp-two | Two texts | Equal letters go diagonally
col: Hidden states | Labels, tags, speech.
dp-ai | Viterbi | The best way into each state
@end

## Clue words
| Words in the question | First idea |
|---|---|
| "how many ways" | DP. The start value is 1 |
| "the smallest number", "the largest sum" | DP with min or max |
| "is it possible" | DP with True and False |
| "not next to each other" | [Take it or leave it](#dp-line) |
| "split into words" | [One line](#dp-line) |
| "coins", "capacity", "two equal halves" | [Pick items](#dp-pick) |
| "choose items", "two groups", "plus or minus" | [Knapsack family](#dp-knap) |
| "from i to j", "burst", "merge neighbours", "palindrome" with gaps | [Intervals](#dp-inter) |
| "only right or down" | [Grid](#dp-grid) |
| "change one text into another", "common" | [Two texts](#dp-two) |
| "rising", "increasing" | [Ends here](#dp-seq) |
| "buy and sell with a rule" | [Stock problems](#dp-stock) |
| "in a tree", or n is at most 20 | [Trees and sets](#dp-more) |
| "most likely sequence" | [Viterbi](#dp-ai) |

@trick Read the limits
n ≤ 20: trying everything is fine. n ≤ 1,000: a table with two dimensions. n ≤ 100,000: one dimension, perhaps with binary search. The limits often tell you the pattern.
@end

## Ways, best, possible: one frame
| The question | Join with | Start | Not possible |
|---|---|---|---|
| How many ways? | `+` | 1 | 0 |
| Smallest? | `min(...) + cost` | 0 | infinity |
| Largest? | `max(...) + value` | 0 | minus infinity |
| Possible? | `or` | True | False |

So "fewest coins" and "number of ways to pay" have almost the same code.

## Three tests for every solution
1. The smallest input: an empty list, amount 0, one letter.
2. A case where greedy is wrong, such as coins `[1, 3, 4]` with 6.
3. Not possible: what do you return?
