title: Prefix sums
lead: Store the running total once. After that, the sum of any stretch is one subtraction, and negative numbers are no problem.
---
## The idea
Your car's odometer shows the total distance since the car was new. How far did you drive between Monday and Friday? You do not add up each trip. You subtract: Friday's reading minus Monday's reading.

A **prefix sum** is that odometer for a list: `pre[i]` is the sum of the first `i` numbers.

```text Example
nums =      [5, 3, 8, 6]
pre  =  [0,  5, 8, 16, 22]

sum of nums[1..3]  =  3 + 8 + 6  =  pre[4] - pre[1]  =  22 - 5  =  17
```

**Sum from `i` to `j`, both included = `pre[j + 1] - pre[i]`.**

@trick Put a 0 in front
With `pre[0] = 0`, a stretch that starts at index 0 needs no special case. The list `pre` then has one more item than `nums`.
@end

## When to use it
- Many questions about the sum from `i` to `j`.
- "How many subarrays have a sum of **exactly** k?"
- Subarray sums with **negative numbers**, where a window fails.
- "Everything except this element."

## Worked example 1: Subarray Sum Equals K
**Task.** Count the subarrays with a sum of exactly `k`. Numbers can be negative.

**The key idea in three steps:**

@steps
1. A subarray sum is one running total minus an earlier one: `total - earlier`.
2. We want `total - earlier = k`. So the earlier total must have been `total - k`.
3. How often have we seen the running total `total - k`? Keep the counts in a dict, and look it up. That is Two Sum again, on running totals.
@end

```text What the numbers mean
nums   =     1   2   3  -3   3        k = 3
total  = 0   1   3   6   3   6

At total 6 (index 2): look for 6 - 3 = 3. It was seen once, after [1, 2].
So the piece after it, [3], has the sum 3.
```

@ladder subarray_sum

**Watch the best solution run:**

@trace subarray_sum.py | Subarray Sum Equals K
hide: k
ptr nums: i
tab: i; x; total; look for=total - k; found=seen_.get(total - k, 0); count
run: subarray_sum([1, 2, 3, -3, 3], 3) | With a negative number
run: subarray_sum([0, 0], 0) | Zeroes
run: subarray_sum([3], 3) | Starts at index 0
---
def subarray_sum(nums, k):
    seen = {0: 1}               #: Before the first number the total is 0. We have seen it once.
    total = count = 0
    for i, x in enumerate(nums):
        total += x              #: Add {x}. The running total is {total}.
        count += seen.get(total - k, 0)          #:* We need an earlier total of {total} − {k} = {total - k}. It was seen {seen.get(total - k, 0)} time(s), so the count is {count}.
        seen[total] = seen.get(total, 0) + 1     #: Remember the total {total}. It was now seen {seen[total]} time(s).
    return count                #: Every end position is done.
@end

@trick Never forget {0: 1}
It stands for "nothing taken yet". Without it, you miss every subarray that starts at index 0. Try the third input above: `[3]` with k = 3 would give 0.
@end

**Why a dict of counts and not a set?** With negative numbers or zeroes, the same total can appear several times. Each time gives another subarray. The input `[0, 0]` shows this.

## Worked example 2: Product of Array Except Self
**Task.** For each position, return the product of all other numbers, without division.

@ladder product_except_self

**Watch the best solution run:**

@trace product_except_self.py | Product of Array Except Self
ptr nums: i
ptr out: i
tab: i; out[i]; left; right=right if 'right' in dir() else '-'
run: product_except_self([1, 2, 3, 4]) | Normal case
run: product_except_self([2, 0, 5]) | With a zero
---
def product_except_self(nums):
    out = [1] * len(nums)
    left = 1                            #: `left` is the product of everything before the current index. Nothing yet, so 1.
    for i, x in enumerate(nums):
        out[i] = left                   #: First pass. Everything left of index {i} gives {left}. Store it.
        left *= x                       #: Include {x} for the next index: `left` = {left}.
    right = 1                           #: Second pass, from the right. `right` is the product of everything after the current index.
    for i in range(len(nums) - 1, -1, -1):
        out[i] *= right                 #: Index {i}: left part {out_[i]} × right part {right} = {out[i]}.
        right *= nums[i]                #: Include {nums[i]} for the next index: `right` = {right}.
    return out                          #: Both passes are done.
@end

**Why not divide the total product by `nums[i]`?** One zero in the list makes that a division by zero. Interviewers forbid it for this reason.

## The opposite tool: difference array
Prefix sums answer many **questions** about ranges. A **difference array** does many **changes** to ranges.

**Example.** GPU jobs run from hour `start` to hour `end`, and each needs some GPUs. How many GPUs are in use each hour? Do not add to every hour of every job. Write only the changes: plus at the start, minus at the end. The running total then gives the use per hour.

```python run GPUs in use per hour
from itertools import accumulate

jobs = [(1, 4, 8), (2, 6, 4), (5, 7, 16)]        # start, end (not included), GPUs
change = [0] * 9
for start, end, gpus in jobs:
    change[start] += gpus
    change[end] -= gpus
print("change:", change)
print("in use:", list(accumulate(change)))
print("peak:  ", max(accumulate(change)))
```

With J jobs and H hours this costs O(J + H) instead of O(J × H).

@trick Many range updates: mark the two ends, then add up once
`change[start] += v` and `change[end + 1] -= v` if `end` is included, or `change[end] -= v` if it is not. Mixing these two up is the most common mistake here.
@end

## In two dimensions
The same trick works for grids: `pre[r][c]` holds the sum of the rectangle above and to the left. The sum of any rectangle then needs four lookups:

```text Take the large rectangle, remove two parts, add back what you removed twice
sum = pre[r2+1][c2+1] - pre[r1][c2+1] - pre[r2+1][c1] + pre[r1][c1]
```

Know that it exists. Write it only if they ask.

## Common mistakes
- **Store before you look up.** With `k = 0`, each total would find itself and the count is too high.
- **Off by one.** `pre[j + 1] - pre[i]`, not `pre[j] - pre[i]`.
- **A sliding window on negative numbers.**

## Follow-ups
@q Return the longest subarray with sum k, not the count?
Store the **first** index of each running total, and never overwrite it.

```python run Longest instead of how many
def longest_with_sum(nums, k):
    first = {0: -1}                  # total 0 before index 0
    total = best = 0
    for i, x in enumerate(nums):
        total += x
        if total - k in first:
            best = max(best, i - first[total - k])
        first.setdefault(total, i)   # keep the first index only
    return best

print(longest_with_sum([1, 2, 3, -3, 3], 3))
```
@end
@q Count subarrays whose sum is divisible by k?
Two running totals with the same remainder have a difference that is divisible by k. So count remainders instead of totals.

```python run Count remainders
def divisible(nums, k):
    seen = {0: 1}
    total = count = 0
    for x in nums:
        total += x
        r = total % k                # never negative in Python
        count += seen.get(r, 0)
        seen[r] = seen.get(r, 0) + 1
    return count

print(divisible([4, 5, 0, -2, -3, 1], 5))
```
@end

## Go deeper
### Change the values until the question becomes a sum
**Task.** Find the longest subarray with as many 0s as 1s.

This does not look like a sum. But if a 0 counts as −1, "as many 0s as 1s" means "sum 0".

@ladder equal_zero_one

**Watch the best solution run:**

@trace longest_equal.py | Contiguous Array
ptr nums: i
tab: i; x; total; first seen at=first_.get(total, '-'); best
run: longest_equal([0, 0, 1, 0, 1, 1]) | Normal case
run: longest_equal([1, 1]) | Never balanced
---
def longest_equal(nums):
    first = {0: -1}                  #: The total is 0 before the list starts. Call this position −1.
    total = best = 0
    for i, x in enumerate(nums):
        total += 1 if x == 1 else -1     #: A {x} counts as {1 if x == 1 else -1}. The running total is {total}.
        if total in first:           #:* The total {total} was first seen at index {first[total]}. The part after it is balanced and has the length {i - first[total]}. || The total {total} is new.
            best = max(best, i - first[total])
        else:
            first[total] = i         #:* Remember index {i} for the total {total}.
    return best                      #: The longest balanced part has the length {best}.
@end

@trick Give each element a value of your own
"More A than B", "as many X as Y", "at least half": let one side count +1 and the other −1. Then it is a question about running totals.
@end

### Count the rests
@ladder divisible_sums

@dry divisible_sums

### Sums of rectangles
For a grid, `pre[r][c]` is the sum of everything above and to the left. Build it once, then each rectangle needs four lookups:

```python run Any rectangle in O(1)
def build(m):
    R, C = len(m), len(m[0])
    pre = [[0] * (C + 1) for _ in range(R + 1)]
    for r in range(R):
        for c in range(C):
            pre[r + 1][c + 1] = m[r][c] + pre[r][c + 1] + pre[r + 1][c] - pre[r][c]
    return pre

def rectangle(pre, r1, c1, r2, c2):           # both corners included
    return pre[r2 + 1][c2 + 1] - pre[r1][c2 + 1] - pre[r2 + 1][c1] + pre[r1][c1]

pre = build([[1, 2, 3],
             [4, 5, 6],
             [7, 8, 9]])
print(rectangle(pre, 0, 0, 1, 1), rectangle(pre, 1, 1, 2, 2))
```

The minus and plus correct double counting. When you remove the part above and the part on the left, their shared corner is removed twice. So add it back once.

### Not only sums
A prefix works for every operation that you can undo:

| Operation | Undo with | Works? |
|---|---|---|
| Sum | minus | yes |
| XOR | XOR again | yes |
| Product | division | only without zeroes |
| Counts per value | minus, one list per value | yes |
| Maximum | nothing | no, use another tool |

### Prefix sums plus binary search
With positive numbers, the running totals are sorted. So you can search in them. One use is a random choice with weights, for example when you sample a token by its probability:

```python run Pick an index by weight
import random
from bisect import bisect_right
from itertools import accumulate

weights = [1, 3, 6]                       # chances 10%, 30%, 60%
totals = list(accumulate(weights))        # [1, 4, 10]
random.seed(0)

def pick():
    return bisect_right(totals, random.random() * totals[-1])

picks = [pick() for _ in range(10_000)]
print(totals, [round(picks.count(i) / 10_000, 2) for i in range(3)])
```

## Practise
{{subarray_sum}} {{product_except_self}} {{range_sum}} {{car_pooling}} {{equal_zero_one}} {{divisible_sums}}
