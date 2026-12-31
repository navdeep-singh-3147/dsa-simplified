title: All data structures at a glance
lead: Ten structures cover almost every coding interview. See what each one looks like, what it is fast at, and which words in a question point to it.
---
## Why the choice matters
A data structure decides which question is cheap. "Is x there?" costs a full pass in a list and one step in a set. Most fast solutions are a simple loop plus the right structure. So ask: **what do I do again and again inside my loop?** Then choose the structure that makes it cheap.

@pic ds-chooser

## The costs

Green is fast and red is slow for a long input.

| Structure | Find by position | Find a value | Add | Remove |
|---|---|---|---|---|
| **List** | O(1) | O(n) | O(1) at the end, O(n) elsewhere | O(1) at the end, O(n) elsewhere |
| **Dict, set** | none | O(1) average | O(1) average | O(1) average |
| **Stack** | only the top | O(n) | O(1) | O(1) |
| **Queue (deque)** | only the ends | O(n) | O(1) at both ends | O(1) at both ends |
| **Heap** | only the smallest | O(n) | O(log n) | O(log n) for the smallest |
| **Linked list** | O(n) | O(n) | O(1) at a known place | O(1) at a known place |
| **Balanced search tree** | O(n) | O(log n) | O(log n) | O(log n) |
| **Trie** | none | O(length of the word) | O(length) | O(length) |

## List
Items next to each other, with numbers 0, 1, 2. The page [How Python lists work](#array-basics) explains it in full.

@pic c-list

## Dict and set
A **hash table** turns a key into a position. You ask for the key and land directly at the right place. [Hash map lookup](#hash-lookup) shows how it works inside.

@pic c-dict

```python run Dict and set
stock = {"pen": 4, "book": 1}
stock["pen"] += 1
print(stock["pen"], stock.get("lamp", 0), "book" in stock)

seen = {3, 5}
seen.add(3)               # already there, nothing changes
print(seen, seen & {5, 8}, seen | {5, 8})
```

## Stack
A pile of plates: the last one you put down is the first one you take. Undo buttons and function calls work like this.

@pic c-stack

```python run Are the brackets closed correctly?
def valid(s):
    pairs, stack = {")": "(", "]": "[", "}": "{"}, []
    for c in s:
        if c in "([{":
            stack.append(c)                         # wait for its partner
        elif not stack or stack.pop() != pairs[c]:  # must match the newest
            return False
    return not stack                                # nothing may stay open

print(valid("{[()]}"), valid("(]"), valid("(("))
```

## Queue
A line at a counter: first come, first served. Use `deque`, because `list.pop(0)` moves all other items.

@pic c-queue

```python run Tasks in order of arrival
from collections import deque
tasks = deque(["embed", "index"])
tasks.append("test")
while tasks:
    print(tasks.popleft(), end=" ")
```

## Heap
A list that always keeps the smallest item at the front. Not everything is sorted, and that makes it cheap.

@pic c-heap

```python run The 2 best scores from a stream
import heapq
best = []
for score in [0.71, 0.93, 0.40, 0.88, 0.95]:
    heapq.heappush(best, score)
    if len(best) > 2:
        heapq.heappop(best)          # drop the smallest
print(sorted(best, reverse=True))
```

@trick Largest first: store the minus
`heapq` always gives the smallest. Push `-x` and turn the sign back when you take it out. For pairs, push `(priority, item)`. If priorities can be equal and items cannot be compared, add a counter: `(priority, n, item)`.
@end

## Linked list
Each node knows only the next one. Adding in the middle is cheap, but reaching the middle means walking there.

@pic c-linked

```python run Reverse a linked list
class Node:
    def __init__(self, val, next=None):
        self.val, self.next = val, next

def reverse(head):
    prev = None
    while head:
        head.next, prev, head = prev, head, head.next   # turn one arrow
    return prev

node = reverse(Node(1, Node(2, Node(3))))
while node:
    print(node.val, end=" ")
    node = node.next
```

## Tree
A node has children, and there is exactly one way from the root to each node. A **binary tree** has at most two children. In a **binary search tree**, everything on the left is smaller and everything on the right is larger.

@pic c-tree

```python run Height of a tree
class Tree:
    def __init__(self, val, left=None, right=None):
        self.val, self.left, self.right = val, left, right

def height(node):
    if not node:                     # base case: no node
        return 0
    return 1 + max(height(node.left), height(node.right))

root = Tree(8, Tree(3, Tree(1)), Tree(10))
print(height(root))
```

Almost every tree problem is [recursion](#recursion): solve the left side, solve the right side, combine.

## Trie
A tree of letters. Words with the same start share the same path. That makes "all words that begin with ..." cheap.

@pic c-trie

```python run Autocomplete with nested dicts
def build(words):
    root = {}
    for w in words:
        node = root
        for c in w:
            node = node.setdefault(c, {})
        node["$"] = True             # a word ends here
    return root

def starts_with(root, prefix):
    for c in prefix:
        if c not in root:
            return False
        root = root[c]
    return True

t = build(["token", "tokenizer", "top"])
print(starts_with(t, "tok"), starts_with(t, "tx"))
```

## Graph
Things and the links between them: roads, friends, tasks that depend on each other. A tree is a graph without circles. In Python it is a dict from each node to its neighbours.

@pic c-graph

```python run Shortest path, level by level (BFS)
from collections import deque

def steps(graph, start, goal):
    queue, seen = deque([(start, 0)]), {start}
    while queue:
        node, dist = queue.popleft()
        if node == goal:
            return dist
        for nxt in graph.get(node, []):
            if nxt not in seen:
                seen.add(nxt)        # mark when you add it, not later
                queue.append((nxt, dist + 1))
    return -1

flights = {"Delhi": ["Mumbai", "Dubai"], "Mumbai": ["London"],
           "Dubai": ["Paris"], "Paris": ["London"]}
print(steps(flights, "Delhi", "London"))
```

## Union-find
It answers one question very fast: are these two in the same group? Each item points to a parent, and the top parent names the group.

@pic c-union

```python run Join groups
parent = {x: x for x in "abcd"}

def find(x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]    # shorten the way
        x = parent[x]
    return x

def join(x, y):
    parent[find(x)] = find(y)

join("a", "b")
join("b", "c")
print(find("a") == find("c"), find("a") == find("d"))
```

## Two structures together
Many good answers combine two, so that each covers the weakness of the other:

| Problem | Combination | Why |
|---|---|---|
| LRU cache | dict + linked list | find in O(1), move to the front in O(1) |
| Insert, delete, random item in O(1) | dict + list | the dict knows the position, the list gives a random one |
| Top k frequent | Counter + heap | count first, then keep the k best |
| Sliding window maximum | list + deque | the deque keeps only useful candidates |

This page is your map. [Arrays](#array-basics), [binary search](#binary-search) and [strings](#string-basics) are covered in full. The other structures follow as topics of their own.
