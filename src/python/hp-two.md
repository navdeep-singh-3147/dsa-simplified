title: Two heaps for the middle
lead: Split the numbers into a small and a large half. The median is where the two halves meet.
---
## The idea
A class stands in a line, sorted by height. You need only the person in the middle. So make two groups, the shorter half and the taller half. Inside a group nobody has to be sorted. You only need the **tallest of the short ones** and the **shortest of the tall ones**.

- `low`: the smaller half, as a max heap. Its largest is on top.
- `high`: the larger half, as a min heap. Its smallest is on top.
- `low` has as many items as `high`, or one more.

```text After 5, 2, 9, 1
low   (max heap)   2, 1          top 2
high  (min heap)   5, 9          top 5          median = (2 + 5) / 2 = 3.5
```

## Worked example: the median of a stream
@ladder median_stream

@dry median_stream

@trick Send every number through both heaps
Push into `low`, move the largest of `low` to `high`, then repair the sizes. You need no `if x < ...`. It is always correct, also with equal numbers and with empty heaps.
@end

## What if there are limits?
| Situation | Better idea |
|---|---|
| All numbers are between 0 and 100 | 101 counters. Walk through them to the middle |
| The median of the last k numbers only | A sorted list with `insort`, or two heaps that ignore old numbers when they come to the top |
| Billions of numbers, a small error is fine | A summary such as t-digest. Monitoring tools use it for the p99 latency |

## Worked example 2: the median of a window
Now numbers also **leave**. That is the hard part, because a heap cannot remove an item in the middle.

@ladder window_median

@dry window_median

## Worked example 3: two orders at the same time
"What can I start now?" and "what is the best of these?" are two different orders. So use two structures.

@ladder ipo

@dry ipo

@trick Sorted list in, heap out
Sort by the condition that **opens** things (arrival, capital, start time). Move them into a heap that is ordered by what you **want** (profit, priority, end time). This pattern solves most scheduling questions.
@end

## Common mistakes
- **Forgetting the minus** in `low`.
- **Sizes that run apart.** They may differ by at most 1. Repair them after every number.
- **`//` in place of `/`** for the average.

## Practise
{{median_stream}} {{window_median}} {{ipo}}
