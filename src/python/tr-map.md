title: Which pattern do I use?
lead: Ask in which direction the information must go: up, down, or level by level.
---
## Ask these questions, from top to bottom
@choose
col: Must the children answer first? | Depth, size, "is it balanced", common ancestor.
tr-dfs | Ask both children | Results go up
tr-path | Return one, store one | Paths through a node
col: Must the parent tell something? | Limits, a running sum, the path so far.
tr-bst | Pass limits down | Is it a search tree?
tr-path | Pass a running sum | Paths from top to bottom
col: Is it about levels? | Level by level, the nearest, the view from a side.
tr-bfs | Queue | One level in each round
col: Is it a search tree? | Smaller left, larger right.
tr-bst | One comparison, one side | Search, insert, k-th smallest
tr-ops | Change or iterate | Insert, delete, next value
col: Is a link missing? | To the parent, to the neighbour, to the next node.
tr-change | Add the link | Distance k, flatten, connect
tr-views | Give each node a place | From above, zigzag, width
col: Must a tree be made? | From lists, from text, from data.
tr-build | Build | Root first, then both sides
tr-ai | Decision tree | The best split of the data
@end

## Clue words
| Words in the question | First idea |
|---|---|
| "depth", "height", "balanced", "same", "mirror" | [Ask both children](#tr-dfs) |
| "longest path", "maximum path sum" | [Return one, store one](#tr-path) |
| "path with the sum k" | [Running sum going down](#tr-path) |
| "level", "side view", "zigzag", "nearest leaf" | [Level order traversal](#tr-bfs) |
| "in-order", "without recursion", "O(1) memory" | [Traversals](#tr-walk) |
| "k-th smallest", "sorted", "search tree" | [In-order walk](#tr-bst) |
| "insert", "delete", "iterator", "two values swapped" | [Work with a search tree](#tr-ops) |
| "vertical", "from above", "boundary", "width" | [Views](#tr-views) |
| "distance k", "burn", "parent", "flatten" | [Add the missing link](#tr-change) |
| "range" and "update" | [Fenwick or segment tree](#tr-range) |
| "common ancestor" | [Both sides report](#tr-dfs) |
| "save", "send", "rebuild" | [Pre-order with marks](#tr-build) |
| "threshold", "Gini", "information gain" | [Best split](#tr-ai) |

## Three frames
Almost every solution fits into one of these.

```python 1. Results go up
def f(node):
    if not node:
        return EMPTY
    left, right = f(node.left), f(node.right)
    return JOIN(node.val, left, right)
```

```python 2. Information goes down
def f(node, info):
    if not node:
        return
    use(node, info)
    f(node.left, CHANGE(info))
    f(node.right, CHANGE(info))
```

```python 3. Level by level
q = deque([root] if root else [])
while q:
    for _ in range(len(q)):
        node = q.popleft()
        q.extend(c for c in (node.left, node.right) if c)
```

@trick Say what the function returns
Before you write, say one sentence: "depth(node) returns the number of levels below and including node." Most wrong tree solutions mix up what is returned and what is stored.
@end

## Four tests for every solution
1. An empty tree.
2. Only the root.
3. A chain that goes only to one side.
4. A node with one child.
