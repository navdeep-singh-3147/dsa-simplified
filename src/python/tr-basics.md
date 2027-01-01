title: How trees work
lead: A node with two children, and each child is a tree again. This one sentence is the reason why almost every tree problem has a short recursive solution.
---
## The idea
A family tree, the folders on your computer, the parts of a web page: one thing at the top, and below it smaller things of the same kind.

@tree 8 3 10 1 6 . 14 | hi=8 | The root is 8. 3 and 10 are its children. 1, 6 and 14 have no children: they are leaves.

| Word | Meaning | In the picture |
|---|---|---|
| Root | The top node. You get only this one | 8 |
| Child, parent | The node below, the node above | 3 is a child of 8 |
| Leaf | A node without children | 1, 6, 14 |
| Subtree | A node with everything below it | 3, 1, 6 |
| Height | The number of levels | 3 |

```python run A node, and how you write a tree
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

root = TreeNode(8, TreeNode(3, TreeNode(1), TreeNode(6)), TreeNode(10, None, TreeNode(14)))
print(root.left.right.val)       # left child of the root, then its right child
```

On this site, `TreeNode` is already defined in the editor. `tree([8, 3, 10, 1, 6, None, 14])` builds the same tree: level by level, `None` for a missing child. This is how LeetCode writes trees. `levels(root)` turns it back into a list. The code blocks of this topic use both.

@more The two helpers, if you want to run a block somewhere else
```python tree and levels
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def tree(values):
    nodes = [None if v is None else TreeNode(v) for v in values]
    kids = iter(nodes[1:])
    for n in nodes:
        if n:
            n.left, n.right = next(kids, None), next(kids, None)
    return nodes[0] if nodes else None

def levels(root):
    out, level = [], [root]
    for n in level:
        out.append(n.val if n else None)
        level += [n.left, n.right] if n else []
    while out and out[-1] is None:
        out.pop()
    return out
```
@end


## Think of one node only
This is the whole secret of tree problems. Do not try to follow all calls in your head. Ask three questions:

1. What is the answer for an **empty** tree?
2. If both children already gave me their answers, how do I get **mine**?
3. What must I **return**, so that my parent can do the same?

```python run Three functions, one shape
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def size(node):
    return 1 + size(node.left) + size(node.right) if node else 0

def total(node):
    return node.val + total(node.left) + total(node.right) if node else 0

def depth(node):
    return 1 + max(depth(node.left), depth(node.right)) if node else 0

root = TreeNode(8, TreeNode(3, TreeNode(1), TreeNode(6)), TreeNode(10, None, TreeNode(14)))
print(size(root), total(root), depth(root))
```

@trick Trust the call
Write `left = f(node.left)` and believe that it is correct. Then you only think about one node. If the empty case is right and the last line is right, the whole function is right.
@end

## Kinds of trees
Interviewers use these words, and each one is a hint.

| Word | Meaning | Why it matters |
|---|---|---|
| **Binary tree** | At most two children | Nothing is sorted |
| **Binary search tree** (BST) | Smaller values on the left, larger on the right, at **every** node | [Search in O(h)](#tr-bst) |
| **Balanced** | Both sides have about the same height | h is log n |
| **Complete** | All levels full, the last one from the left | Fits into a list. A [heap](#hp-basics) is one |
| **Full** | Each node has 0 or 2 children | Formulas: a number or an operator |
| **Perfect** | All levels are full | It has 2^h − 1 nodes |
| **N-ary tree** | Any number of children | Folders, a web page. `for c in node.children` |

@tree 1 2 3 4 5 6 . | hi=4,5,6 | A complete tree: the last level is filled from the left. It is not perfect, because one place is free.

### The same code for more than two children
```python run An n-ary tree
class Node:
    def __init__(self, val, children=()):
        self.val, self.children = val, children

def depth(node):
    return 1 + max((depth(c) for c in node.children), default=0)

print(depth(Node("html", [Node("head"), Node("body", [Node("p"), Node("p")])])))
```

## Four ways to walk through a tree
```text The tree [4, 2, 6, 1, 3]
pre-order      node, left, right     4 2 1 3 6
in-order       left, node, right     1 2 3 4 6
post-order     left, right, node     1 3 2 6 4
level order    line by line          4 2 6 1 3
```

The first three are **depth first**: go down as far as possible, then come back. The last one is **breadth first**, with a queue. The next page, [pre-order, in-order, post-order](#tr-walk), explains them in detail, with and without recursion.

## Time and space
Each node is visited once, so a walk is O(n). The space is the number of **open calls**, and that is the height `h`:

| Tree | Height | 1,000,000 nodes |
|---|---|---|
| Balanced: both sides have about the same height | log₂ n | 20 |
| A chain: each node has one child | n | 1,000,000 |

@trick Say h, then explain it
"The space is O(h). That is O(log n) for a balanced tree and O(n) in the worst case." This is more exact than O(n) alone, and interviewers notice it.
@end

Python stops at about 1,000 open calls. For a very deep tree, use [your own stack](#tr-walk).

## Common mistakes
- **No check for an empty node.** The first line of every function is `if not node`.
- **Comparing only with the children** in a search tree. All nodes above count.
- **A missing child is not a leaf.** See "the shortest way to a leaf" in the [drills](#tr-drills).
- **Values that are 0.** Write `if node`, never `if node.val`.
