title: Fewest steps
lead: If every step costs the same, breadth-first search finds the shortest way. The first time you reach a node is the best time.
---
## The idea
You are in a maze and can send friends in all directions. All walk at the same speed. The first friend who reaches the exit found the shortest way. Nobody who comes later can be better.

## The template: breadth-first search (BFS)
```python Shortest way without costs
from collections import deque

def steps(near, start, goal):
    q, dist = deque([start]), {start: 0}
    while q:
        x = q.popleft()
        if x == goal:
            return dist[x]
        for y in near[x]:
            if y not in dist:            # dist is also the set of seen nodes
                dist[y] = dist[x] + 1
                q.append(y)
    return -1
```

To get the way itself, store for each node where you came from: `came[y] = x`. Then walk back from the goal.

```python run The way, not only its length
from collections import deque

def way(near, start, goal):
    q, came = deque([start]), {start: None}
    while q:
        x = q.popleft()
        if x == goal:
            out = []
            while x is not None:
                out.append(x)
                x = came[x]
            return out[::-1]
        for y in near.get(x, []):
            if y not in came:
                came[y] = x
                q.append(y)
    return []

metro = {"Airport": ["Centre", "Park"], "Centre": ["Museum"], "Park": ["Lake"], "Lake": ["Museum"]}
print(way(metro, "Airport", "Museum"))
```

## Worked example 1: change one letter at a time
There is no graph in the question. You have to see it: words are nodes, and one changed letter is an edge.

@ladder word_ladder

@dry word_ladder

@trick Make the neighbours, do not search them
Trying 26 letters at each place is much faster than comparing with all words. In general: if a node has few **possible** neighbours, build them and look them up in a set.
@end

## Worked example 2: two groups
@ladder is_bipartite

@dry is_bipartite

## Worked example 3: states and moves
@ladder open_lock

@dry open_lock

@trick Search from both sides
If you know the goal, let two circles grow, one from each end. Two small circles are much smaller than one large one: with 8 neighbours, 8³ + 8³ is about 1,000, and 8⁶ is 262,144.
@end

## Go deeper: a state is more than a place
**Task.** A maze with walls. You may break one wall. What is the shortest way? The node is not only the cell, but `(row, column, walls left)`. The same cell with and without the hammer are two different nodes.

```python run The state holds the walls that are left
from collections import deque

def shortest(grid, k):
    R, C = len(grid), len(grid[0])
    q, seen = deque([(0, 0, k, 0)]), {(0, 0, k)}
    while q:
        r, c, left, d = q.popleft()
        if (r, c) == (R - 1, C - 1):
            return d
        for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= a < R and 0 <= b < C:
                rest = left - grid[a][b]
                if rest >= 0 and (a, b, rest) not in seen:
                    seen.add((a, b, rest))
                    q.append((a, b, rest, d + 1))
    return -1

print(shortest([[0, 1, 0], [0, 1, 0], [0, 0, 0]], 0), shortest([[0, 1], [1, 0]], 1))
```

@trick What do I need to know to go on?
Everything that changes your options belongs into the node: keys that you hold, stops that are left, the time modulo something. Put it into a tuple.
@end

## Common mistakes
- **A stack in place of a queue.** The result is a way, but not the shortest one.
- **Counting steps or nodes?** Word Ladder wants the number of words. That is one more than the steps.
- **Forgetting part of the state** in `seen`.

## Practise
{{word_ladder}} {{is_bipartite}} {{rotting_oranges}} {{open_lock}}
