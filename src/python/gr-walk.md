title: Depth first and breadth first
lead: The two ways to walk through a graph, in detail. With them you find groups, circles and ways, copy a graph, and list all paths.
---
## The idea
You look for a friend in a large museum.

- **Depth first (DFS):** you take one corridor and follow it to its end. Then you go back to the last crossing and take the next one.
- **Breadth first (BFS):** first you look into all rooms next to the entrance, then into all rooms that are two doors away, and so on.

Both visit every room once. But only breadth first finds the friend on the **shortest** way.

| | Depth first | Breadth first |
|---|---|---|
| Waiting nodes are in | The call stack, or your own stack | A queue |
| Next node | The newest | The oldest |
| Finds the fewest steps | No | Yes |
| Good for | Groups, circles, orders, all paths | Fewest steps, rings, "nearest" |
| Memory | The longest way | The widest ring |

## The two walks
@ladder graph_walks

@dry graph_walks

### Depth first without recursion
Python stops at about 1,000 open calls. Your own stack has no such limit.

```python run The same order as with recursion
def dfs(near, start):
    out, seen, stack = [], set(), [start]
    while stack:
        x = stack.pop()
        if x in seen:
            continue                         # it was added twice
        seen.add(x)
        out.append(x)
        stack += reversed(near[x])           # the first neighbour must be on top
    return out

print(dfs({1: [2, 3], 2: [4], 3: [4], 4: []}, 1))
```

@trick Mark when you add, or check when you take
In a queue, mark a node when you **add** it. In this stack version, you check when you **take** it, because only then the order is the same as with recursion. Both visit each node once. Mixing them up is a bug.
@end

## Groups: start again until nobody is left
One walk reaches one connected group. So start a new walk from every node that was not seen.

```python run Count the groups
def groups(near):
    seen, out = set(), []
    for s in near:
        if s in seen:
            continue
        part, todo = [], [s]
        seen.add(s)
        while todo:
            x = todo.pop()
            part.append(x)
            for y in near[x]:
                if y not in seen:
                    seen.add(y)
                    todo.append(y)
        out.append(sorted(part))
    return out

print(groups({1: [2], 2: [1], 3: [], 4: [5], 5: [4]}))
```

## Find the way, not only the length
Store for each node **where you came from**. At the goal, go back step by step.

```python run The shortest way itself
from collections import deque

def shortest_way(near, start, goal):
    came, q = {start: None}, deque([start])      # also the set of visited nodes
    while q:
        x = q.popleft()
        if x == goal:
            way = []
            while x is not None:
                way.append(x)
                x = came[x]
            return way[::-1]
        for y in near[x]:
            if y not in came:
                came[y] = x
                q.append(y)
    return []

print(shortest_way({"A": "BC", "B": "D", "C": "E", "D": "F", "E": "F", "F": ""}, "A", "F"))
```

## Circles
### In a directed graph: three states
@ladder can_finish

@dry can_finish

@trick new, open, finished
An **open** node is one whose walk is not finished: it lies on your current way. Meeting it means a circle. Meeting a finished one means only that two ways lead to the same place.
@end

### In an undirected graph: remember the parent
Every edge can be walked back. This is not a circle. So skip the node you came from.

@ladder valid_tree

@dry valid_tree

| | How to find a circle |
|---|---|
| Directed | Three states, or topological sort |
| Undirected | Walk with the parent, or [union-find](#gr-union) |

## Copy a graph
@ladder clone_graph

@dry clone_graph

## All paths
Now nodes may be visited several times, because you list **ways**.

@ladder all_paths

@dry all_paths

@trick Visit nodes, or list ways?
Visiting needs a set for the whole walk: O(n + E). Listing ways needs a set (or nothing) for the **current path** only, and it can take 2^n steps. Decide before you write.
@end

## A walk that carries a value
@ladder evaluate_division

@dry evaluate_division

@say "Depth first or breadth first?"
"I only need to know whether there is a way, so both work. I take depth first because it is shorter. If you ask for the fewest steps, I change to breadth first."
@end

## Common mistakes
- **No set of visited nodes.** A circle never ends.
- **Two states for circles** in a directed graph.
- **The parent forgotten** in an undirected graph.
- **Only one start.** Other groups are never visited.

## Practise
{{graph_walks}} {{can_finish}} {{clone_graph}} {{valid_tree}} {{all_paths}} {{evaluate_division}}
