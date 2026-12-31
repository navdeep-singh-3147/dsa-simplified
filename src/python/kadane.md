title: Running best (Kadane)
lead: Walk once through the list and keep only the best result so far. Kadane's algorithm finds the largest subarray sum with two variables.
---
## The idea
You record your daily gains and losses. On day 10 you ask: "What is the best period that ends **today**?" There are only two choices:

1. **Continue** the best period that ended yesterday, and add today.
2. **Start again** with today only.

If yesterday's best period was negative, it only pulls you down. So you start again.

```text The whole algorithm in two lines
best ending here = max(x, best ending before + x)
best overall     = max(best overall, best ending here)
```

This is your first dynamic programming: the answer for today comes from the answer for yesterday.

## When to use it
- "Maximum sum of a subarray", "best profit", "largest gain".
- The decision at each element depends only on what came **before** it.
- You can describe the past with one or two numbers.

## Worked example 1: Maximum Subarray
@ladder max_subarray

**Watch the best solution run:**

@trace max_subarray.py | Maximum Subarray (Kadane)
ptr nums: i
win nums: start .. i
tab: i; x; cur before=cur_; cur=max(x, cur_ + x)
run: max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) | Normal case
run: max_subarray([-3, -1, -2]) | All negative
run: max_subarray([5]) | One number
---
def max_subarray(nums):
    cur = best = nums[0]
    start = 0                       #: Start with the first number, {nums[0]}, and not with 0.
    for i in range(1, len(nums)):
        x = nums[i]
        if cur + x < x:             #:* Continue gives {cur} + {x} = {cur + x}. Only {x} is better. Start again here. || Continue gives {cur} + {x} = {cur + x}, which is not worse than {x} alone. Continue.
            cur = x
            start = i
        else:
            cur += x
        best = max(best, cur)       #: The best subarray that ends at index {i} has the sum {cur}. The best overall is {best}.
    return best                     #: The end of the list.
@end

The green cells show the current period. The short version that you write in the interview does the same without `start`:

```python run The five-line version
def max_subarray(nums):
    cur = best = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best

print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]), max_subarray([-3, -1, -2]))
```

@trick Start with nums[0], not with 0
With `best = 0`, the list `[-3, -1, -2]` returns 0. But no subarray has the sum 0. The right answer is −1. "What if all numbers are negative?" is the test that interviewers try first.
@end

## Worked example 2: Best Time to Buy and Sell Stock
**Task.** Buy on one day and sell on a later day. Return the largest profit.

@ladder max_profit

**Watch the best solution run:**

@trace max_profit.py | Best Time to Buy and Sell Stock
ptr prices: day
tab: day; price=p; low before=low_; profit if sold today=p - low_; best
run: max_profit([7, 1, 5, 3, 6, 4]) | Normal case
run: max_profit([7, 6, 4]) | Prices only fall
run: max_profit([3, 8, 1, 2]) | Lowest price comes too late
---
def max_profit(prices):
    low, best = float('inf'), 0     #: No price seen yet, no profit yet.
    for day, p in enumerate(prices):
        best = max(best, p - low)   #:* Sell on day {day} for {p}? {"There is no earlier day to buy on" if low == float("inf") else f"The cheapest day before cost {low}, so the profit is {p - low}"}. The best profit is {best}.
        low = min(low, p)           #: The lowest price so far is {low}.
    return best                     #: If nothing was worth it, this is 0.
@end

The third input shows why `max(prices) - min(prices)` is wrong: the lowest price comes after the highest.

@trick Update the answer before you update the past
First use `low` for today's sale, then add today's price to `low`. It is the same order as "look up first, store second" in the hash map.
@end

## Variation: Maximum Product Subarray
For products, one change is needed. A large negative number can become the largest positive one after another minus sign. So keep the **largest and the smallest** product that end here.

```python run Keep both ends
def max_product(nums):
    best = hi = lo = nums[0]
    for x in nums[1:]:
        choices = (x, hi * x, lo * x)
        hi, lo = max(choices), min(choices)
        best = max(best, hi)
        print(f"x = {x:2}   hi = {hi:3}   lo = {lo:3}   best = {best}")
    return best

max_product([2, 3, -2, 4, -1])
```

In the third line `lo` falls to −48. In the last line it is multiplied by −1 and becomes the answer.

## More running values
| Question | Remember |
|---|---|
| Can you reach the end of a jump game? | the furthest index you can reach |
| Largest sum of non-neighbouring numbers | best with, and best without, the last number |
| Largest gap `nums[j] - nums[i]` with i < j | the smallest number so far |
| Second largest value | the two largest so far |

```python run Second largest different value in one pass
def second_largest(nums):
    first = second = float('-inf')
    for x in nums:
        if x > first:
            first, second = x, first
        elif first > x > second:
            second = x
    return second

print(second_largest([4, 9, 2, 9, 7]))
```

## Follow-ups
@q How do you return the subarray itself?
Keep `start` as in the dry run. When `cur` becomes a new `best`, save `(start, i)`.
@end
@q What if you may buy and sell as often as you like?
Add every rise from one day to the next: `sum(max(0, b - a) for a, b in zip(p, p[1:]))`.
@end

## Go deeper
### Kadane is dynamic programming
**Dynamic programming** means: solve small versions first, store the results, and build the next one from them. Here is Kadane with all results stored:

```python run Store every result, then see that you need only the last
def max_subarray(nums):
    best_end = [0] * len(nums)               # best sum that ENDS at i
    best_end[0] = nums[0]
    for i in range(1, len(nums)):
        best_end[i] = max(nums[i], best_end[i - 1] + nums[i])
    print(best_end)
    return max(best_end)

print(max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
```

Each value needs only the one before it. So the list shrinks to one variable. Remember this step, because you will use it in most dynamic programming problems.

@trick "Ends here" makes the choice small
"Best subarray" has n² candidates. "Best subarray that ends at i" has only two: start new, or continue. Fixing the end is the first thing to try when you do not see a rule.
@end

### The end is joined to the start
@ladder max_circular

@dry max_circular

### Furthest reach
**Task.** `nums[i]` is the longest jump from index `i`. Can you reach the end?

It is the same walk with one running value, now a position instead of a sum.

@ladder jump_game

**Watch the best solution run:**

@trace can_jump.py | Jump Game
ptr nums: i
win nums: 0 .. min(reach, len(nums) - 1)
tab: i; jump; reach
run: can_jump([2, 3, 1, 1, 4]) | Reaches the end
run: can_jump([3, 2, 1, 0, 4]) | Stuck at the zero
---
def can_jump(nums):
    reach = 0                        #: You stand at index 0.
    for i, jump in enumerate(nums):
        if i > reach:                #: Index {i} is beyond your reach of {reach}. You are stuck. || Index {i} is within reach.
            return False
        reach = max(reach, i + jump) #:* From here you get to {i} + {jump} = {i + jump}. The furthest reach is {reach}.
    return True                      #: Every index was within reach, also the last one.
@end

### Two states: with and without
Some rules need two running values. **House Robber:** take numbers with the largest sum, but never two neighbours.

```python run Best with and best without the last house
def rob(nums):
    take, skip = 0, 0
    for x in nums:
        take, skip = skip + x, max(take, skip)   # take x: the one before was skipped
    return max(take, skip)

print(rob([2, 7, 9, 3, 1]))
```

Stock problems with a waiting day or a fee work the same way. The states are "I own a share" and "I own none".

### Compare the family
| Question | Running value | Start new when |
|---|---|---|
| Largest sum | best sum that ends here | the old sum is negative |
| Largest product | largest and smallest product | always compare with x alone |
| Best profit | lowest price so far | never, only lower it |
| Can you reach the end | furthest index | never, only extend it |
| No two neighbours | best with, best without | choose the larger each time |

## Practise
{{max_subarray}} {{max_profit}} {{max_product}} {{max_circular}} {{jump_game}}
