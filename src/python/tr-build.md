title: Build and save trees
lead: To build a tree, find the root, then do the same for the left and the right part.
---
## The idea
You get a box of furniture parts and a list. First you find the main part. Then the list splits into "everything left of it" and "everything right of it", and each side is a smaller piece of furniture.

```python The template
def make(part):
    if part is empty:
        return None
    node = TreeNode(ROOT OF part)
    node.left = make(LEFT PART)
    node.right = make(RIGHT PART)
    return node
```

## Worked example 1: from two orders
Why do you need two lists? One order alone does not show the shape: `[1, 2]` in pre-order can be a left or a right child. The in-order list tells you what is on which side.

```text Read the two lists
pre-order   3 | 9 | 20 15 7        the first value is the root
in-order    9 | 3 | 15 20 7        everything before 3 is left, everything after it is right
```

@ladder build_tree

@dry build_tree

@trick One iterator for all calls
`roots = iter(pre)` and `next(roots)` give each call the next root. You do not have to compute where the left part ends in the pre-order list.
@end

### From in-order and post-order
The last value of the post-order is the root. So read it from the back, and build the **right** side first.

```python run In-order and post-order
def build(ino, post):
    at, roots = {v: i for i, v in enumerate(ino)}, iter(reversed(post))
    def make(lo, hi):
        if lo >= hi:
            return None
        node = TreeNode(next(roots))
        node.right = make(at[node.val] + 1, hi)      # right first
        node.left = make(lo, at[node.val])
        return node
    return make(0, len(ino))

print(levels(build([9, 3, 15, 20, 7], [9, 15, 7, 20, 3])))
```

## Worked example 2: save and load a tree
@ladder serialize_tree

@dry serialize_tree

@trick Write the empty places too
With a mark for each missing child, one order is enough, and equal values are no problem.
@end

## Where you meet this
- A model or a decision tree is stored in a file and loaded again.
- JSON and HTML are trees as text. A parser does what `load` does.
- Two services send a tree to each other.

## Common mistakes
- **Wrong order of the calls.** With pre-order the left part comes first. With post-order you read from the back, and the right part comes first.
- **Copying parts of the lists.** It works, but it is O(n²).
- **Splitting a negative number.** Use a separator that cannot be part of a value.

## Practise
{{build_tree}} {{serialize_tree}}
