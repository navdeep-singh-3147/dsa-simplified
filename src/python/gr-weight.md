title: Ways with costs
lead: When edges have different costs, always continue from the node that is cheapest so far. A heap hands it to you.
---
## The idea
Water spreads from a well through pipes of different length. It reaches the nearest place first, then the next one, and so on. When the water arrives at a place, this is the shortest way to it. No longer way can be faster later.

This is **Dijkstra's algorithm**: breadth-first search with a heap in place of the queue.

## The template: Dijkstra
```python Dijkstra
heap, dist = [(0, start)], {}
while heap:
    d, x = heapq.heappop(heap)
    if x in dist:                       # an old, longer way
        continue
    dist[x] = d                         # final
    for y, cost in near[x]:
        if y not in dist:
            heapq.heappush(heap, (d + cost, y))
```

@trick Final when it comes out, not when it goes in
A node can be in the heap several times with different costs. Only the first time that it comes **out** is final. So set `dist[x]` after the pop.
@end

## Worked example 1: when does the signal arrive?
@ladder network_delay

@dry network_delay

## Worked example 2: a limit of stops
@ladder cheapest_flights

@dry cheapest_flights

@trick Rounds in place of a heap
"At most k steps" asks for Bellman-Ford: round 1 allows one edge, round 2 two edges, and so on. Always read from a **copy** of the last round.
@end

## Which one, and why?
| | Breadth first | Dijkstra | Bellman-Ford |
|---|---|---|---|
| Costs | all equal | not negative | any |
| Cost | O(n + E) | O(E log E) | O(n · E) |
| Limit of steps | yes, by level | needs the steps in the state | yes, by rounds |
| Finds a negative circle | no | no | yes: a price still falls in round n |

Why does a negative cost break Dijkstra? It calls a node final, and later a way with a negative edge would be cheaper.

## Go deeper
### A goal and a guess: A*
If you know the goal, add a guess for the rest of the way to the key of the heap: `d + guess(y)`. The guess must never be too large. For a map, use the straight line. With the guess 0 it is Dijkstra.

### The cheapest network
**Task.** Connect all offices with cables as cheaply as possible. Sort the edges by price. Take an edge if its ends are not yet connected. This is Kruskal's algorithm, with [union-find](#gr-union).

```python run Connect everything for the lowest price
def cheapest_network(n, edges):
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    total = used = 0
    for price, a, b in sorted(edges):
        x, y = find(a), find(b)
        if x != y:
            parent[x] = y
            total += price
            used += 1
    return total if used == n - 1 else -1

print(cheapest_network(4, [(1, 0, 1), (4, 0, 2), (2, 1, 2), (7, 1, 3), (3, 2, 3)]))
```

## Common mistakes
- **A node is marked as final when it is pushed.** Then a longer way can win.
- **The cost is not first in the tuple.** The heap compares the first part.
- **Dijkstra with a limit of stops** without the stops in the state.

## Practise
{{network_delay}} {{cheapest_flights}}
