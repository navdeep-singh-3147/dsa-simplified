title: Intervals
lead: Meetings, bookings, GPU jobs, time ranges in logs. Learn when two ranges overlap, which order to sort them in, and four problems that cover the rest.
---
## The idea
An interval is a pair `[start, end]`. Almost every interval problem has the same plan:

1. **Sort** by start or by end.
2. **Walk once** and compare each interval with only one or two others.

The hard part is to choose the right order.

## When do two intervals overlap?
There are six ways to place two intervals. You do not need six cases:

```text a and b on a line
 a: |----|                 a before b         no overlap
 b:         |----|

 a: |------|               they share a part  overlap
 b:     |------|

 a: |----------|           b inside a         overlap
 b:    |---|
```

```python run One line for all cases
def overlap(a, b):
    return a[0] <= b[1] and b[0] <= a[1]      # each starts before the other ends

print(overlap([1, 5], [4, 9]), overlap([1, 9], [3, 4]), overlap([1, 2], [3, 4]))
```

@trick Think of the opposite
Two intervals do **not** overlap when one ends before the other starts: `a[1] < b[0] or b[1] < a[0]`. Turn this around and you get the line above. If touching does not count, use `<` in place of `<=`.
@end

The shared part goes from the **larger start** to the **smaller end**. The joined interval goes from the **smaller start** to the **larger end**.

## Sort by start or by end?
| You want to | Sort by | Because |
|---|---|---|
| Join what overlaps | start | Only the last joined one can touch the next |
| Keep as many as possible | **end** | The one that ends first blocks the least |
| Count how many run at once | start, and the ends separately | Only starts and ends change the number |

## Worked example 1: join overlapping intervals
This is Merge Intervals. It is explained step by step on [Sort first](#sort-first).

## Worked example 2: insert one interval
**Task.** The list is sorted and has no overlaps. Add a new interval and join what it touches.

@ladder insert_interval

**Watch the best solution run:**

@trace insert_interval.py | Insert Interval
hide: intervals, new, n
run: insert([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]) | Touches three
run: insert([[3, 5]], [1, 2]) | Goes to the front
---
def insert(intervals, new):
    out = []
    start, end = new                                 #: The new interval is [{start}, {end}].
    i, n = 0, len(intervals)
    while i < n and intervals[i][1] < start:         #: {intervals[i]} ends before {start}. Copy it. || The intervals that end before {start} are done.
        out.append(intervals[i])
        i += 1
    while i < n and intervals[i][0] <= end:          #: {intervals[i]} starts at or before {end}, so they overlap. || Nothing else overlaps.
        start = min(start, intervals[i][0])
        end = max(end, intervals[i][1])              #: Join them: now [{start}, {end}].
        i += 1
    out.append([start, end])                         #: Add the joined interval.
    return out + intervals[i:]                       #: Copy the rest.
@end

## Worked example 3: how many rooms?
**Task.** How many rooms do you need, so that no two meetings share one at the same time?

@ladder meeting_rooms

**Watch the best solution run:**

@trace min_rooms.py | Meeting Rooms with a heap
hide: meetings
tab: start; end; end times of the rooms=ends
run: min_rooms([[0, 30], [5, 10], [15, 20]]) | Two rooms
run: min_rooms([[1, 5], [5, 8], [6, 9]]) | A room is used again
---
import heapq

def min_rooms(meetings):
    ends = []                                #: No room is in use.
    for start, end in sorted(meetings):
        if ends and ends[0] <= start:        #: The first free room ends at {ends[0]}, before or at {start}. Use it again. || {"No room exists yet" if not ends else f"The earliest room is busy until {ends[0]}, after {start}"}. Open a new room.
            heapq.heapreplace(ends, end)     #:* The room is now busy until {end}.
        else:
            heapq.heappush(ends, end)        #:* A new room, busy until {end}. That makes {len(ends)}.
    return len(ends)                         #: The number of rooms ever opened.
@end

A **heap** is a list that always keeps its smallest item at the front. `heappush` and `heapreplace` cost O(log n).

## Worked example 4: keep as many as possible
**Task.** Remove as few intervals as possible, so that the rest do not overlap.

@ladder erase_overlap

@dry erase_overlap

@trick Say why the greedy choice is safe
"Take any best solution. Swap its first interval for the one that ends first. It ends no later, so nothing new overlaps. So there is always a best solution that starts with my choice." This is called an exchange argument. Interviewers ask for it.
@end

## Two sorted lists
Two people share their free times. When are both free? Compare the current two intervals, and move on in the list whose interval ends first.

@ladder interval_intersection

@dry interval_intersection

## Find the gaps
The gaps between joined intervals are the free times. You need only one number: the latest end so far.

```python run Free time of a GPU between 9 and 18
def free(busy, day_start, day_end):
    gaps, last = [], day_start
    for start, end in sorted(busy):
        if start > last:
            gaps.append([last, start])
        last = max(last, end)            # max: one job can contain another
    if last < day_end:
        gaps.append([last, day_end])
    return gaps

print(free([[10, 12], [11, 14], [16, 17]], 9, 18))
```

## Common mistakes
- **Sorting by start when you should keep the most.** One long interval at the front ruins the result.
- **`last = end` without `max`.** A short interval inside a long one pulls the end back.
- **Not asking about touching.** `[1, 4]` and `[4, 5]`: joined or separate? The answer changes `<` to `<=`.

## Practise
{{insert_interval}} {{meeting_rooms}} {{erase_overlap}} {{interval_intersection}} {{merge_intervals}} {{car_pooling}}
