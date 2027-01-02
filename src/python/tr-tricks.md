title: All tree tricks on one page
lead: Read this on the morning of the interview. Each line links to the page that explains it.
---
## Patterns in one line each
| Pattern | One line | Cost |
|---|---|---|
| [Pre-, in-, post-order](#tr-walk) | The node before, between, or after its sides | O(n), O(h) |
| [Ask both children](#tr-dfs) | Empty case, two calls, one line that joins | O(n), O(h) |
| [Paths](#tr-path) | Store left + right, return the better side | O(n), O(h) |
| [Level order traversal](#tr-bfs) | Queue, and `range(len(q))` for one level | O(n), O(w) |
| [Search tree](#tr-bst) | One comparison, one side. In-order is sorted | O(h) |
| [Check a search tree](#tr-bst) | Pass low and high down | O(n), O(h) |
| [Build](#tr-build) | Root, then left, then right | O(n) |
| [Views](#tr-views) | Give each node a row, a column or a number, then sort or group | O(n log n) |
| [Change a search tree](#tr-ops) | `node.left = f(node.left)`, and return the node | O(h) |
| [Walk upwards](#tr-change) | Store the parents. Now it is a graph | O(n) |
| [Range with updates](#tr-range) | `i += i & -i` and `i -= i & -i` | O(log n) |
| [Best split](#tr-ai) | Sort once, move one row at a time | O(n log n) |

## Every trick
@@TRICKS Trees@@

## Code to write without thinking
```python Lines that save time
def depth(n): return 1 + max(depth(n.left), depth(n.right)) if n else 0
level = [c for n in level for c in (n.left, n.right) if c]   # next level
n.left, n.right = n.right, n.left                            # swap
node = node.left if x < node.val else node.right             # search tree
if not low < node.val < high: return False                   # check
while node: stack.append(node); node = node.left             # in-order
stack += [c for c in (n.right, n.left) if c]                 # pre-order: left on top
cols[c].append(n.val)                                        # column: c - 1 left, c + 1 right
```

## Before you say "done"
1. Empty tree, one node, a chain?
2. Did you say what the function returns?
3. Time O(n), space O(h): did you explain h?
4. Does `best` start at a value that allows negative numbers?
