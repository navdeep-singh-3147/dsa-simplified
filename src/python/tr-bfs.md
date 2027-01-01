title: Level by level
lead: A queue visits the tree line by line, like reading a page. Use it when the question is about levels or about the nearest node.
---
## The idea
Throw a stone into water. The waves go out in circles: first everything at distance 1, then distance 2. This is **breadth-first search** (BFS). In a tree the circles are the levels.

A [queue](#st-basics) gives this order by itself: children go to the end, so they wait until the whole current level is done.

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

## Worked example 1: all levels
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

## Go deeper: zigzag
**Task.** Read the first level from left to right, the next one from right to left, and so on. Do **not** change the walk. Only turn every second level around at the end.

```python run Zigzag order
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def zigzag(root):
    out, level = [], [root] if root else []
    while level:
        values = [n.val for n in level]
        out.append(values[::-1] if len(out) % 2 else values)
        level = [c for n in level for c in (n.left, n.right) if c]
    return out

print(zigzag(TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))))
```

@trick Two lists in place of a queue
`level = [c for n in level for c in (n.left, n.right) if c]` does one round in one line. It is as fast as a queue and easy to read.
@end

## Common mistakes
- **`deque([root])` with an empty tree.** Then the queue holds None.
- **`for _ in q`** while you add to `q`. Python raises an error. Use `range(len(q))`.
- **A list with `pop(0)`.** It is O(n) for each step.

## Practise
{{level_order}} {{right_side}}
