title: Work with a search tree
lead: Insert, delete, next larger value, an iterator, and repair. These are the operations behind every database index.
---
## Find, insert, next larger
All three are the same walk: one comparison, one side. So they cost O(h).

```python run Three small loops
def find(node, x):
    while node and node.val != x:
        node = node.left if x < node.val else node.right
    return node

def insert(node, x):
    if not node:
        return TreeNode(x)                       # the free place
    if x < node.val:
        node.left = insert(node.left, x)
    elif x > node.val:
        node.right = insert(node.right, x)
    return node

def next_larger(node, x):
    best = None
    while node:
        if node.val > x:
            best, node = node.val, node.left     # it fits, but maybe there is a closer one
        else:
            node = node.right
    return best

root = None
for x in (5, 3, 8, 1, 4):
    root = insert(root, x)
print(levels(root), find(root, 4).val, find(root, 7), next_larger(root, 4), next_larger(root, 8))
```

@trick Store a candidate, then look for a better one
`next_larger` is binary search in a tree: if the value fits, remember it and go to the side where a closer one could be. "Floor", "ceiling" and "closest value" work in the same way.
@end

## Worked example 1: delete
@ladder bst_delete

@dry bst_delete

@trick node.left = f(node.left)
Every function that changes a tree returns the new top of its part, and the parent connects it again. So you never need a link to the parent.
@end

## Worked example 2: an iterator
@ladder bst_iterator

@dry bst_iterator

### Two values with a given sum
One iterator from the small end, one from the large end. It is [two pointers](#two-pointers) on a tree, with O(h) memory.

```python run Two iterators that walk towards each other
def up(n):
    if n:
        yield from up(n.left)
        yield n.val
        yield from up(n.right)

def down(n):
    if n:
        yield from down(n.right)
        yield n.val
        yield from down(n.left)

def two_sum_bst(root, k):
    small, large = up(root), down(root)
    a, b = next(small), next(large)
    while a < b:
        if a + b == k:
            return True
        if a + b < k:
            a = next(small)
        else:
            b = next(large)
    return False

root = tree([5, 3, 6, 2, 4, None, 7])
print(two_sum_bst(root, 9), two_sum_bst(root, 28))
```

## Worked example 3: repair
@ladder recover_bst

@dry recover_bst

@trick A search tree is a sorted list
Read it in-order, and ask the same question about a sorted list: a drop, the smallest gap, two values with a sum, the k-th value. Mostly you need only the value before.
@end

## Worked example 4: build a balanced one
@ladder sorted_to_bst

@dry sorted_to_bst

## How do real trees stay balanced?
If you insert 1, 2, 3, 4, 5 in this order, the tree becomes a chain, and everything is O(n). Real libraries repair the tree after each change, with a **rotation**: a child moves up, and its parent moves down. The order of the values stays the same.

```python run A rotation to the left
def rotate_left(x):
    y = x.right
    x.right, y.left = y.left, x      # the middle part changes its parent
    return y

root = tree([1, None, 2, None, 3])
print(levels(root), "->", levels(rotate_left(root)))
```

| Tree | Rule | Used in |
|---|---|---|
| AVL | Heights differ by at most 1 | Many searches, few changes |
| Red-black | No way is more than twice as long as another | `std::map` in C++, `TreeMap` in Java |
| B-tree, B+ tree | Hundreds of keys in each node | Databases: one node is one read from disk |

You do not have to write a balanced tree in an interview. Know the word rotation, the O(log n), and why databases use wide nodes.

@say "What do you use in Python when you need a sorted structure?"
"Python has no built-in balanced tree. For data that does not change, a sorted list and `bisect`. For many changes, `SortedList` from the package `sortedcontainers`. If I only need the smallest, a heap."
@end

## Common mistakes
- **Forgetting `return node`** at the end of insert or delete. The parent then loses the whole part.
- **Deleting a node with two children** by only moving one child up.
- **O(log n) for every search tree.** Only if it is balanced.

## Practise
{{bst_delete}} {{bst_iterator}} {{recover_bst}} {{sorted_to_bst}} {{kth_bst}} {{validate_bst}}
