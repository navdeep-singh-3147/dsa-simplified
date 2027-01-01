title: Ask both children
lead: Each node asks its left and right child for a result and joins them. Three lines solve a whole family of problems.
---
## The idea
A boss wants to know how many people work in the company. She does not count everybody. She asks her two managers. Each of them asks their own two people, and so on. Somebody without a team says "only me". The numbers go back up, and each person adds 1.

## The template: depth-first search (DFS)
```python Results go up
def f(node):
    if not node:
        return EMPTY                 # 1. the empty place
    left = f(node.left)              # 2. both children answer
    right = f(node.right)
    return JOIN(node, left, right)   # 3. make your own answer
```

| Problem | Empty | Join |
|---|---|---|
| Number of nodes | 0 | 1 + left + right |
| Depth | 0 | 1 + max(left, right) |
| Largest value | −∞ | max(value, left, right) |
| Does x exist? | False | value == x or left or right |

## Worked example 1: the depth
@ladder max_depth

@dry max_depth

Look at the row **call stack** in the dry run. It shows the calls that are open now: the path from the root to the current node. Its length is the space that you use.

## Worked example 2: mirror a tree
@ladder invert_tree

@dry invert_tree

## Worked example 3: compare two trees
@ladder same_tree

@dry same_tree

With this function you also solve **Subtree of Another Tree**: go to each node and ask whether the two trees are the same from here.

```python run Is it a part of the other tree?
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def same(a, b):
    if not a or not b:
        return a is b
    return a.val == b.val and same(a.left, b.left) and same(a.right, b.right)

def has_part(big, small):
    if not big:
        return small is None
    return same(big, small) or has_part(big.left, small) or has_part(big.right, small)

big = TreeNode(3, TreeNode(4, TreeNode(1), TreeNode(2)), TreeNode(5))
print(has_part(big, TreeNode(4, TreeNode(1), TreeNode(2))))
print(has_part(big, TreeNode(4, TreeNode(1))))
```

It is O(n · m) in the worst case. Say that, and mention that comparing two saved texts with KMP would be O(n + m).

## Worked example 4: the lowest common ancestor
**Task.** Two people in a company: who is their lowest common boss?

@ladder lowest_common_ancestor

@dry lowest_common_ancestor

@trick None means "nothing here"
Let a call return the thing it found, or None. Then `left or right` passes it up, and `left and right` tells you that both sides have something.
@end

## Go deeper: is it balanced?
**Task.** At every node, the depths of both sides may differ by at most 1. The slow way computes the depth again at each node. The fast way returns the depth, or −1 as a sign for "not balanced".

```python run Balanced, in one walk
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def depth(node):
    if not node:
        return 0
    left, right = depth(node.left), depth(node.right)
    if left < 0 or right < 0 or abs(left - right) > 1:
        return -1                     # not balanced, pass it up
    return 1 + max(left, right)

print(depth(TreeNode(1, TreeNode(2), TreeNode(3))) >= 0)
print(depth(TreeNode(1, TreeNode(2, TreeNode(3)))) >= 0)
```

## Common mistakes
- **Forgetting the `return`** before a recursive call. Then the result is lost, and you get None.
- **Calling the function twice** for the same child: `if f(node.left): return f(node.left)`. This makes the cost explode. Store the result.

## Practise
{{max_depth}} {{invert_tree}} {{same_tree}} {{lowest_common_ancestor}}
