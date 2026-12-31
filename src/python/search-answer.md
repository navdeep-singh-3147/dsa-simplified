title: Search the answer
lead: There is no list at all. You search the smallest value that is enough, or the largest one that is allowed. This form separates good candidates, because nobody tells you that it is binary search.
---
## The idea
You set the speed of a conveyor belt. Too slow, and the work is not finished. If speed 50 is enough, then 51 is enough too. So you do not have to test every speed:

```text All possible answers, from small to large
speed      1   2   3   4   5   6   7
enough?    no  no  no  YES yes yes yes
                       ^ the first yes is the answer
```

That is a sorted row of no and yes. [Template 2](#binary-search) finds the border.

## When to use it
- The question asks for the **smallest** or **largest** value that fulfils a condition.
- One candidate is easy to check, often with a simple loop.
- The condition changes **only once** when the value grows.

@steps
1. **Which numbers can be the answer?** Set `lo` and `hi`.
2. **Can you check one candidate?** Write a function that returns yes or no.
3. **Does it change only once?** Say why: "If x is enough, x + 1 is too."
4. **First yes or last yes?** The smallest that is enough is the first yes. The largest that is allowed is the last yes.
@end

## Worked example 1: the slowest speed that is enough
**Task.** Koko eats bananas from piles, at most `speed` per hour and from one pile per hour. What is the smallest speed that finishes in `h` hours?

@ladder eating_speed

**Watch the best solution run:**

@trace min_speed.py | Search the smallest speed
hide: piles
tab: lo; hi; mid; hours; fast enough='yes' if hours <= h else 'no'
run: min_speed([3, 6, 7, 11], 8) | Normal case
run: min_speed([30, 11, 23, 4, 20], 5) | One hour per pile
---
def min_speed(piles, h):
    lo, hi = 1, max(piles)          #: The answer is between 1 and {max(piles)}.
    while lo < hi:
        mid = (lo + hi) // 2
        hours = sum((p + mid - 1) // mid for p in piles)   #: Try speed {mid}. The piles {piles} take {hours} hours.
        if hours <= h:              #:* {hours} ≤ {h}: fast enough. Keep {mid} and try slower speeds. || {hours} > {h}: too slow. Drop {mid} and everything below.
            hi = mid
        else:
            lo = mid + 1
    return lo                       #: The smallest speed is {lo}.
@end

@trick "Smallest that is enough" or "largest that is allowed"
These words mean: search the answer. Write a function that checks one candidate, then find the border. The check is often a simple O(n) loop.
@end

## Worked example 2: the largest batch that fits
How many GPUs do you need to finish all jobs in time? What is the largest batch size that fits into memory? Which score threshold gives at least 95% precision? Each of these has a check that changes from no to yes once.

```python run Largest batch size that fits
def largest_batch(limit_gb, fits):
    """fits(b) is True up to some size, then False."""
    lo, hi = 0, 4096                 # 0 always fits
    while lo < hi:
        mid = (lo + hi + 1) // 2     # round UP, because lo = mid below
        if fits(mid):
            lo = mid                 # fits, try more
        else:
            hi = mid - 1
    return lo

memory = lambda batch: 14 + 0.11 * batch         # model + data per item, in GB
print(largest_batch(40, lambda b: memory(b) <= 40))
```

@trick Searching the LAST yes: round up
When the code says `lo = mid`, use `mid = (lo + hi + 1) // 2`. With normal rounding and two values left, `mid` equals `lo`, and the loop never ends.
@end

## Worked example 3: numbers instead of lists
**Task.** Return the whole-number square root of x. Ask "is mid × mid ≤ x?" and find the last yes.

```python run Whole-number square root
def isqrt(x):
    lo, hi = 0, x
    while lo < hi:
        mid = (lo + hi + 1) // 2
        if mid * mid <= x:
            lo = mid
        else:
            hi = mid - 1
    return lo

print(isqrt(17), isqrt(16), isqrt(0))
```

For **decimals**, there is no next number. So repeat a fixed number of rounds, such as `for _ in range(60)`, and set `lo = mid` or `hi = mid`.

## The same code, other stories
Only the check changes:

| Question | Range | Check for one candidate |
|---|---|---|
| Smallest ship that carries all packages in d days | heaviest package to total weight | Load in order and count the days |
| Fewest GPUs that finish in time | 1 to number of jobs | Assign the jobs and compare the hours |
| Smallest largest part when you split a list into k parts | largest number to total sum | Fill parts in order and count them |

```python run Smallest ship for d days
def ship(weights, days):
    def enough(capacity):
        used, load = 1, 0
        for w in weights:
            if load + w > capacity:      # next day
                used += 1
                load = 0
            load += w
        return used <= days

    lo, hi = max(weights), sum(weights)
    while lo < hi:
        mid = (lo + hi) // 2
        if enough(mid):
            hi = mid
        else:
            lo = mid + 1
    return lo

print(ship([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5))
```

## Common mistakes
- **`lo` starts too low.** A ship must carry at least the heaviest package. With `lo = 1` the check may give a wrong yes.
- **The check changes more than once.** Then there is no border, and binary search gives a random result.
- **`lo = mid` with normal rounding.** Endless loop. Round up for the last yes.

## Practise
{{eating_speed}}
