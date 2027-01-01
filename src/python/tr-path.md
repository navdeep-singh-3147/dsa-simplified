title: Paths in a tree
lead: A path bends at its highest node. So each node computes the best path that bends here, but gives its parent only one side.
---
## The idea
You plan the longest hike in the mountains. A hike goes up one side to some peak and down the other side. For each peak, add the best climb on the left and on the right. But if the hike should go on to a higher peak, it can come from **one** side only.

So two different numbers belong to each node:

- what you **store**: the best path that has its top here (left + right),
- what you **return**: the best way from here downwards (only the better side).

```python The template: return one, store one
def solve(root):
    best = START
    def down(node):
        nonlocal best
        if not node:
            return 0
        left, right = down(node.left), down(node.right)
        best = max(best, JOIN(left, right))      # store: both sides
        return ONE_SIDE(left, right)             # return: the better side
    down(root)
    return best
```

## Worked example 1: the longest path
@ladder diameter

@dry diameter

@trick nonlocal, or a list
An inner function can read outer variables but not set them. Write `nonlocal best`, or use a list: `best = [0]` and `best[0] = ...`. Without this, Python makes a new local variable, and you get an error or a 0.
@end

## Worked example 2: the largest sum
@ladder max_path_sum

@dry max_path_sum

@trick Cut off what does harm
`max(0, side)` means "take this side only if it helps". It is the same thought as in the [running best](#kadane) for arrays.
@end

## Worked example 3: paths that only go down
Here the information goes **down**: the running sum from the root. The path from the root to a node is an array, so the array trick works.

@ladder path_sum_count

@dry path_sum_count

@trick Undo when you leave
What you add to a shared dict or list when you enter a node, you must remove when you leave it. This is the heart of [backtracking](#bt-basics) too.
@end

## Go deeper: list all paths from root to leaf
```python run Every path as a list
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def all_paths(root):
    out, path = [], []
    def walk(node):
        if not node:
            return
        path.append(node.val)
        if not node.left and not node.right:
            out.append(path[:])          # a copy!
        walk(node.left)
        walk(node.right)
        path.pop()                       # undo
    walk(root)
    return out

print(all_paths(TreeNode(1, TreeNode(2, None, TreeNode(5)), TreeNode(3))))
```

## Common mistakes
- **Returning both sides** to the parent. Then the "path" has a fork.
- **Starting `best` at 0** when values can be negative.
- **Edges or nodes?** A path with 4 nodes has 3 edges. Ask.

## Practise
{{diameter}} {{max_path_sum}} {{path_sum_count}}
