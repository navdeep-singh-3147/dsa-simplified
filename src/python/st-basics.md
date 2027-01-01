title: How stacks and queues work
lead: Two lists with one strict rule each. A stack gives back the newest item, a queue the oldest. The rule is what makes them useful.
---
## The idea
- A **stack** is a pile of plates. You put a plate on top, and you take the top plate. Last in, first out.
- A **queue** is a line at a shop. New people go to the end, the first one is served. First in, first out.

@pic stack-queue

## In Python
```python run Both in a few lines
from collections import deque

stack = []                  # a normal list is a stack
stack.append("a")
stack.append("b")
print(stack[-1])            # look at the top
print(stack.pop())          # take the top: b

queue = deque()             # NOT a list
queue.append("a")
queue.append("b")
print(queue[0])             # look at the front
print(queue.popleft())      # take the front: a
```

| Operation | Stack (`list`) | Queue (`deque`) | Cost |
|---|---|---|---|
| Add | `append(x)` | `append(x)` | O(1) |
| Take | `pop()` | `popleft()` | O(1) |
| Look | `s[-1]` | `q[0]` | O(1) |
| Empty? | `not s` | `not q` | O(1) |

@trick Never use a list as a queue
`a.pop(0)` moves all other items, so it is O(n). With 100,000 items that is the difference between a moment and many seconds. Write `deque` and say why.
@end

A `deque` can do both ends: `append`, `appendleft`, `pop`, `popleft` are all O(1). Reading in the middle, `q[i]`, is O(n). With `deque(maxlen=5)`, old items fall out by themselves. This is handy for "the last 5 messages".

## When does a stack fit?
Look for something that must **wait**, and where the newest one is finished first.

1. An opening bracket waits for its closing one.
2. A half-finished calculation waits for the inner bracket.
3. A cold day waits for a warmer one.
4. The "undo" button: the last change is taken back first.
5. Function calls. Python itself keeps them on a stack. So every recursion can also be written with your own stack.

## When does a queue fit?
Look for a fair order, or for "level by level".

1. Tasks or requests are handled in the order in which they arrive.
2. Breadth-first search goes through a tree or graph level by level.
3. A sliding window: the oldest item leaves first.

```python run The last k requests: a queue as a window
from collections import deque

def count_recent(times, window):
    """For each request: how many came in the last `window` seconds?"""
    q, out = deque(), []
    for t in times:
        q.append(t)
        while q[0] <= t - window:       # too old
            q.popleft()
        out.append(len(q))
    return out

print(count_recent([1, 2, 5, 11, 12], 10))
```

## Recursion and your own stack
```python run The same walk, twice
nested = [1, [2, [3, 4]], 5]

def flat(x):
    out = []
    for item in x:
        if isinstance(item, list):
            out += flat(item)           # Python's stack remembers this place
        else:
            out.append(item)
    return out

def flat_loop(x):
    out, stack = [], [x]                # your own stack
    while stack:
        item = stack.pop()
        if isinstance(item, list):
            stack += reversed(item)     # reversed, so that the first one is on top
        else:
            out.append(item)
    return out

print(flat(nested), flat_loop(nested))
```

@trick Reverse before you push
A stack turns the order around. If the order of the result matters, push the items in reversed order.
@end

## Common mistakes
- **Not checking for empty.** `stack[-1]` and `stack.pop()` fail on an empty stack. Write `if stack and ...`, and keep this order.
- **`pop(0)` on a list.** Use a `deque`.
- **Storing values when you need positions.** An index gives you both.
