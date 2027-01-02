title: Level order traversal
lead: A queue visits the tree level by level, like reading a page line by line. Use it when the question is about levels or about the nearest node.
---
## The idea
Throw a stone into water. The waves go out in circles: first everything at distance 1, then distance 2. This is **breadth-first search** (BFS). In a tree the circles are the levels.

A [queue](#st-basics) gives this order by itself: children go to the end, so they wait until the whole current level is done. For a first, simple walkthrough with the queue on paper, see [the four orders](#tr-walk).

## The template: breadth-first search (BFS)
```python One level in each round
from collections import deque

q = deque([root] if root else [])
while q:
    for _ in range(len(q)):          # the length is read once
        node = q.popleft()
        ...                          # use the node
        if node.left:
            q.append(node.left)
        if node.right:
            q.append(node.right)
    ...                              # the level is finished
```

@trick The length marks the end of the level
At the start of a round, the queue holds exactly one level. So take `len(q)` nodes. You need no second queue and no marks.
@end

## Worked example 1: level order, one list for each level
@ladder level_order

@dry level_order

## Worked example 2: the view from the right
@ladder right_side

@dry right_side

## Depth first or breadth first?
| Question | Better | Why |
|---|---|---|
| The **nearest** leaf, the smallest depth | Breadth first | You can stop at the first one |
| Levels, side view, width | Breadth first | The levels come out directly |
| Depth, sums, paths, balance | Depth first | The children must answer first |
| Very wide tree | Depth first | The queue would be large |
| Very deep tree | Breadth first | Recursion would be too deep |

@trick Two lists in place of a queue
`level = [c for n in level for c in (n.left, n.right) if c]` does one round in one line. It is as fast as a queue and easy to read.
@end

## Common mistakes
- **`deque([root])` with an empty tree.** Then the queue holds None.
- **`for _ in q`** while you add to `q`. Python raises an error. Use `range(len(q))`.
- **A list with `pop(0)`.** It is O(n) for each step.

## Practise
{{level_order}} {{right_side}} {{zigzag}} {{max_width}}
