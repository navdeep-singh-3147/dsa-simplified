title: Change a tree, or walk upwards
lead: Some problems need a link that the tree does not have: to the parent, to the neighbour, to the next node. Add it, and the problem becomes easy.
---
## The idea
A normal tree only has ways down. "All people who are two steps away from me in the family tree" needs ways up as well. So first write down the parents. Then the tree is a graph, and you already know how to walk through a graph.

| The problem | The link you add |
|---|---|
| Nodes at distance k, burn a tree | To the parent |
| Connect the nodes of a level | To the right neighbour |
| Turn the tree into a list | To the next node in pre-order |

## Worked example 1: up and down
@ladder distance_k

@dry distance_k

@trick With parents, a tree is a graph
Then every node has up to three neighbours, and you need a set of visited nodes. Everything from [graphs](#gr-bfs) works: fewest steps, rings, several starts.
@end

### How long does the whole tree burn?
The fire starts at one node and reaches all neighbours in each minute. It is the same search. Count the rounds until no node is left.

```python run Minutes until everything burns
def burn(root, start):
    near = {}
    def walk(n, parent):
        if n:
            near[n.val] = [m.val for m in (n.left, n.right, parent) if m]
            walk(n.left, n)
            walk(n.right, n)
    walk(root, None)
    seen, now, minutes = {start}, [start], -1
    while now:
        minutes += 1
        now = [m for v in now for m in near[v] if m not in seen]
        seen.update(now)
    return minutes

print(burn(tree([1, 5, 3, None, 4, 10, 6, 9, 2]), 3))
```

## Worked example 2: a tree becomes a chain
@ladder flatten_tree

@dry flatten_tree

## Go deeper: connect the neighbours
**Task.** Each node gets a link `next` to its right neighbour on the same level. With a queue it is easy. The follow-up asks for O(1) memory: use the links of the level above, which are already finished.

```python run One level connects the next one
class Node:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right, self.next = val, left, right, None

def connect(root):
    first = root
    while first:
        dummy = tail = Node(0)               # collects the next level
        node = first
        while node:                          # walk along this level with the finished links
            for c in (node.left, node.right):
                if c:
                    tail.next = tail = c
            node = node.next
        first = dummy.next
    return root

root = connect(Node(1, Node(2, Node(4), Node(5)), Node(3, None, Node(7))))
n, out = root.left.left, []
while n:
    out.append(n.val)
    n = n.next
print(out)
```

`tail.next = tail = c` works from left to right: first the old tail gets the link, then `tail` moves on.

## Go deeper: cut branches
**Task.** Remove all parts of a tree that contain no 1. The children must be finished first, so it is post-order, and each call returns what is left of its part.

```python run Return the part that stays
def prune(n):
    if not n:
        return None
    n.left, n.right = prune(n.left), prune(n.right)
    return n if n.val == 1 or n.left or n.right else None

print(levels(prune(tree([1, 0, 1, 0, 0, 0, 1]))))
```

## Common mistakes
- **No set of visited nodes** after you added the parents. The walk then goes up and down for ever.
- **`if m not in seen` only when you take a node.** Mark it when you **add** it. Otherwise it is added twice.
- **Forgetting to clear `left`** when you flatten.

## Practise
{{distance_k}} {{flatten_tree}}
