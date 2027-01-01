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

## Worked example 4: list the paths
@ladder path_sum_lists

@dry path_sum_lists

@trick Add, go down, take away
The same three steps as in [backtracking](#bt-basics). One path is shared by all calls, and only a path that fits is copied.
@end

## Worked example 5: what is above me?
@ladder good_nodes

@dry good_nodes

## Go deeper: numbers on the way down
Each path from the root to a leaf is a number: 1 → 2 → 5 is 125. What is the sum of all numbers? Give each child the number so far.

```python run Sum of root-to-leaf numbers
def sum_numbers(n, before=0):
    if not n:
        return 0
    now = before * 10 + n.val
    if not n.left and not n.right:
        return now
    return sum_numbers(n.left, now) + sum_numbers(n.right, now)

print(sum_numbers(tree([1, 2, 3, None, 5])))      # 125 + 13
```

## Common mistakes
- **Returning both sides** to the parent. Then the "path" has a fork.
- **Starting `best` at 0** when values can be negative.
- **Edges or nodes?** A path with 4 nodes has 3 edges. Ask.

## Practise
{{diameter}} {{max_path_sum}} {{path_sum_count}} {{path_sum_lists}} {{good_nodes}}
