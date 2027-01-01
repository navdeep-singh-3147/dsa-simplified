title: Trees and sets
lead: Two kinds of states that are not a place in a list: a node of a tree, and a set of things that are already used.
---
## Dynamic programming on a tree
The smaller problems are the parts below each child. So the order is clear: children first. You need no table, because each call **returns** its small answers to the parent.

@ladder rob_tree

@dry rob_tree

@trick Return everything that the parent needs
One number is often not enough. Return a tuple: with me and without me, depth and best path, minimum and maximum and "is it valid". Then one walk is enough.
@end

### Cameras on a tree
**Task.** A camera on a node watches the node, its parent and its children. How few cameras are enough? Each node reports one of three states.

```python run Three states that go up
def cameras(root):
    count = 0
    def walk(n):                         # 0: not watched, 1: has a camera, 2: is watched
        nonlocal count
        if not n:
            return 2
        sides = walk(n.left), walk(n.right)
        if 0 in sides:
            count += 1                   # a child needs me
            return 1
        return 2 if 1 in sides else 0
    if walk(root) == 0:
        count += 1                       # nobody is above the root
    return count

print(cameras(tree([0, 0, None, 0, 0])), cameras(tree([0])))
```

## A set as a number: bitmask
If n is small (up to about 20), the state can be a **set**. Write it as a binary number: bit i is 1 if thing i is in the set.

| You want | Code |
|---|---|
| Is i in the set? | `mask >> i & 1` |
| Add i | `mask \| 1 << i` |
| Remove i | `mask & ~(1 << i)` |
| All n things | `(1 << n) - 1` |
| How many? | `mask.bit_count()` |

With 15 things there are 32,768 sets, but 1.3 trillion orders. So "which ones are used" in place of "in which order" is the whole gain.

@ladder visit_all

@dry visit_all

@trick A small n is a hint
n ≤ 12: all orders. n ≤ 20: all sets, 2ⁿ. n ≤ 400: three loops. Read the limits **before** you think about a method.
@end

### Give n jobs to n people
`cost[p][j]` is the price if person p does job j. Person number `k` is next, where k is the number of jobs already given away. So the set of jobs is the whole state.

```python run The cheapest assignment
from functools import cache

def assign(cost):
    n = len(cost)
    @cache
    def go(mask):
        p = mask.bit_count()             # the next person
        if p == n:
            return 0
        return min(cost[p][j] + go(mask | 1 << j) for j in range(n) if not mask >> j & 1)
    return go(0)

print(assign([[9, 2, 7], [6, 4, 3], [5, 8, 1]]))
```

For large n, this is the Hungarian algorithm: `scipy.optimize.linear_sum_assignment`. Object detectors such as DETR use it to match boxes with objects.

@say "Can you do better than 2ⁿ?"
"For this problem, no fast exact solution is known. If n is large, I would use a good guess: start with any tour and improve it by swapping two edges, until nothing gets better. I would tell you that it is not always the best."
@end

## Common mistakes
- **`1 << i & mask` without brackets** in other languages. In Python `mask >> i & 1` is safe.
- **The place forgotten in the state.** For a tour you need the set **and** where you are.
- **Lists or sets as arguments** of a cached function. Use a number or a `frozenset`.

## Practise
{{rob_tree}} {{visit_all}} {{equal_groups}} {{max_path_sum}}
