title: More shortest ways
lead: Negative costs, all pairs at once, costs of only 0 and 1, and a guess for the goal. Four relatives of Dijkstra, and when to use each.
---
## Which one?
@choose
col: What do the edges cost? | This question decides almost everything.
gr-bfs | All the same | Breadth first
gr-weight | Not negative | Dijkstra
gr-short | Negative is possible | Bellman-Ford
col: How many starts? | One, or every node.
gr-weight | One start | Dijkstra
gr-short | All pairs, up to some hundred nodes | Floyd-Warshall
col: Is there something special? | A shortcut can make it faster.
gr-short | Only costs 0 and 1 | A deque
gr-topo | No circles | In topological order
@end

## Negative costs: Bellman-Ford
Why does Dijkstra fail? It says "the smallest one is final". But if a later edge costs −3, a longer way can still become cheaper.

Bellman-Ford makes no such promise. It goes over all edges again and again. After round 1, all ways with one edge are right. After round 2, all with two edges. No sensible way has more than n − 1 edges.

@ladder bellman_ford

@dry bellman_ford

@trick One round more finds the free lunch
If round n still improves something, there is a circle with a negative sum. With currencies, that is money from nothing: use −log(rate) as the cost, and look for such a circle.
@end

## All pairs: Floyd-Warshall
@ladder floyd_warshall

@dry floyd_warshall

@trick The stop is the outer loop
"For each possible stop k: does the way over k help anybody?" So k is outside, and the two ends are inside. Say this sentence, and you never mix up the loops.
@end

## Costs of 0 and 1: a deque
**Task.** Walk through a grid. Free cells cost 0, walls cost 1, because you must break them. Which way breaks the fewest walls? Dijkstra works, but you need no heap: a step of 0 goes to the **front** of the queue, a step of 1 to the **end**.

```python run Break as few walls as possible
from collections import deque

def fewest_walls(grid):
    R, C = len(grid), len(grid[0])
    best, q = {(0, 0): grid[0][0]}, deque([(0, 0)])
    while q:
        r, c = q.popleft()
        for a, b in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= a < R and 0 <= b < C:
                d = best[r, c] + grid[a][b]
                if d < best.get((a, b), float("inf")):
                    best[a, b] = d
                    if grid[a][b]:
                        q.append((a, b))         # costs 1: later
                    else:
                        q.appendleft((a, b))     # costs 0: now
    return best[R - 1, C - 1]

print(fewest_walls([[0, 1, 1], [1, 1, 0], [1, 1, 0]]))
```

## A goal and a guess: A*
Dijkstra looks in all directions, also away from the goal. If you can guess the rest of the way, add the guess to the key of the heap. The guess must never be **too large**, otherwise the result can be wrong.

```python run How many cells are looked at?
import heapq

def search(size, guess):
    goal = (size - 1, size - 1)
    heap, done = [(guess((0, 0), goal), 0, (0, 0))], set()
    while heap:
        _, d, (r, c) = heapq.heappop(heap)
        if (r, c) in done:
            continue
        done.add((r, c))
        if (r, c) == goal:
            return d, len(done)
        for p in ((r + 1, c), (r - 1, c), (r, c + 1), (r, c - 1)):
            if 0 <= p[0] < size and 0 <= p[1] < size and p not in done and (p[0] != 10 or p[1] == size - 1):
                heapq.heappush(heap, (d + 1 + guess(p, goal), d + 1, p))

print("Dijkstra (way, cells):", search(30, lambda p, g: 0))
print("A*       (way, cells):", search(30, lambda p, g: abs(p[0] - g[0]) + abs(p[1] - g[1])))
```

Row 10 is a wall with one gap at the right. Both find the same way, but A* looks at fewer cells.

## Summary
| Algorithm | Costs | Starts | Time |
|---|---|---|---|
| Breadth first | All equal | One or many | O(n + E) |
| 0-1 search with a deque | 0 or 1 | One | O(n + E) |
| Dijkstra | Not negative | One | O(E log E) |
| A* | Not negative, with a guess | One, with a goal | Like Dijkstra, mostly much less |
| Bellman-Ford | Any | One | O(n · E) |
| Floyd-Warshall | Any, without a negative circle | All | O(n³) |

@say "Why not always Bellman-Ford? It can do more."
"It is O(n · E). With a million edges and a million nodes that is impossible, and Dijkstra needs some seconds. I use the weakest tool that fits the edges."
@end

## Common mistakes
- **Dijkstra with negative edges.** No error, only a wrong result.
- **k as the inner loop** in Floyd-Warshall.
- **A guess that is too large** in A*.
- **`inf + cost`.** In Python it is fine. In other languages it overflows.

## Practise
{{bellman_ford}} {{floyd_warshall}} {{min_effort}} {{cheapest_flights}}
