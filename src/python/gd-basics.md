title: How greedy works
lead: Always take what looks best now, and never go back. Fast and short, but only right if you can say why.
---
## The idea
You eat at a buffet with one small plate and want the most expensive food. You take the best piece first, then the next best. If pieces can be cut, this is perfect. If they cannot, a large piece can block two smaller ones that are worth more together.

So greedy is sometimes perfect and sometimes wrong, with almost the same story. The interviewer wants to see whether you **know the difference**.

| | Greedy | [Dynamic programming](#dp-basics) |
|---|---|---|
| Decision | Once, never changed | All options are compared |
| Speed | Mostly O(n log n) | O(n²) or more |
| Right? | Only with a reason | Always |
| Code | 5 to 10 lines | 10 to 20 lines |

```python run The same greedy, right and wrong
def greedy(amount, coins):
    n = 0
    for c in sorted(coins, reverse=True):
        n, amount = n + amount // c, amount % c
    return n

def safe(amount, coins):
    best = [0] + [float("inf")] * amount
    for a in range(1, amount + 1):
        best[a] = 1 + min(best[a - c] for c in coins if c <= a)
    return best[amount]

print("coins 1, 2, 5:", greedy(13, [1, 2, 5]), safe(13, [1, 2, 5]))
print("coins 1, 3, 4:", greedy(6, [1, 3, 4]), safe(6, [1, 3, 4]))
```

## How do you know that it is right?
Three arguments. One sentence is enough in an interview.

@steps
1. **Swap:** "Take any best solution. If I replace its first choice by my greedy choice, it does not get worse." Used for meetings, spanning trees and Huffman.
2. **No freedom:** "This item has only one possible place, so I decide it first." Used for the smallest card and the last place of a letter.
3. **Never behind:** "After every step, my solution is at least as far as any other." Used for jumps.
@end

@trick Search for a counterexample first
Take two minutes and three small numbers. `[1, 3, 4]` for the amount 6 kills greedy at once. If you find no such case, look for the reason. If you find neither, take dynamic programming.
@end

## How do you find the rule?
Compare **two neighbours**. When is it better to swap them? The answer is the sort key.

**Task.** Each job has a duration and a weight. You want the smallest sum of weight · end time. Which order?

If a comes before b, then b waits for a: cost a.time · b.weight. The other way around it costs b.time · a.weight. So a goes first if a.time / a.weight is smaller.

```python run Find the key, then test it against all orders
from itertools import permutations
import random

def cost(order):
    now = total = 0
    for time, weight in order:
        now += time
        total += weight * now
    return total

random.seed(1)
ok = all(cost(sorted(jobs, key=lambda j: j[0] / j[1])) == min(map(cost, permutations(jobs)))
         for jobs in ([(random.randint(1, 9), random.randint(1, 9)) for _ in range(5)] for _ in range(100)))
print("greedy is right in 100 random tests:", ok)
```

@trick Test against brute force
A random test with tiny inputs finds a wrong greedy in seconds. Say that you would do this. In a practical round, really do it.
@end

## Worked example: Huffman codes
@ladder huffman

@dry huffman

## Which greedy pattern?
| The question | Pattern |
|---|---|
| "How far can I get?", "fewest jumps", fuel | [Reach](#gd-reach) |
| Pair people, boats, cookies, two cities | [Match two sides](#gd-pairs) |
| Cut into parts, groups of cards, candies | [Cut and group](#gd-split) |
| As many meetings as possible, arrows, rooms | [Intervals](#intervals) |
| The largest again and again | [Heap](#hp-greedy) |
| Connect everything for the lowest price | [Spanning tree](#gr-mst) |
| Remove digits for the smallest number | [Monotonic stack](#st-mono) |

@say The sentence that they want to hear
"I sort by the end time. This is safe, because the meeting that ends first leaves the most room. If a best solution began with another one, I could swap it without losing anything."
@end

## Common mistakes
- **No reason.** "It looks right" is not enough.
- **The wrong key.** Sorting by the start, by the length or by the value per kilo.
- **Greedy for the [0/1 knapsack](#dp-knap).** It is right only if you may cut the items.

## Practise
{{huffman}} {{erase_overlap}} {{task_scheduler}}
