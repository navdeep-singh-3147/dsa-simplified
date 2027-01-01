title: Which pattern do I use?
lead: Ask what has to wait, and what ends the waiting.
---
## Ask these questions, from top to bottom
@choose
col: Does something open and close? | Brackets, tags, folders, nested text.
st-match | Match pairs | A closing one must fit the top
st-eval | Save the state | Put the outer work aside, come back later
col: Next larger or smaller? | For each item, the next one that beats it.
st-mono | Rising or falling stack | Each item goes on and off once
col: Is order or design asked? | First come, first served, or build a class.
st-design | Two stacks or a pair | A queue from stacks, a stack with a minimum
st-basics | deque | Both ends in O(1)
@end

## Clue words
| Words in the question | First idea |
|---|---|
| "valid brackets", "nested", "closed in the right order" | [Match pairs](#st-match) |
| "evaluate", "calculator", "decode" | [Save the state](#st-eval) |
| "next greater", "next warmer", "how long until" | [Monotonic stack](#st-mono) |
| "largest rectangle", "how far can it reach" | [Monotonic stack](#st-mono) |
| "remove digits", "smallest result after removing" | [Monotonic stack](#st-mono) |
| "in O(1)", "design a stack or queue" | [Store more with each item](#st-design) |
| "maximum of every window" | [A deque](#sliding-window) |
| "level by level", "fewest steps" | [Breadth-first search](#gr-bfs) with a queue |
| "circle", "sum over all subarrays" | [Monotonic stack](#st-mono) |
| "remove the fewest brackets", "collide" | [Match pairs](#st-match) |

## The fastest way to recognise it
Write the brute force first. If the inner loop walks **backwards or forwards to the nearest item that is larger or smaller**, a monotonic stack makes it O(n).

```text From brute force to stack
for each i:                          the slow version
    go right until a[j] > a[i]
                 |
                 v
Who is still waiting when I reach j?  The ones that are on the stack.
Who is finished now?                  All smaller ones on top.
```

@trick Ask "who is still waiting?"
This one question gives you the content of the stack in most problems: open brackets, days without a warmer one, bars without an end.
@end

## Three tests for every solution
1. An empty input, and an input with one item.
2. Something that is never closed, or never gets an answer. It stays on the stack.
3. Only rising and only falling values.
