title: Most urgent first
lead: When you must choose again and again, a heap hands you the best candidate. Used ones go back in later.
---
## The idea
You plan exercises for the week. The same exercise needs a day of pause. If you start with rare ones, you end with a pile of the same exercise and many pauses. So always take the one with the **most left to do**.

This way of choosing, always the best one now, is called **greedy**. It is not always right. Here it is, because the most frequent task causes the most pauses.

## Warm-up: the last stone
@ladder last_stone

@dry last_stone

## Worked example 1: tasks with a pause
@ladder task_scheduler

@dry task_scheduler

```text The frame for AAABBB with n = 2
round 1     A  B  _
round 2     A  B  _
last round  A  B              (3 - 1) * (2 + 1) + 2 = 8
```

@trick Look at the most frequent one
In many greedy problems, one item sets the limit. Build the frame with it, and fill the gaps with the others.
@end

## Worked example 2: no equal neighbours
@ladder reorganize

@dry reorganize

@trick Hold it back for one step
Take an item out, use it, and push it back **after** the next one is taken. So it cannot be chosen twice in a row, and you need no extra check.
@end

## Worked example 3: answer the questions in your own order
@ladder min_interval

@dry min_interval

## Go deeper: work on several machines
**Task.** Each job goes to the machine that is free first. When does each job start? The heap holds the times when the machines are free. This is also how you simulate GPU workers that serve requests.

```python run When does each job start?
import heapq

def starts(jobs, machines):
    """jobs: (arrives at, takes), sorted by arrival."""
    free = [0] * machines
    out = []
    for arrives, takes in jobs:
        begin = max(arrives, heapq.heappop(free))
        out.append(begin)
        heapq.heappush(free, begin + takes)
    return out

print(starts([(0, 5), (1, 3), (2, 2), (3, 1)], 2))
```

## Common mistakes
- **Believing in greedy without a reason.** Look for a small counterexample first. If you find one, try dynamic programming.
- **Counting pauses at the end.** The last round has no pause.
- **Pushing back too early.** Then the same item is chosen again.

## Practise
{{task_scheduler}} {{reorganize}} {{last_stone}} {{meeting_rooms}} {{min_interval}}
