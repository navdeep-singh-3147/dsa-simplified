title: Pick items for a sum
lead: Coins, weights, two equal halves: all of them ask which sums you can reach. One row with an entry for each sum is enough.
---
## The idea
You have a bag for 10 kg and some things. For each thing you decide: take it or not. In place of remembering what is in the bag, remember only the **total weight**. Two ways to the same weight have the same future.

This family is called **knapsack** (a backpack).

## Two questions decide the loops
| Each item ... | Inner loop goes | Why |
|---|---|---|
| once | from high to low | You read values from **before** this item |
| as often as you want | from low to high | You may read values that already use it |

| You count ... | Outer loop |
|---|---|
| combinations (order does not matter) | items |
| orders (order matters) | sums |

```python run The same numbers, four results
def reach(nums, goal, again):
    ways = [1] + [0] * goal
    for x in nums:                                       # items outside: combinations
        sums = range(x, goal + 1) if again else range(goal, x - 1, -1)
        for s in sums:
            ways[s] += ways[s - x]
    return ways[goal]

def orders(nums, goal):
    ways = [1] + [0] * goal
    for s in range(1, goal + 1):                         # sums outside: orders
        ways[s] = sum(ways[s - x] for x in nums if x <= s)
    return ways[goal]

print("each once      ", reach([1, 2, 3], 4, False))     # 1+3
print("again          ", reach([1, 2, 3], 4, True))      # 1111 112 22 13
print("orders         ", orders([1, 2, 3], 4))
```

## Worked example 1: the fewest coins
@ladder coin_change

@dry coin_change

@trick Break greedy with one example
"With the coins 1, 3 and 4 and the amount 6, the largest coin first gives 4 + 1 + 1. But 3 + 3 is better." Have this example ready.
@end

## Worked example 2: the number of ways to pay
@ladder coin_ways

@dry coin_ways

## Worked example 3: two equal halves
@ladder partition_equal

@dry partition_equal

@trick Turn the question around
"Split into two equal groups" is "find a subset with half of the total". "Give each number a plus or a minus to reach T" is "find a subset with the sum (total + T) / 2". Look for the subset behind the story.
@end

## Go deeper: weights and values
The classic knapsack: each item has a weight and a value, and the bag has a limit.

```python run Best value for a bag
def best_value(items, limit):
    best = [0] * (limit + 1)
    for weight, value in items:
        for w in range(limit, weight - 1, -1):           # each item once
            best[w] = max(best[w], best[w - weight] + value)
    return best[limit]

# texts for a prompt: (tokens, usefulness), with a budget of 8 tokens
print(best_value([(5, 9), (4, 6), (4, 7), (1, 1)], 8))
```

Choosing the most useful texts for a limited prompt is exactly this problem.

## Common mistakes
- **The wrong direction** of the inner loop. Then an item is used twice.
- **The wrong order** of the loops. Then `1 + 2` and `2 + 1` are counted as two ways.
- **Forgetting that the cost depends on the number itself.** O(n · sum) is slow if the sum is a billion.

## Practise
{{coin_change}} {{coin_ways}} {{partition_equal}}
