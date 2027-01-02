title: Pre-order, in-order, post-order
lead: Three ways to walk through a tree, each with recursion and with your own stack, and level order with a queue. They are the basis of almost every other tree problem.
---
## The idea
You visit a house with many rooms. At each door, you can write down the name of the room at three moments: when you **enter** it, when you come back from the **left** part, or when you **leave** it for the last time. The way through the house is always the same. Only the moment of writing changes.

| Order | When do you use the node? | Result for the tree below | Use it to |
|---|---|---|---|
| **Pre-order** | Before both sides | 4 2 1 3 6 | Copy, save, print folders |
| **In-order** | Between the sides | 1 2 3 4 6 | Read a search tree in sorted order |
| **Post-order** | After both sides | 1 3 2 6 4 | Size, depth, delete, evaluate |
| **Level order** | Line by line, with a queue | 4 2 6 1 3 | Levels, the nearest node |

@trick The name tells you where the node is
**Pre** = the node is before its children. **In** = in the middle. **Post** = after. Left always comes before right. So you never have to learn the orders by heart.
@end

## One walk, step by step
Before you learn any code, do one walk by hand. All examples on this page use this small tree:

@tree 4 2 6 1 3 | hi=4 | Five nodes. Keep it in mind: every walkthrough below uses it.

You pass **every node three times**. Pre-order writes at the first time, in-order at the second, post-order at the third.

| Pass | When? | Who writes now? |
|---|---|---|
| **1st** | You come from above | Pre-order |
| **2nd** | You come back from the left side | In-order |
| **3rd** | You come back from the right side | Post-order |

This is the whole walk, with all 15 passes:

```text One walk through the tree [4, 2, 6, 1, 3]
step   where you are            pre-order    in-order     post-order
  1    enter 4                  4
  2      enter 2                4 2
  3        enter 1              4 2 1
  4        1, left is done                   1
  5        1, right is done                               1
  6      2, left is done                     1 2
  7        enter 3              4 2 1 3
  8        3, left is done                   1 2 3
  9        3, right is done                               1 3
 10      2, right is done                                 1 3 2
 11    4, left is done                       1 2 3 4
 12      enter 6                4 2 1 3 6
 13      6, left is done                     1 2 3 4 6
 14      6, right is done                                 1 3 2 6
 15    4, right is done                                   1 3 2 6 4
```

Nodes 1, 3 and 6 have no children. Their three passes come directly one after the other.

Now the same walk in code. One function fills all three lists at once:

@trace one_walk.py | One walk fills all three lists
trace: walk
stack: node
hide: pre, ino, post
show: pre=pre ;; in=ino ;; post=post
run: all_orders(tree([4, 2, 6, 1, 3])) | Five nodes
---
def all_orders(root):
    pre, ino, post = [], [], []
    def walk(node):
        if not node:
            return
        pre.append(node.val)             #: 1st pass: you enter {node}. Pre-order writes {node}.
        walk(node.left)
        ino.append(node.val)             #: 2nd pass: the left side of {node} is done. In-order writes {node}.
        walk(node.right)
        post.append(node.val)            #: 3rd pass: the right side of {node} is done too. Post-order writes {node}.
    walk(root)
    return pre, ino, post
@end

## Two ways to write each order
| | Without your own stack | With your own stack |
|---|---|---|
| How | Recursion: the function calls itself | A loop and a list |
| Who remembers the way back? | Python, in the **call stack** | You, in the list `stack` |
| Good | Three lines, hard to get wrong | No limit of about 1,000 levels |
| In the interview | Write this first | The normal follow-up |

So a stack is always there. The only question is who takes care of it. In the dry runs, compare the row `call stack` of the first way with the row `stack` of the second.

## Pre-order: node, left, right
### Pre-order without your own stack
Write the node down, then walk the left side, then the right side.

@trace pre_recursion.py | Pre-order with recursion
trace: walk
stack: node
hide: out
show: written=out
run: preorder(tree([4, 2, 6, 1, 3])) | Five nodes
---
def preorder(root):
    out = []
    def walk(node):
        if not node:                     #: An empty place. Go back at once. || Call walk({node}).
            return
        out.append(node.val)             #: Write {node} down first. Its children come later.
        walk(node.left)
        walk(node.right)
    walk(root)
    return out
@end

### Pre-order with a stack: the easy one
No node has to wait for its children. Take it, write it down, and put its children on the stack. The **right child goes on first**, so that the left one is on top.

```text On paper (the top of the stack is on the right)
take    put on the stack    stack after it    written
-       4                   4
4       6, then 2           6 2               4
2       3, then 1           6 3 1             4 2
1       -                   6 3               4 2 1
3       -                   6                 4 2 1 3
6       -                   empty             4 2 1 3 6
```

@ladder preorder

@dry preorder

## In-order: left, node, right
### In-order without your own stack
The same function. Only the writing line moves between the two calls.

@trace in_recursion.py | In-order with recursion
trace: walk
stack: node
hide: out
show: written=out
run: inorder(tree([4, 2, 6, 1, 3])) | Five nodes
---
def inorder(root):
    out = []
    def walk(node):
        if not node:                     #: An empty place. Go back at once. || Call walk({node}). Do not write yet: first the left side.
            return
        walk(node.left)
        out.append(node.val)             #: The left side of {node} is done. Write {node} down. Next is its right side.
        walk(node.right)
    walk(root)
    return out
@end

### In-order with a stack: the important one
A node must wait until its left side is finished. So it goes onto the stack on the way down.

```text On paper (the top of the stack is on the right)
what you do                         stack after it    written
go left from 4: put on 4, 2, 1      4 2 1
take 1, it has no right side        4 2               1
take 2, go right to 3               4                 1 2
go left from 3: put on 3            4 3               1 2
take 3, it has no right side        4                 1 2 3
take 4, go right to 6               empty             1 2 3 4
go left from 6: put on 6            6                 1 2 3 4
take 6, it has no right side        empty             1 2 3 4 6
```

After "take 4", the stack is empty, but the walk is not finished: `node` is 6. That is why the loop needs **both** conditions, `while node or stack`.

@ladder inorder

@dry inorder

@trick Go left, take one, go right
Say it while you write: `while node: push, go left`, then `pop and use`, then `node = node.right`. The outer condition is `while node or stack`. With only `while stack`, the loop does not start.
@end

## Post-order: left, right, node
### Post-order without your own stack
Now the writing line is the last one. Both sides must be finished before.

@trace post_recursion.py | Post-order with recursion
trace: walk
stack: node
hide: out
show: written=out
run: postorder(tree([4, 2, 6, 1, 3])) | Five nodes
---
def postorder(root):
    out = []
    def walk(node):
        if not node:                     #: An empty place. Go back at once. || Call walk({node}). Do not write yet: first both sides.
            return
        walk(node.left)
        walk(node.right)
        out.append(node.val)             #: Both sides of {node} are done. Write {node} down.
    walk(root)
    return out
@end

### Post-order with a stack: the hard one
You come back to a node twice: once from the left and once from the right. Only after the second time may you use it. So first only **look** at the top of the stack. Take it when its right side is empty or was finished just now.

```text On paper (the top of the stack is on the right)
what you do                                  stack after it    written
go left from 4: put on 4, 2, 1               4 2 1
look at 1: no right side, take it            4 2               1
look at 2: right side 3 is open, go there    4 2 3             1
look at 3: no right side, take it            4 2               1 3
look at 2: 3 was finished just now, take 2   4                 1 3 2
look at 4: right side 6 is open, go there    4 6               1 3 2
look at 6: no right side, take it            4                 1 3 2 6
look at 4: 6 was finished just now, take 4   empty             1 3 2 6 4
```

@ladder postorder

@dry postorder

## Level order: line by line
The first three orders go **down** first. Level order goes **across**: first the root, then all its children, then all their children. So it is not part of the walk above, and it needs another helper: a **queue** in place of a stack.

| | Stack | Queue |
|---|---|---|
| Who comes out first? | The newest one | The oldest one |
| So the walk goes | Down, into one side | Across, one level after the other |

1. Put the root into the queue.
2. Take the node at the **front** and write it down.
3. Put its left child, then its right child, at the **end**.
4. Repeat until the queue is empty.

```text On paper (the front of the queue is on the left)
take    put at the end    queue after it    written
-       4                 4
4       2, then 6         2 6               4
2       1, then 3         6 1 3             4 2
6       -                 1 3               4 2 6
1       -                 3                 4 2 6 1
3       -                 empty             4 2 6 1 3
```

Look at the line "take 2": 1 and 3 wait behind 6. That is why level 2 is finished before level 3 begins.

@trace level_queue.py | Level order with a queue
hide: q, root
show: queue=[x.val for x in q]
run: level_order(tree([4, 2, 6, 1, 3])) | Five nodes
run: level_order(tree([1, None, 2, 3])) | Only one node in each level
---
from collections import deque

def level_order(root):
    out, q = [], deque([root] if root else [])
    while q:
        node = q.popleft()
        out.append(node.val)             #: Take {node} from the front of the queue and write it down.
        if node.left:
            q.append(node.left)          #: Its left child {node.left} goes to the end of the queue.
        if node.right:
            q.append(node.right)         #: Its right child {node.right} goes to the end of the queue.
    return out
@end

Compare it with the pre-order loop: only two things are different. `popleft()` replaces `pop()`, and the **left** child goes in first.

The interview question (LeetCode 102) wants one list for **each level**: `[[4], [2, 6], [1, 3]]`. The page [Level order traversal](#tr-bfs) adds this with one more loop, and shows the version with recursion.

## One loop for the three depth-first orders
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

root = tree([4, 2, 6, 1, 3])
for order in ("NLR", "LNR", "LRN"):
    print(order, walk(root, order))
```

Watch it run, and change the order under "Input". A node comes off the stack twice: the first time it puts its parts on the stack, the second time it is written down. Empty places are not shown.

@trace one_loop.py | One loop for all three orders
hide: root, stack, parts, seen
show: stack=[("write " if s else "open ") + str(n.val) for n, s in stack if n]
run: walk(tree([4, 2, 6, 1, 3]), "LNR") | In-order
run: walk(tree([4, 2, 6, 1, 3]), "NLR") | Pre-order
run: walk(tree([4, 2, 6, 1, 3]), "LRN") | Post-order
---
def walk(root, order):
    out, stack = [], [(root, False)]
    while stack:
        node, seen = stack.pop()
        if not node:
            continue
        if seen:
            out.append(node.val)         #: {node} comes off for the second time. Write it down.
            continue
        parts = {"L": (node.left, False), "N": (node, True), "R": (node.right, False)}
        stack += [parts[x] for x in reversed(order)]     #: {node} comes off for the first time. Put its left side, its right side and {node} itself on the stack.
    return out
@end

## Short versions of the recursion
```python run The same function, three times
root = tree([4, 2, 6, 1, 3])

def pre(n):
    return [n.val] + pre(n.left) + pre(n.right) if n else []

def ino(n):
    return ino(n.left) + [n.val] + ino(n.right) if n else []

def post(n):
    return post(n.left) + post(n.right) + [n.val] if n else []

print(pre(root), ino(root), post(root), sep="\n")
```

These short versions copy lists with `+`. For a clean O(n), use one shared list and `append`, as in the solutions above. Another good form is a generator:

```python run A generator, good for stopping early
def walk(n):
    if n:
        yield from walk(n.left)
        yield n.val
        yield from walk(n.right)

it = walk(tree([4, 2, 6, 1, 3]))
print(next(it), next(it))            # the two smallest, without reading the rest
```

## Without any stack: the Morris walk
"Can you do it with O(1) memory?" This is a rare follow-up, but a famous one. The idea: when you go left, you must find the way back. So you lay a **thread**: the last node of the left side has an empty `right`. Let it point to the current node. When you come back over the thread, remove it.

@steps
1. The node has **no left side**: use it, go right.
2. It has one: find the **last** node of the left side (always right).
3. Its `right` is empty: lay the thread and go left.
4. Its `right` already points to you: you are back. Remove the thread, use the node, go right.
@end

@trace morris.py | In-order with O(1) memory
hide: root
show: threads now=[f"{a.val} to {a.right.val}" for a in (root.left.left, root.left.right) if a.right]
run: morris(tree([4, 2, 6, 1, 3])) | Five nodes
---
def morris(root):
    out, node = [], root
    while node:
        if not node.left:
            out.append(node.val)         #: {node} has no left side. Write it down and go right{" over the thread" if node.val in (1, 3) else ""}.
            node = node.right
            continue
        last = node.left
        while last.right and last.right is not node:
            last = last.right
        if not last.right:
            last.right = node            #: The last node on the left side of {node} is {last}. Lay a thread from {last} back to {node}, then go left.
            node = node.left
        else:
            last.right = None            #: You came back to {node} over the thread from {last}. Remove the thread.
            out.append(node.val)         #: The left side of {node} is done. Write {node} down and go right.
            node = node.right
    return out
@end

**Pre-order** works with the same code. Write the node down when you **lay** the thread, and not when you remove it:

```python run Pre-order with O(1) memory
def morris_pre(root):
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
            out.append(node.val)         # the 1st pass: write now
            last.right = node
            node = node.left
        else:
            last.right = None            # the 2nd pass: only clean up
            node = node.right
    return out

root = tree([4, 2, 6, 1, 3])
print(morris_pre(root), levels(root))    # the tree is unchanged
```

Post-order is possible too, but it needs extra steps to read parts of the tree backwards. Nobody expects it. Say that you would use a stack there.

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
