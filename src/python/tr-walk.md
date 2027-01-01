title: Pre-order, in-order, post-order
lead: Three ways to walk through a tree, each with recursion and with your own stack. They are the basis of almost every other tree problem.
---
## The idea
You visit a house with many rooms. At each door, you can write down the name of the room at three moments: when you **enter** it, when you come back from the **left** part, or when you **leave** it for the last time. The way through the house is always the same. Only the moment of writing changes.

@tree 4 2 6 1 3 5 7 | hi=4 | The walk goes around the tree, always left first.

| Order | When do you use the node? | Result here | Use it to |
|---|---|---|---|
| **Pre-order** | Before both sides | 4 2 1 3 6 5 7 | Copy, save, print folders |
| **In-order** | Between the sides | 1 2 3 4 5 6 7 | Read a search tree in sorted order |
| **Post-order** | After both sides | 1 3 2 5 7 6 4 | Size, depth, delete, evaluate |
| **Level order** | Line by line, with a queue | 4 2 6 1 3 5 7 | [Levels, shortest way](#tr-bfs) |

@trick The name tells you where the node is
**Pre** = the node is before its children. **In** = in the middle. **Post** = after. Left always comes before right. So you never have to learn the orders by heart.
@end

## With recursion: move one line
```python run The same function, three times
root = tree([4, 2, 6, 1, 3, 5, 7])

def pre(n):
    return [n.val] + pre(n.left) + pre(n.right) if n else []

def ino(n):
    return ino(n.left) + [n.val] + ino(n.right) if n else []

def post(n):
    return post(n.left) + post(n.right) + [n.val] if n else []

print(pre(root), ino(root), post(root), sep="\n")
```

These short versions copy lists with `+`. For a clean O(n), use one shared list and `append`, as in the solutions below. Another good form is a generator:

```python run A generator, good for stopping early
def walk(n):
    if n:
        yield from walk(n.left)
        yield n.val
        yield from walk(n.right)

it = walk(tree([4, 2, 6, 1, 3, 5, 7]))
print(next(it), next(it))            # the two smallest, without reading the rest
```

"Now without recursion" is the normal follow-up. All three are asked.

## Pre-order with a stack: the easy one
No node has to wait for its children. Take it, write it down, and put its children on the stack.

@ladder preorder

@dry preorder

## In-order with a stack: the important one
A node must wait until its left side is finished. So it goes onto the stack on the way down.

@ladder inorder

@dry inorder

@trick Go left, take one, go right
Say it while you write: `while node: push, go left`, then `pop and use`, then `node = node.right`. The outer condition is `while node or stack`. With only `while stack`, the loop does not start.
@end

## Post-order with a stack: the hard one
You come back to a node twice. Only after the second time may you use it.

@ladder postorder

@dry postorder

### One loop for all three
If you forget the loops in the interview, use this. Put a mark next to each node: "was I here before?" The order of the three pushes is the order of the walk, backwards.

```python run One pattern, three orders
def walk(root, order):
    out, stack = [], [(root, False)]
    while stack:
        node, seen = stack.pop()
        if not node:
            continue
        if seen:
            out.append(node.val)
            continue
        parts = {"L": (node.left, False), "N": (node, True), "R": (node.right, False)}
        stack += [parts[x] for x in reversed(order)]      # the first one must be on top
    return out

root = tree([4, 2, 6, 1, 3, 5, 7])
for order in ("NLR", "LNR", "LRN"):
    print(order, walk(root, order))
```

## Without a stack: the Morris walk
"Can you do it with O(1) memory?" This is a rare follow-up, but a famous one. The idea: when you go left, you must find the way back. So you lay a **thread**: the last node of the left side has an empty `right`. Let it point to the current node. When you come back over the thread, remove it.

@steps
1. The node has **no left side**: use it, go right.
2. It has one: find the **last** node of the left side (always right).
3. Its `right` is empty: lay the thread and go left.
4. Its `right` already points to you: you are back. Remove the thread, use the node, go right.
@end

```python run In-order with O(1) memory
def morris(root):
    out, node = [], root
    while node:
        if not node.left:
            out.append(node.val)
            node = node.right
            continue
        last = node.left
        while last.right and last.right is not node:
            last = last.right
        if not last.right:
            last.right = node            # lay the thread
            node = node.left
        else:
            last.right = None            # back again: remove it
            out.append(node.val)
            node = node.right
    return out

root = tree([4, 2, 6, 1, 3, 5, 7])
print(morris(root), levels(root))        # the tree is unchanged
```

The time is still O(n), because each edge is walked at most three times. The disadvantage: the tree is changed for a short time. Nobody else may read it at that moment.

## Which order for which question?
| The question | Order | Why |
|---|---|---|
| Sorted values, k-th smallest, is it a search tree? | In-order | Sorted in a search tree |
| Depth, size, balance, longest path | Post-order | Children must answer first |
| Save, copy, print with indentation | Pre-order | The parent comes first |
| Evaluate a formula such as (3 + 4) · 2 | Post-order | First the numbers, then the operator |
| Shortest way, side view, width | Level order | Level by level |

```python run Print folders, and compute their size
disk = ("home", 0, [("photos", 0, [("a.jpg", 5, []), ("b.jpg", 3, [])]), ("notes.txt", 1, [])])

def show(node, depth=0):                 # pre-order: the name first, then the content
    name, size, kids = node
    print("  " * depth + name)
    for k in kids:
        show(k, depth + 1)

def size(node):                          # post-order: the content first, then the sum
    return node[1] + sum(size(k) for k in node[2])

show(disk)
print(size(disk))
```

@say "Which walk would you use here?"
"Each node needs the heights of its children, so the children must be finished first. That is post-order." Name the order **and** the reason.
@end

## Common mistakes
- **`while stack` alone** in the in-order loop. It must be `while node or stack`.
- **The left child pushed first** in the pre-order loop.
- **`if node.right: node = node.right`** at the end of the in-order loop. Go there also if it is empty. Otherwise you walk down the left side again.
- **One order is not enough** to rebuild a tree. You need in-order plus one of the others. See [Build and save](#tr-build).

## Practise
{{inorder}} {{preorder}} {{postorder}} {{kth_bst}}
