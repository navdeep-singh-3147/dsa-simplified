title: Sort first
lead: Sorting costs O(n log n) and often makes the rest of the problem easy, because related items end up next to each other.
---
## The idea
You check a pile of 1,000 invoices for duplicates. In random order you compare each invoice with all others. Sorted by number, duplicates lie next to each other, and one pass is enough.

Sorting gives you three things:

- **Equal items** are neighbours.
- **Close values** are neighbours.
- **Ranges** come in the order of their start, so only the last one matters.

## When to use it
- The slow way is O(n²) or worse, and O(n log n) is fast enough.
- The original order does not matter for the answer.
- The question talks about overlaps, meetings, closest values, or groups.

@trick If your solution is O(n²), sorting is almost free
O(n²) is much larger than O(n log n). So a sort before an O(n²) algorithm such as 3Sum does not change the total.
@end

## Worked example 1: Merge Intervals
**Task.** Join all intervals that overlap or touch.

@ladder merge_intervals

**Watch the best solution run:**

@trace merge_intervals.py | Merge Intervals
hide: intervals
tab: start; end; joined list=out
run: merge_intervals([[1, 3], [8, 10], [2, 6]]) | Normal case
run: merge_intervals([[1, 10], [2, 3], [4, 12]]) | One inside another
run: merge_intervals([[1, 4], [4, 5]]) | They only touch
---
def merge_intervals(intervals):
    out = []                                        #: Sorted by start: {sorted(intervals)}
    for start, end in sorted(intervals):
        if out and start <= out[-1][1]:             #: [{start}, {end}] starts at {start}, before or at the last end {out_[-1][1]}. They overlap. || {"The answer is still empty" if not out else f"[{start}, {end}] starts after the last end {out[-1][1]}"}. So it becomes a new interval.
            out[-1][1] = max(out[-1][1], end)       #:* The joined interval ends at the larger end: {out[-1][1]}.
        else:
            out.append([start, end])                #:* Add [{start}, {end}].
    return out                                      #: All intervals are placed.
@end

Each row of the grid is one interval in the answer: start on the left, end on the right.

@trick Take the maximum of the two ends
A long interval can contain the next one. With `[1, 10]` and `[2, 3]`, writing `out[-1][1] = end` would cut the end from 10 down to 3.
@end

**Two intervals overlap** exactly when `a.start <= b.end and b.start <= a.end`. If touching does not count, use `<`. Ask which one they want.

## Worked example 2: How many meeting rooms?
**Task.** Given meetings with start and end, how many rooms do you need?

Treat every start as +1 and every end as −1. Sort all these events by time. The highest running total is the answer.

```python run Sort the events
def rooms(meetings):
    events = []
    for start, end in meetings:
        events.append((start, 1))
        events.append((end, -1))
    events.sort()                  # at the same time, -1 comes before +1
    used = most = 0
    for time, change in events:
        used += change
        most = max(most, used)
    return most

print(rooms([(9, 10), (9.5, 11), (10, 12)]))
```

@trick Ties in time: let the end come first
The tuple `(10, -1)` sorts before `(10, 1)`. So a room that becomes free at 10 can be used at 10. If they say that touching meetings conflict, sort starts first.
@end

This is the [difference array](#prefix-sums) again, for times that are not small whole numbers.

## Sort by a special rule
```python run Three sorts that come up in interviews
people = [["Asha", 31], ["Ravi", 28], ["Meera", 31]]
print(sorted(people, key=lambda p: (-p[1], p[0])))      # oldest first, then by name

points = [[3, 3], [5, -1], [-2, 4]]
print(sorted(points, key=lambda p: p[0]**2 + p[1]**2)[:2])   # 2 closest to the origin

from functools import cmp_to_key
nums = ["3", "30", "34", "5", "9"]
bigger = cmp_to_key(lambda a, b: -1 if a + b > b + a else 1)
print("".join(sorted(nums, key=bigger)))                # largest number you can build
```

For "closest to the origin" you do not need the square root. If `a < b`, then the roots have the same order.

## Need the original positions?
Sorting loses them. So sort the indexes, or pairs:

```python run Keep the index
nums = [40, 10, 30]
pairs = sorted((x, i) for i, x in enumerate(nums))
print(pairs)
```

## Sort with counting: O(n)
If values come from a small range, such as ages or ratings, count them and write them back. No comparison is needed.

```python run Counting sort for ratings 1 to 5
ratings = [4, 1, 5, 4, 2, 4]
count = [0] * 6
for r in ratings:
    count[r] += 1
print([r for r in range(6) for _ in range(count[r])])
```

The cost is O(n + range). For values up to a billion this is useless.

## What Python's sort does
It is called Timsort. [Sorting algorithms](#sorting) explains the ideas behind it. It finds parts that are already in order and merges them. For interviews you need four facts: O(n log n) in the worst case, close to O(n) on data that is nearly sorted, stable, and O(n) extra memory in the worst case.

## Common mistakes
- **`a = a.sort()`** gives `None`.
- **Changing the caller's list.** `sort()` changes the input. Use `sorted` or ask.
- **Sorting when O(n) is asked for.** Think of a [hash map](#hash-lookup) or a [window](#sliding-window).

## Go deeper
### Sort, then be greedy
A **greedy** solution takes the best-looking choice at each step and never goes back. It is only correct if you can say why the choice is safe. Sorting often makes it safe.

**Example.** Boats carry at most two people and a maximum weight. Use as few boats as possible. The heaviest person needs a boat in any case. If the lightest fits with them, share it. If not, nobody fits.

```python run Fewest boats
def boats(weights, limit):
    weights = sorted(weights)
    l, r, count = 0, len(weights) - 1, 0
    while l <= r:
        if weights[l] + weights[r] <= limit:
            l += 1                   # the lightest shares the boat
        r -= 1                       # the heaviest always leaves
        count += 1
    return count

print(boats([3, 2, 2, 1], 3), boats([3, 5, 3, 4], 5))
```

### Sort by two rules in opposite directions
**Example.** You have envelopes with width and height, and you ask which fit into each other. Sort by width going up, and for equal widths by height going down: `key=lambda e: (e[0], -e[1])`. Then two envelopes of equal width can never fit into each other by accident.

### Rank instead of value
Sometimes only the order counts, and not how large the numbers are. Replace each number by its rank:

```python run Large values become small indexes
def ranks(nums):
    place = {x: i for i, x in enumerate(sorted(set(nums)))}
    return [place[x] for x in nums]

print(ranks([900_000, 5, 5, 72]))
```

This is called coordinate compression. Afterwards, tricks that use values as indexes work even for huge numbers.

### When sorting hurts
| Situation | Better |
|---|---|
| You need the original positions | hash map, or sort pairs with the index |
| O(n) is asked for | hash map, window, or counting |
| Only the k largest are needed | heap or [quickselect](#sorting) |
| The data arrives as a stream | heap |

## Practise
{{merge_intervals}} {{min_difference}} {{three_sum}} {{sort_colors}}
