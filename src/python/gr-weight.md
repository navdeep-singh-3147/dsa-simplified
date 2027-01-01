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

## Worked example 3: the largest step counts
Dijkstra works for every cost that can only **grow** on the way. Here it is a maximum in place of a sum.

@ladder min_effort

@dry min_effort

@trick Change one line, keep the algorithm
`d + w` for the cheapest way, `max(d, w)` for the smallest largest step, `d * p` with a max-heap for the most likely way (probabilities up to 1). The rest stays the same.
@end

Negative costs, all pairs, 0-1 costs and A* are on the page [More shortest ways](#gr-short). To connect **everything** for the lowest price, see [The cheapest network](#gr-mst).

## Common mistakes
- **A node is marked as final when it is pushed.** Then a longer way can win.
- **The cost is not first in the tuple.** The heap compares the first part.
- **Dijkstra with a limit of stops** without the stops in the state.

## Practise
{{network_delay}} {{cheapest_flights}} {{min_effort}}
