title: Binary search trees
lead: Smaller values are on the left, larger ones on the right, at every node. So one comparison removes one whole side, as in binary search.
---
## The idea
It is a sorted list in the form of a tree. To find a value, compare it with the root and go to one side. You never have to look at the other side.

@tree 8 3 10 1 6 . 14 | hi=8 3 6 | The search for 6: smaller than 8, so left. Larger than 3, so right. Found after three steps.

```python run Search and insert
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def find(node, x):
    while node and node.val != x:
        node = node.left if x < node.val else node.right
    return node is not None

def insert(node, x):
    if not node:
        return TreeNode(x)                   # the free place
    if x < node.val:
        node.left = insert(node.left, x)
    elif x > node.val:
        node.right = insert(node.right, x)
    return node

root = None
for x in [8, 3, 10, 6]:
    root = insert(root, x)
print(find(root, 6), find(root, 7), root.left.right.val)
```

| | Search tree, balanced | Search tree, a chain | Sorted list | dict |
|---|---|---|---|---|
| Find | O(log n) | O(n) | O(log n) | O(1) |
| Insert, delete | O(log n) | O(n) | O(n) | O(1) |
| Smallest, next larger | O(log n) | O(n) | O(1), O(log n) | O(n) |
| All values in order | O(n) | O(n) | O(n) | O(n log n) |

If you insert sorted values, the tree becomes a chain. Real libraries keep the tree balanced (red-black trees, B-trees in databases). You do not have to write these in an interview. But you should know **why** they exist.

## Worked example 1: is it a search tree?
@ladder validate_bst

@dry validate_bst

@trick Pass limits down
Each step to the left sets a new upper limit, each step to the right a new lower one. So every node knows what all nodes above it allow.
@end

## Worked example 2: the k-th smallest value
@ladder kth_bst

@dry kth_bst

@trick In-order means sorted
"Left, node, right" gives the values of a search tree in sorted order. So k-th smallest, smallest difference, two swapped nodes and "is it valid" all become simple list problems.
@end

## Go deeper
### Common ancestor in a search tree
You need no search on both sides. Go left while both values are smaller, and right while both are larger. Where they separate is the answer: O(h).

```python run Where two values separate
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def lca(node, p, q):
    while (p - node.val) * (q - node.val) > 0:       # both on the same side
        node = node.left if p < node.val else node.right
    return node.val

root = TreeNode(8, TreeNode(3, TreeNode(1), TreeNode(6)), TreeNode(10))
print(lca(root, 1, 6), lca(root, 1, 10))
```

### From a sorted list to a balanced tree
The middle value is the root. Both halves do the same.

```python run Sorted list to search tree
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def build(a, lo, hi):
    if lo >= hi:
        return None
    mid = (lo + hi) // 2
    return TreeNode(a[mid], build(a, lo, mid), build(a, mid + 1, hi))

root = build([1, 3, 6, 8, 10], 0, 5)
print(root.val, root.left.val, root.right.val)
```

## Common mistakes
- **Comparing only with the children** when you check a tree.
- **Equal values.** Ask whether they are allowed, and on which side.
- **Saying O(log n) without "balanced".** For a chain it is O(n).

## Practise
{{validate_bst}} {{kth_bst}}
