title: The knapsack family
lead: Choose items for a limited space. Dozens of questions are this problem in another dress. Learn to see it, and learn two loops.
---
## The idea
You pack a suitcase with a limit of 20 kilos. Each thing has a weight and a value for you. For each thing there is one question: **take it or leave it?**

Nobody can look at all combinations: with 40 things, there are a trillion. But two different choices that use the same space are equally good for the rest, if their value is the same. So you only need the **best value for each amount of space**.

## Worked example 1: each item once
@ladder knapsack

@dry knapsack

@trick Backwards once, forwards again and again
Inner loop from large to small: each item is used **at most once**. From small to large: as **often** as you like. One word in the code, two different problems. Say which one you need, and why.
@end

```python run The same loops, two directions
def best(items, limit, once):
    t = [0] * (limit + 1)
    for weight, value in items:
        steps = range(limit, weight - 1, -1) if once else range(weight, limit + 1)
        for w in steps:
            t[w] = max(t[w], t[w - weight] + value)
    return t[limit]

print(best([(3, 5), (5, 9)], 10, once=True), best([(3, 5), (5, 9)], 10, once=False))
```

### Which items did you take?
Keep the table for each number of items. Then go back: if the value changed in this row, the item was taken.

```python run The best texts for a prompt with a token limit
def choose(items, limit):
    """items: (name, tokens, usefulness)"""
    rows = [[0] * (limit + 1)]
    for _, size, use in items:
        last = rows[-1]
        rows.append([max(last[w], last[w - size] + use if size <= w else 0) for w in range(limit + 1)])
    w, taken = limit, []
    for i in range(len(items), 0, -1):
        if rows[i][w] != rows[i - 1][w]:             # this item made a difference
            taken.append(items[i - 1][0])
            w -= items[i - 1][1]
    return rows[-1][limit], taken[::-1]

print(choose([("intro", 5, 9), ("faq", 4, 6), ("prices", 4, 7), ("note", 1, 1)], 8))
```

## Worked example 2: plus and minus
@ladder target_sum

@dry target_sum

@trick Two groups are one choice
If everything belongs to one of two groups, the sum of the first group decides the second one. So "split into two groups" is always "choose a subset with the sum ...".
@end

## Worked example 3: as often as you like
@ladder perfect_squares

@dry perfect_squares

## The family
| Question | Each item | Combine with | Start |
|---|---|---|---|
| Best value for a bag | once | `max` | 0 |
| [Two equal halves](#dp-pick): possible? | once | `or` | `t[0] = True` |
| Target sum: how many ways? | once | `+` | `t[0] = 1` |
| [Fewest coins](#dp-pick) | often | `min` | 0, others infinity |
| [Ways to pay](#dp-pick) | often | `+` | `t[0] = 1` |
| Cut a stick for the best price | often | `max` | 0 |
| Two limits (zeros and ones, LC 474) | once | `max` | a table with two dimensions |

### The smallest difference of two groups
"Split the numbers into two groups so that the sums are as close as possible." Find all sums that are possible, and take the one that is closest to half. All sums fit into the bits of **one** number:

```python run All possible sums in one integer
def smallest_gap(nums):
    sums = 1                                 # bit s is 1: the sum s is possible
    for x in nums:
        sums |= sums << x                    # every old sum, plus x
    total = sum(nums)
    return min(total - 2 * s for s in range(total // 2 + 1) if sums >> s & 1)

print(smallest_gap([2, 7, 4, 1, 8, 1]), smallest_gap([31, 26, 33, 21, 40]))
```

@say "What is the complexity? Is it polynomial?"
"O(n · limit). That looks polynomial, but it depends on the **value** of the limit, not on its number of digits. So it is called pseudo-polynomial. With a limit of 10¹², this table is impossible. With few items, I would then use a dictionary of reachable sums."
@end

## Common mistakes
- **The wrong direction** of the inner loop.
- **Greedy by value per kilo.** It is right only if you may cut items into pieces.
- **`t[0] = 0` when you count ways.** The empty choice is one way.
- **Zeros in the input.** They double the number of ways.

## Practise
{{knapsack}} {{target_sum}} {{perfect_squares}} {{partition_equal}} {{coin_change}} {{coin_ways}}
